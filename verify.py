#!/usr/bin/env python3
r"""verify.py: recheck listed existence claims in exact arithmetic (Python integers and fractions, no floating point).

For a row (n, k, proven_d, proven_by) of a file in data/, it recomputes the failure bound U of the argument named in
proven_by at (n, k, proven_d) and confirms U < 1, which proves that a pure [[n,k,>=proven_d]] qubit stabilizer code
exists. With --full it also confirms, for each of the three bounds, that its listed value is the largest it gives at
that cell (U < 1 at the listed d, U >= 1 at d + 1). It checks proven_d <= table_upper as well.

    python verify.py --selftest                         # 7 known cells, plus false claims it must refuse
    python verify.py --cell 104 39 13 tight             # one claim: n k d and the bound (gv, modeA, tight)
    python verify.py data/raised-above-explicit-construction.csv --sample 20 --seed 1
    python verify.py data/k0-states-plain-gv.csv --rows 0:140 --full

Standard library only. Time grows with n: about 1 s per claim at n = 100 and 10 s at n = 200 on a laptop.
The argument is that of C. Yuan and R. Zhu, arXiv:2611.16447, Section 4; the finite evaluation is this project's
(see README.md). Exit code 0 only when every checked claim is CONFIRMED."""
import csv, os, random, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'programs'))
import yz_bound as Y

MODES = {'gv': 'gv', 'plain gv': 'gv', 'modea': 'A', 'paper lemmas (mode a)': 'A', 'tight': 'XB',
         'with extra count (tight)': 'XB'}


def gv_ok(n, k, d):
    V = sum(Y.comb(n, i) * 3 ** i for i in range(d))
    return (V - 1) * (2 ** (n + k) - 1) < 2 ** (2 * n) - 1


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
    u = U(n, k, d, mode)
    return u < 1, u


def check_row(r, full):
    n, k, d = int(r['n']), int(r['k']), int(r['proven_d'])
    mode = MODES[r['proven_by'].lower()]
    ok, u = claim(n, k, d, mode)
    msgs = ['[[%d,%d,>=%d]] by %s: U = %.6g' % (n, k, d, mode, float(u))]
    good = ok
    if 'table_upper' in r and r['table_upper'] and d > int(r['table_upper']):
        good = False
        msgs.append('above the table upper bound %s' % r['table_upper'])
    if full:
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
             (104, 39, 12, 'A'), (250, 0, 49, 'gv')]
    false = [(104, 39, 14, 'XB'), (79, 13, 15, 'XB'), (104, 39, 13, 'A'), (250, 0, 50, 'gv'), (20, 10, 6, 'XB')]
    bad = 0
    for c in known:
        ok, u = claim(*c)
        print('known  [[%d,%d,>=%d]] %-2s U=%.6f %s' % (c + (float(u), 'CONFIRMED' if ok else 'FAILED')))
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
