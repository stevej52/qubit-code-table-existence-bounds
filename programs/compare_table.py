r"""Compare the per-cell values with a copy of the table, and check the four lists in data/.

Inputs
  ALL      data/all-cells-proven-d.csv (or a fresh output of all_cells.py followed by add_published.py)
  TABLE    a copy of the qubit table with columns n,k,lower,upper,construction_missing (True/False): the file
           comparison/codetables-2026-11-04.csv of Marin Girard's repository
           https://github.com/MarinAndreGirard/qubit-stabilizer-codes-2026 (commit 1dfc1a45364bfafeb5226227761ee0c335dce39e;
           SHA-256 of the file 5edaa62541b8db25753ede6c26a1c61b5ee2a33a63010f1fa4c1ac6f78149d6b), Markus Grassl's bounds
           at https://www.codetables.de as read on 4 November 2026. That file is not included here.
  DATA     the data/ folder of this repository

The four lists (k = number of logical qubits; "ours" = the larger of yz_modeA_d and yz_tight_d):
  raised-above-explicit-construction.csv   k >= 1, the table lists a construction, ours > table lower bound and
                                           ours > best_published_d
  raised-above-gv-entry.csv                the same where the table's entry has no construction
  reached-by-published-bound.csv           k >= 1, our bounds raise the table, but a published bound already reaches
                                           our d (credited to that bound)
  published-bounds-table-does-not-show.csv every other cell where a published bound is above the table (k = 0 included)
It recomputes the columns of each list from ALL and TABLE alone and compares them. The columns best_known_d,
best_known_kind and raise_over_best_known come from the project's map
(stevej52/qubit-stabilizer-code-map, edition 2) and are not recomputed here.
It also checks that no value exceeds the table's upper bound, that the table's lower bound equals the KKKS Lemma 30
value at every cell the table marks "missing construction", and the controls where lower = upper.
Usage:  python -I -B compare_table.py ALL TABLE DATA"""
import csv, hashlib, os, sys

TABLE_SHA = '5edaa62541b8db25753ede6c26a1c61b5ee2a33a63010f1fa4c1ac6f78149d6b'
LISTS = ('raised-above-explicit-construction.csv', 'raised-above-gv-entry.csv', 'reached-by-published-bound.csv',
         'published-bounds-table-does-not-show.csv')


def lists(A, T):
    """name -> {(n, k): row} with every column that ALL and TABLE determine."""
    out = {nm: {} for nm in LISTS}
    for key in sorted(A):
        a, t = A[key], T[key]
        n, k = key
        lo, up = int(t['lower']), int(t['upper'])
        g, m, x, b = int(a['gv_d']), int(a['yz_modeA_d']), int(a['yz_tight_d']), int(a['best_published_d'])
        ours = max(m, x)
        missing = t['construction_missing'] == 'True'
        base = {'n': str(n), 'k': str(k), 'table_lower': str(lo), 'table_upper': str(up),
                'table_lists_construction': 'no (missing construction)' if missing else 'yes'}
        common = {'gv_d': str(g), 'yz_modeA_d': str(m), 'yz_tight_d': str(x), 'best_published_d': str(b),
                  'best_published_by': a['best_published_by']}
        if k >= 1 and ours > max(lo, b):
            row = dict(base, proven_d=str(ours),
                       proven_by='paper lemmas (mode A)' if m == ours else 'with extra count (tight)',
                       raise_over_table=str(ours - lo), raise_over_best_published=str(ours - b),
                       modeA_beyond_published='yes' if m > max(lo, b) else 'no', **common)
            out[LISTS[1] if missing else LISTS[0]][key] = row
        elif k >= 1 and max(g, m, x) > lo:
            assert b >= max(g, m, x)
            out[LISTS[2]][key] = dict(base, proven_d=str(b), proven_by='published bound',
                                      best_published_flag=a['best_published_flag'], raise_over_table=str(b - lo),
                                      our_d=str(max(g, m, x)), **common)
        elif b > lo:
            out[LISTS[3]][key] = dict(base, proven_d=str(b), proven_by='published bound',
                                      best_published_flag=a['best_published_flag'], raise_over_table=str(b - lo),
                                      our_d=str(max(g, m, x)), **common)
    return out


def read(path):
    return {(int(r['n']), int(r['k'])): r for r in csv.DictReader(open(path, encoding='utf-8-sig', newline=''))}


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    all_csv, table_csv, data = sys.argv[1:4]
    h = hashlib.sha256(open(table_csv, 'rb').read()).hexdigest()
    print('table copy SHA-256', h, '(the expected file)' if h == TABLE_SHA else '(NOT the 4 November 2026 file)')
    A, T = read(all_csv), read(table_csv)
    assert set(A) == set(T), 'the two files do not cover the same cells'
    errors = 0
    over = exact = reached = l30 = miss = 0
    for key, a in A.items():
        t = T[key]
        lo, up = int(t['lower']), int(t['upper'])
        vals = [int(a[c]) for c in ('gv_d', 'yz_modeA_d', 'yz_tight_d', 'best_published_d')]
        best = max(vals)
        vals += [int(a[c]) for c in ('kkks30_d', 'fm_d', 'fm_k1_d', 'jx_d', 'yz_a1_d') if a[c]]
        assert best == int(a['proven_d'])
        if max(vals) > up:
            over += 1
            print('ERROR: a value above the table upper bound at', key, vals, up)
        if lo == up and best >= 2:
            exact += 1
            reached += best == lo
        if t['construction_missing'] == 'True':
            miss += 1
            l30 += a['kkks30_d'] != '' and int(a['kkks30_d']) == lo
    want = lists(A, T)
    for name, rows in want.items():
        got = read(os.path.join(data, name))
        bad = set(got) ^ set(rows)
        for key in rows:
            if key in got and any(got[key].get(c) != v for c, v in rows[key].items()):
                bad.add(key)
        errors += len(bad)
        print('%-42s rows %6d  recomputed %6d  differences %d' % (name, len(got), len(rows), len(bad)))
        for key in sorted(bad)[:10]:
            print('   differs at', key)
    print('cells with any value above the table upper bound: %d' % over)
    print('"missing construction" cells: %d; the table lower bound equals KKKS Lemma 30 at %d' % (miss, l30))
    print('control: %d cells with lower = upper and a proven d >= 2; the bounds reach the exact value at %d, '
          'never go above' % (exact, reached))
    errors += over + (miss - l30)
    print('RESULT:', 'all lists agree' if errors == 0 else '%d differences' % errors)
    sys.exit(0 if errors == 0 else 1)


if __name__ == '__main__':
    main()
