#!/usr/bin/env python3
r"""verify.py: recheck listed existence claims in exact arithmetic (Python integers and fractions, no floating point).

For a row (n, k, proven_d, proven_by) of a file in data/:
- proven_by "paper lemmas (mode A)", "with extra count (tight)" or "plain GV": it recomputes the failure bound U of that
  argument at (n, k, proven_d) and confirms U < 1, which proves that a pure [[n,k,>=proven_d]] qubit code exists;
- proven_by "published bound": it recomputes, with its own code, the published finite bounds (KKKS 2006 Lemma 30,
  Feng-Ma 2004 as restated, Jin-Xing 2011, Yuan-Zhu 2026 Theorem A.1), carried by CRSS 1998 Theorem 6 to fewer
  logical qubits and to one more qubit, and confirms that their best value is proven_d, with the same names and flag.
For rows of the raised-above-*.csv lists it also confirms that best_published_d is right and below proven_d.
With --full it also confirms, for rows proved by our bounds, that each of gv_d, yz_modeA_d and yz_tight_d is the
largest its bound gives at that k (U < 1 at the listed d, U >= 1 at d + 1). It checks proven_d <= table_upper too.

    python verify.py --selftest                         # known cells, plus false claims it must refuse
    python verify.py --cell 104 39 13 tight             # one claim: n k d and the bound (gv, modeA, tight, published)
    python verify.py data/raised-above-explicit-construction.csv --sample 20 --seed 1
    python verify.py data/published-bounds-table-does-not-show.csv --full
    python verify.py --published-all data/all-cells-proven-d.csv   # every published column, all 33,152 cells

Standard library only. Time grows with n: about 1 s per claim at n = 100 and 10 s at n = 200 on a laptop for the
Yuan-Zhu claims; the published bounds take a few seconds once. The argument for the Yuan-Zhu claims is that of
C. Yuan and R. Zhu, arXiv:2611.16447, Section 4; the finite evaluation is this project's (see README.md).
Exit code 0 only when every checked claim is CONFIRMED."""
import csv, os, random, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'programs'))
import yz_bound as Y

MODES = {'gv': 'gv', 'plain gv': 'gv', 'modea': 'A', 'paper lemmas (mode a)': 'A', 'tight': 'XB',
         'with extra count (tight)': 'XB', 'published': 'P', 'published bound': 'P'}

# ---- published finite bounds, written here independently of programs/published.py ----------------------------
PUB_NAMES = (('kkks30', 'KKKS 2006 Lemma 30'), ('fm', 'Feng-Ma 2004'), ('fm_k1', 'Feng-Ma 2004 (n odd, k = 1)'),
             ('jx', 'Jin-Xing 2011'), ('yza1', 'Yuan-Zhu 2026 Theorem A.1'))
_RAW = {}


def _raw_n(n):
    """Values of each published bound at every k of length n, at the cell itself (no carrying)."""
    if n in _RAW:
        return _RAW[n]
    V = [0]
    for i in range(n + 1):
        V.append(V[-1] + Y.comb(n, i) * 3 ** i)           # V[d] = sum_{i<d} C(n,i) 3^i
    def top(ok):
        d = 1
        while d <= n and ok(d + 1):
            d += 1
        return d
    out = {}
    P = Q = 1
    jx = {}
    for r in range(1, n + 1):
        P *= 4 ** (n - r + 1) - 1
        Q *= 2 ** (2 * (n - r) + 1) - 1
        jx[n - r] = top(lambda d: r * (V[d] - 1) * Q < P)
    for k in range(0, n + 1):
        r = n - k
        v = {}
        v['kkks30'] = top(lambda d: (2 ** (n + k) - 2 ** (n - k)) * (V[d] - 1) < 4 ** n - 1) if k >= 1 else None
        fm_ok = r % 2 == 0 and r >= 2 and 2 <= k <= n - 2
        v['fm'] = top(lambda d: V[d] < 2 ** (r + 2)) if fm_ok else None
        v['fm3'] = v['fm'] if (fm_ok and k >= 3) else None
        if k == 1 and n % 2 == 1 and n > 2:
            S = [0]
            for i in range(1, n + 1):
                S.append(S[-1] + Y.comb(n, i) * (2 * 3 ** (i - 1) + (-1) ** (i + 1) * 3 ** (i - 1)))
            v['fm_k1'] = top(lambda d: S[d - 1] < 2 ** n + 1)
        else:
            v['fm_k1'] = None
        v['jx'] = jx.get(k)
        v['yza1'] = top(lambda d: 4 * (d - 1) < 3 * n and (2 ** (n + k) - 1) * V[d] < 4 ** n) if r >= 1 else None
        out[k] = v
    _RAW[n] = out
    return out


def published_at(n, k):
    """Carried value of each published bound at (n, k): fix logical qubits (pure bounds down to k = 0, KKKS Lemma 30
    down to k = 1) and add qubits (k >= 1). Returns (best, names, flag, values)."""
    pure = {'kkks30': False, 'fm': True, 'fm3': True, 'fm_k1': True, 'jx': True, 'yza1': True}
    vals = {}
    for b in pure:
        best = None
        for n2 in (range(k if k >= 1 else n, n + 1)):
            if k == 0 and n2 != n:
                continue
            raw = _raw_n(n2)
            for k2 in range(k, n2 + 1):
                x = raw[k2][b]
                if x is None:
                    continue
                if k == 0 and k2 >= 1 and not pure[b]:
                    continue
                best = x if best is None else max(best, x)
        vals[b] = best
    use = [b for b, _ in PUB_NAMES]
    top_ = max([vals[b] for b in use if vals[b] is not None] + [1])
    names = '; '.join(nm for b, nm in PUB_NAMES if vals[b] == top_) if top_ >= 2 else ''
    strict = max([vals[b] for b in use if b != 'fm' and vals[b] is not None] + [vals['fm3'] or 1, 1])
    no_k1 = max([vals[b] for b in use if b != 'fm_k1' and vals[b] is not None] + [1])
    neither = max([vals[b] for b in use if b not in ('fm', 'fm_k1') and vals[b] is not None] + [vals['fm3'] or 1, 1])
    flags = []
    if strict < top_:
        flags.append('rests on the Feng-Ma range k = 2')
    if no_k1 < top_:
        flags.append('rests on the Feng-Ma n odd, k = 1 case (one restatement)')
    if neither < top_ and not flags:
        flags.append('rests on the Feng-Ma range k = 2 or its n odd, k = 1 case (either suffices)')
    return top_, names, '; '.join(flags), vals


def gv_ok(n, k, d):
    V = sum(Y.comb(n, i) * 3 ** i for i in range(d))
    return (V - 1) * (2 ** (n + k) - 1) < 2 ** (2 * n) - 1


def published_all_check(path):
    """Recompute every carried published column of data/all-cells-proven-d.csv with this file's own evaluators."""
    rows = list(csv.DictReader(open(path, encoding='utf-8', newline='')))
    nmax = max(int(r['n']) for r in rows)
    pure = {'kkks30': False, 'fm': True, 'fm3': True, 'fm_k1': True, 'jx': True, 'yza1': True}
    car = {b: {} for b in pure}
    for n in range(1, nmax + 1):
        raw = _raw_n(n)
        for b in pure:
            run = None
            col = {}
            for k in range(n, -1, -1):
                x = raw[k][b]
                if k == 0 and not pure[b]:
                    col[0] = x
                    continue
                if x is not None:
                    run = x if run is None else max(run, x)
                col[k] = run
            for k in range(0, n + 1):
                v = col[k]
                prev = car[b].get((n - 1, k)) if 1 <= k <= n - 1 else None
                if prev is not None:
                    v = prev if v is None else max(v, prev)
                car[b][(n, k)] = v
    cols = {'kkks30': 'kkks30_d', 'fm': 'fm_d', 'fm_k1': 'fm_k1_d', 'jx': 'jx_d', 'yza1': 'yz_a1_d'}
    bad = 0
    for r in rows:
        key = (int(r['n']), int(r['k']))
        vals = {b: car[b][key] for b in pure}
        for b, c in cols.items():
            if ('' if vals[b] is None else str(vals[b])) != r[c]:
                bad += 1
                print('MISMATCH', key, c, vals[b], r[c])
        top_ = max([vals[b] for b in cols if vals[b] is not None] + [1])
        names = '; '.join(nm for b, nm in PUB_NAMES if vals[b] == top_) if top_ >= 2 else ''
        strict = max([vals[b] for b in cols if b != 'fm' and vals[b] is not None] + [vals['fm3'] or 1, 1])
        no_k1 = max([vals[b] for b in cols if b != 'fm_k1' and vals[b] is not None] + [1])
        neither = max([vals[b] for b in cols if b not in ('fm', 'fm_k1') and vals[b] is not None] + [vals['fm3'] or 1, 1])
        flag = '; '.join(([] if strict >= top_ else ['rests on the Feng-Ma range k = 2']) +
                         ([] if no_k1 >= top_ else ['rests on the Feng-Ma n odd, k = 1 case (one restatement)']))
        if neither < top_ and not flag:
            flag = 'rests on the Feng-Ma range k = 2 or its n odd, k = 1 case (either suffices)'
        best = max(top_, int(r['gv_d']), int(r['yz_modeA_d']), int(r['yz_tight_d']))
        if (str(top_), names, flag, str(best)) != (r['best_published_d'], r['best_published_by'], r['best_published_flag'], r['proven_d']):
            bad += 1
            print('MISMATCH', key, top_, names, flag, best)
    print('published columns rechecked at %d cells: %d mismatches' % (len(rows), bad))
    return bad == 0


def U(n, k, d, mode):
    """Exact failure bound; below 1 means existence is proved."""
    if mode == 'gv':
        V = sum(Y.comb(n, i) * 3 ** i for i in range(d))
        return Y.Fraction((V - 1) * (2 ** (n + k) - 1), 2 ** (2 * n) - 1)
    if n - k - 1 < 1:
        return Y.Fraction(10 ** 9)
    ctx = Y.Ctx(n, d, n, need_exact_B=False)
    P1, EZ, tl = Y.terms(ctx, k, mode)
    return Y.best_L_all(P1, EZ, tl)[0]


def claim(n, k, d, mode):
    if mode == 'P':
        b = published_at(n, k)[0]
        return d <= b, Y.Fraction(1 if d > b else 0)
    u = U(n, k, d, mode)
    return u < 1, u


def check_row(r, full):
    n, k, d = int(r['n']), int(r['k']), int(r['proven_d'])
    mode = MODES[r['proven_by'].lower()]
    ok, u = claim(n, k, d, mode)
    good = ok
    if mode == 'P':
        b, names, flag, _ = published_at(n, k)
        msgs = ['[[%d,%d,>=%d]] by published bounds (%s): recomputed %d' % (n, k, d, names, b)]
        if b != d or names != r['best_published_by'] or flag != r.get('best_published_flag', flag):
            good = False
            msgs.append('MISMATCH with the listed value, names or flag')
    else:
        msgs = ['[[%d,%d,>=%d]] by %s: U = %.6g' % (n, k, d, mode, float(u))]
        if 'best_published_d' in r and r['best_published_d']:
            b, names, flag, _ = published_at(n, k)
            if b != int(r['best_published_d']) or names != r['best_published_by'] or b >= d:
                good = False
                msgs.append('best_published_d MISMATCH or not below proven_d (recomputed %d)' % b)
            else:
                msgs.append('best published %d < %d' % (b, d))
    if 'table_upper' in r and r['table_upper'] and d > int(r['table_upper']):
        good = False
        msgs.append('above the table upper bound %s' % r['table_upper'])
    if full and mode != 'P':
        for col, mo in (('gv_d', 'gv'), ('yz_modeA_d', 'A'), ('yz_tight_d', 'XB')):
            dc = int(r[col])
            if dc >= 2:
                a, ua = claim(n, k, dc, mo)
                if not a:
                    good = False
                    msgs.append('%s=%d NOT reached (U=%.4g)' % (col, dc, float(ua)))
            b, ub = claim(n, k, dc + 1, mo)
            if b:
                good = False
                msgs.append('%s=%d is not the largest: d+1 also reached (U=%.4g)' % (col, dc, float(ub)))
        msgs.append('each bound largest at its listed d')
    return good, '; '.join(msgs)


def selftest():
    known = [(104, 39, 13, 'XB'), (112, 41, 14, 'XB'), (113, 42, 14, 'XB'), (79, 13, 14, 'XB'), (80, 32, 10, 'XB'),
             (104, 39, 12, 'A'), (250, 0, 49, 'gv'), (102, 6, 20, 'P'), (116, 40, 14, 'P'), (256, 0, 50, 'P'),
             (176, 9, 33, 'P')]
    false = [(104, 39, 14, 'XB'), (79, 13, 15, 'XB'), (104, 39, 13, 'A'), (250, 0, 50, 'gv'), (20, 10, 6, 'XB'),
             (102, 6, 21, 'P'), (116, 40, 15, 'P'), (256, 0, 51, 'P'), (176, 9, 34, 'P')]
    bad = 0
    for c in known:
        ok, u = claim(*c)
        print('known  [[%d,%d,>=%d]] %-2s U=%.6f %s' % (c + (float(u), 'CONFIRMED' if ok else 'FAILED')))
        if c[3] == 'P':
            print('       published value %d by %s' % published_at(c[0], c[1])[:2])
        bad += not ok
    for c in false:
        ok, u = claim(*c)
        print('false  [[%d,%d,>=%d]] %-2s U=%.4g %s' % (c + (float(u), 'refused, as it must be' if not ok else 'WRONGLY CONFIRMED')))
        bad += ok
    print('SELFTEST', 'PASSED' if bad == 0 else 'FAILED (%d)' % bad)
    return bad == 0


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == '--selftest':
        return 0 if selftest() else 1
    if argv[0] == '--published-all':
        return 0 if published_all_check(argv[1]) else 1
    if argv[0] == '--cell':
        n, k, d = map(int, argv[1:4])
        mode = MODES[argv[4].lower()] if len(argv) > 4 else 'XB'
        ok, u = claim(n, k, d, mode)
        print('[[%d,%d,>=%d]] by %s: U = %.9g -> %s' % (n, k, d, mode, float(u), 'CONFIRMED' if ok else 'NOT PROVED by this bound'))
        return 0 if ok else 1
    path = argv[0]
    rows = list(csv.DictReader(open(path, encoding='utf-8', newline='')))
    full = '--full' in argv
    if '--sample' in argv:
        num = int(argv[argv.index('--sample') + 1])
        seed = int(argv[argv.index('--seed') + 1]) if '--seed' in argv else 1
        rows = random.Random(seed).sample(rows, min(num, len(rows)))
    elif '--rows' in argv:
        a, b = argv[argv.index('--rows') + 1].split(':')
        rows = rows[int(a):int(b)]
    t0 = time.time()
    fails = 0
    for r in rows:
        ok, msg = check_row(r, full)
        fails += not ok
        print('%s  %s  (%.0f s)' % ('CONFIRMED' if ok else 'FAILED   ', msg, time.time() - t0), flush=True)
    print('checked %d claims: %d confirmed, %d failed' % (len(rows), len(rows) - fails, fails))
    return 0 if fails == 0 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
