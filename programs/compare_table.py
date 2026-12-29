r"""Compare our proven values with a copy of the table and check the three lists in data/.

Inputs
  ALL      data/all-cells-proven-d.csv (or a fresh output of all_cells.py)
  TABLE    a copy of the qubit table with columns n,k,lower,upper,construction_missing (True/False), for
           example comparison/codetables-2026-11-04.csv in Marin Girard's repository
           https://github.com/MarinAndreGirard/qubit-stabilizer-codes-2026 (bounds published by Markus Grassl at
           https://www.codetables.de, read 4 November 2026). That file is not included here.
  DATA     the data/ folder of this repository

It recomputes, from ALL and TABLE alone, which cells are raised, by how much, by which bound, and whether the table
lists a construction there, and compares every such column with the three published lists. The columns best_known_d,
best_known_kind and raise_over_best_known come from the code-factory map (edition 2) and are not recomputed here.
It also checks that no proven value exceeds the table's upper bound, and the controls at cells where the table's
lower and upper bounds are equal.
Usage:  python -I -B compare_table.py ALL TABLE DATA"""
import csv, os, sys


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    all_csv, table_csv, data = sys.argv[1:4]
    A = {(int(r['n']), int(r['k'])): r for r in csv.DictReader(open(all_csv, encoding='utf-8', newline=''))}
    T = {(int(r['n']), int(r['k'])): r for r in csv.DictReader(open(table_csv, encoding='utf-8-sig', newline=''))}
    assert set(A) == set(T), 'the two files do not cover the same cells'
    errors = 0
    want = {'raised-above-explicit-construction.csv': {}, 'raised-above-gv-entry.csv': {}, 'k0-states-plain-gv.csv': {}}
    over = exact = reached = 0
    for key in sorted(A):
        a, t = A[key], T[key]
        n, k = key
        lo, up = int(t['lower']), int(t['upper'])
        g, m, x = int(a['gv_d']), int(a['yz_modeA_d']), int(a['yz_tight_d'])
        best = max(g, m, x)
        assert best == int(a['proven_d'])
        if best > up:
            over += 1
            print('ERROR: proven d above the table upper bound at', key, best, up)
        if lo == up and best >= 2:
            exact += 1
            reached += best == lo
        if best <= lo:
            continue
        missing = t['construction_missing'] == 'True'
        by = 'plain GV' if g == best else ('paper lemmas (mode A)' if m == best else 'with extra count (tight)')
        row = {'table_lower': str(lo), 'table_upper': str(up),
               'table_lists_construction': 'no (missing construction)' if missing else 'yes',
               'proven_d': str(best), 'proven_by': by, 'raise_paper_lemmas_only': str(max(0, max(g, m) - lo)), 'gv_d': str(g), 'yz_modeA_d': str(m), 'yz_tight_d': str(x),
               'raise_over_table': str(best - lo)}
        name = ('k0-states-plain-gv.csv' if k == 0 else
                'raised-above-gv-entry.csv' if missing else 'raised-above-explicit-construction.csv')
        want[name][key] = row
    for name, rows in want.items():
        got = {(int(r['n']), int(r['k'])): r for r in csv.DictReader(open(os.path.join(data, name), encoding='utf-8', newline=''))}
        bad = set(got) ^ set(rows)
        for key in rows:
            if key in got and any(got[key][c] != v for c, v in rows[key].items()):
                bad.add(key)
        errors += len(bad)
        print('%-42s rows %6d  recomputed %6d  differences %d' % (name, len(got), len(rows), len(bad)))
        for key in sorted(bad)[:10]:
            print('   differs at', key)
    print('cells with a proven d above the table upper bound: %d' % over)
    print('control: %d cells with lower = upper and a proven d >= 2; the bound reaches the exact value at %d, '
          'never goes above' % (exact, reached))
    errors += over
    print('RESULT:', 'all lists agree' if errors == 0 else '%d differences' % errors)
    sys.exit(0 if errors == 0 else 1)


if __name__ == '__main__':
    main()
