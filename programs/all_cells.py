r"""Every cell n = 1..256, k = 0..n of the qubit table: the largest d for which each bound proves that a pure
[[n,k,>=d]] qubit stabilizer code exists.

  gv_d        plain quantum Gilbert-Varshamov bound (random isotropic (n-k)-space, union bound)
  yz_modeA_d  finite evaluation of Yuan and Zhu, arXiv:2611.16447, Section 4, with the paper's closed forms
  yz_tight_d  the same argument with the exact products of the proofs of Lemmas 4.7 and 4.8, exact E[Z], and a
              proven character-sum bound for the case c != 0
  proven_d    the largest of the three

No table is needed: this writes only our own values. compare_table.py then compares them with a copy of the table.
Usage:  python -I -B all_cells.py OUT.csv [workers]      (about 5 minutes with 12 processes)"""
import csv, os, sys, time
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E

NMAX = 256


def job(nd):
    return E.nd_kmax(*nd)


def d_gv0(n):
    d = 1
    while E.gv_kmax(n, d + 1) >= 0:
        d += 1
    return d


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out = sys.argv[1]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else max(1, (os.cpu_count() or 2) - 1)
    t0 = time.time()
    pairs = [(n, d) for n in range(1, NMAX + 1) for d in range(2, d_gv0(n) + 5)]
    pairs.sort(key=lambda x: -x[0])
    K, logs = {}, []
    with Pool(workers) as p:
        for i, r in enumerate(p.imap_unordered(job, pairs, chunksize=4)):
            K[(r[0], r[1])] = r[2:5]
            logs += r[6]
            if i % 1000 == 0:
                print('%d/%d %.0fs' % (i, len(pairs), time.time() - t0), flush=True)
    for n in range(1, NMAX + 1):            # the top d tried at every n must give nothing
        assert max(K[(n, d_gv0(n) + 4)]) < 0, ('extend the d range', n)
    byn = {}
    for (nn, d), ks in K.items():
        byn.setdefault(nn, []).append((d, ks))
    rows = []
    for n in range(1, NMAX + 1):
        for k in range(0, n + 1):
            ds = [1, 1, 1]
            for d, ks in byn[n]:
                for j in range(3):
                    if ks[j] >= k and d > ds[j]:
                        ds[j] = d
            rows.append([n, k, ds[0], ds[1], ds[2], max(ds)])
    with open(out, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['n', 'k', 'gv_d', 'yz_modeA_d', 'yz_tight_d', 'proven_d'])
        w.writerows(rows)
    for l in logs:
        print(l)
    print('cells %d, done in %.0f s' % (len(rows), time.time() - t0))


if __name__ == '__main__':
    main()
