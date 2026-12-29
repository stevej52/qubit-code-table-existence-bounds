# Replaying TR-CODEX

All calculations used 64-bit CPython 3.7.4, standard library only, on the desktop at BelowNormal priority. Use the same Python version to reproduce the random draws. No network requests or packages are needed. All input files are read-only. Use a fresh working directory, as the scripts use exclusive creation for records and results.

## Verify this run without rerunning the search

In the delivered folder with the original comparator still available at its recorded path, run

    python -B validate.py

The verifier reads and checks the original input hash, every positive-dimension row, both versions of the comparison, the sample, and the coverage of the certificates. It needs no internet access. For file integrity, check SHA256SUMS.txt against the local folder contents. The manifest excludes itself.

## Recompute from the captured public table

In an empty directory, place copies of the .py files, live.html, live.json, PLAN.md and PROOF.md. Keep the original raw table. No need to visit the site again. The public table was fetched in one GET at the address recorded in live.json. SHA-256 values bind these calculations to that snapshot. The fresh timestamps and memory readings in a new run will differ.

First do the paper-only calculation.

    python -B small.py
    python -B audit.py
    python -B seal.py
    python -B pools.py
    python -B cross.py

The first test checks 180 XOR sums, 9,957 small class sets and 2,660 full fraction evaluations of seven tests each. The production calculation creates BLIND.csv and FREEZE.json. The sample files and both manifests fix the inputs and draws. The distinct verifier cross.py checks the two primary variants and the two optimized-cutoff variants at the input and next distance, with the d=1 base case treated analytically. On the delivered run it made 257,272 nontrivial boundary decisions, plus an independent parse of all table entries.

For the additional method described by the list builders, use

    python -B pilot.py
    python -B matched.py
    python -B complete.py
    python -B witness.py
    python -B compare.py --write
    python -B validate.py --blind-copy
    python -B margin.py

Only the comparison and final validation need the list builders CSV. To use an identical CSV at another location give its path as a quoted argument after --write. Supply an absolute path for future validation. The expected comparator hash is in compare.py. The first comparison file is never used to derive the new bounds. Both matched.py and witness.py operate on length, distance and independently calculated quantities. compare.py verifies the input and output digests before joining.

pilot.py prints the nine rounded-down totals at scale 10^18, followed by the component costs. For the cases labelled B, use the commuting count with the looser product bounds, as in the worked examples. The actual tight column retains the product factors. matched.py returns the first successful cutoff for the largest k, without minimizing the probability at that k. The integer in FRONTIERS.csv divided by 2^800 is an upper bound. In CERTIFICATES.csv the denominator is 2^768. For a listed cell locate the certificate at the same n and d with max_k at least k. Additional stabilizer checks give the smaller k while preserving purity.

The recorded BLIND.csv, DRAWS.csv, FRONTIERS.csv, MATCHED.csv, CERTIFICATES.csv, TR-CODEX.csv, TR-CODEX-BLIND.csv, CHECK-SAMPLE.csv and DETAIL.csv are deterministic. Compare their hashes to SHA256SUMS.txt. The table HTML is a raw input capture, retained locally for verification.
