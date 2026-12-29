# Existence bounds above the qubit code table, n up to 256

**Publisher:** Steven Joseph Johnson  
**Version:** 1.0.0, 29 December 2026

## What this is

For every cell `(n, k)` of the table of best-known qubit stabilizer codes at
[codetables.de](https://www.codetables.de/) (Markus Grassl), with `n` from 1 to 256 and `k` the number of logical
qubits, this repository gives **the largest `d` proved by the bounds evaluated here** that a qubit stabilizer code
`[[n,k,>=d]]` exists. Those bounds are the published finite existence bounds we found (each carried to neighbouring
cells by the standard rules), and our finite evaluation of the counting argument of Chen Yuan and Ruiqi Zhu. It lists
the cells where **our evaluation is above both the table's lower bound and every published finite bound evaluated
here**. It lists separately, credited to their authors, the cells where a published bound already gives our value or
lies above the table.

**These are existence statements only. No check matrix is given, and none follows from the argument.** Each statement
is about pure codes with distance at least the value given (KKKS Lemma 30 and the carried values may be impure; see
below). The bound is decided rigorously. Decisions use exact fractions near the threshold, and every listed `k >= 1`
cell also had an independent integer-interval evaluation by a second program. Nothing is sampled.

Our argument is that of **Chen Yuan and Ruiqi Zhu**, *arXiv:2611.16447* (v1, 12 November 2026), Section 4 (Lemmas 4.6
to 4.8, and the proofs of Lemma 4.11 and Theorem 4.1). Yuan and Zhu state their result only for large enough `n`, with
unspecified constants, and give no finite sizes. The finite evaluation, cell by cell, is this project's work (see
[Credit](#credit)). No claim of publication priority is made. **Our results come in two tiers, and only the first rests
on the paper alone:**

1. **The paper's own finite lemmas** (column `yz_modeA_d`, "mode A"). Above the table and every published bound
   evaluated here: **10,197 cells** with `k >= 1` (1,321 in the main list and 8,876 above a table GV entry); 497 of
   them are 2 above the table.
2. **With an additional counting step that is not in the paper** (column `yz_tight_d`, "tight"). Above the table and
   every published bound evaluated here: **12,850 cells** with `k >= 1` (1,677 in the main list and 11,173 above a
   table GV entry). Of these, 2,142 are 2 above the table, and 24 are 2 above the best published bound. In the case
   where a dependent set of short words adds up to a nonzero word `c`, only tuples whose sum commutes with every member
   can occur (the paper notes this at the start of the proof of Lemma 4.8). This project bounds their number by a
   character sum, and the full proof is in [`PROOF-EXTRA-STEP.md`](PROOF-EXTRA-STEP.md). **The tight column must not
   be attributed to Yuan and Zhu alone.**

**Published bounds come first.** Feng and Ma's 2004 finite bound, carried to fewer logical qubits and to one more
qubit, raises **5,715 cells with `k >= 1`** of the 4 November table copy, each by 1 (5,656 if Feng-Ma's range is read
as `k >= 3` and its `n` odd, `k = 1` case is left out), and Yuan and Zhu's own earlier
Theorem A.1 raises all **140 cells with `k = 0`** from `n = 117` to 256 (by 2 to 29). At **3,509 cells** where our
bounds raise the table (414 above an explicit construction, 3,095 above a GV entry), Feng-Ma already gives our value.
Those cells are credited to Feng and Ma and are not counted as ours. They are in
[`data/reached-by-published-bound.csv`](data/reached-by-published-bound.csv). At 235 cells with `k >= 1` a published
bound is above both of our Yuan-Zhu values.

Table values are cited per cell as facts: "as listed at codetables.de on 4 November 2026", read from the snapshot
described under [The table copy](#the-table-copy-and-the-live-check). The table's constructions and matrices are not
copied.

## The main list: 1,677 cells above an explicit construction and every published bound

[`data/raised-above-explicit-construction.csv`](data/raised-above-explicit-construction.csv) holds the **1,677 cells
with `k >= 1` where the table, as listed on 4 November 2026, gives an explicit construction for its lower bound, and
our bound proves that a pure code exists with a distance above that lower bound and above every published finite bound
evaluated here.**

- The proven `d` is 1 above the table's lower bound at 1,556 cells and **2 above at 121 cells**, never more. It is 1
  above the best published bound at 1,673 cells and 2 above at 4. At 118 of the 121 cells with a raise of 2, Feng-Ma
  raises the table by 1, so we are 1 above Feng-Ma there.
- Mode A alone puts 1,321 of the cells on the list; its value is the listed `d` at 1,318 of them, and at `[[252,119]]`,
  `[[253,110]]` and `[[253,120]]` the tight column is one higher still. The tight column adds 356 cells.
- `n` runs from 79 to 256, and the proven `d` from 5 to 32.
- At 1,544 of the 1,677 cells the table's lower bound equals the plain Gilbert-Varshamov value `gv_d`; at the other 133
  it is above it.
- **Other explicit codes.** The table copy is from 4 November 2026, and explicit codes have been published since. The
  column `best_known_d` gives the best distance known to this project's map (edition 2) at the cell: the table, other
  public sources, codes that follow from those by the standard rules, and our own codes. Against that:
  - at **849** of the 1,677 cells the proven `d` is above every explicit code the map knows and above every published
    bound evaluated here (by 1 at 769 cells, by 2 at 80);
  - at 714 cells a known explicit code already has the proven `d`;
  - at 114 cells a known explicit code is better than the proven `d`; there this list adds nothing.

  The map's sources are listed in its own repository,
  [stevej52/qubit-stabilizer-code-map](https://github.com/stevej52/qubit-stabilizer-code-map). The map can miss codes,
  so a positive `raise_over_best_known` is "above every code we know of", not "above every code".
- **Against the earlier draft of this list.** Counted against the table alone, 2,091 cells above an explicit
  construction were raised. At 1,048 of those 2,091 cells, an explicit code known to the map already reaches (840) or
  beats (208) the proven `d`. At 414 of them Feng-Ma's 2004 bound already gives the proven `d`. Counting Feng-Ma and
  the other published bounds too, the proven `d` is above every known explicit code and every published bound at 849
  cells.
- The smallest cells with a raise of 2 over the table:

  | Cell | Table lower bound (4 Nov 2026) | Best published bound | Best known to the map | Proven to exist |
  |---|---:|---:|---:|---:|
  | `[[104,39]]` | 11 | 12 (Feng-Ma) | 12 | 13 |
  | `[[112,41]]` | 12 | 13 (Feng-Ma) | 13 | 14 |
  | `[[113,42]]` | 12 | 13 (Feng-Ma) | 13 | 14 |
  | `[[116,40]]` | 13 | 14 (Feng-Ma) | 13 | 15 |
  | `[[124,42]]` | 14 | 15 (Feng-Ma) | 14 | 16 |

  On the live pages (29 December 2026) these five lower bounds come from cyclic, BCH or stored-matrix constructions,
  with pages dated 2006-04-03.

## The other lists

- [`data/raised-above-gv-entry.csv`](data/raised-above-gv-entry.csv): **11,173 cells with `k >= 1`** where the table
  copy has no construction ("missing construction") and our bound is above the table and every published bound
  evaluated here. These cells are 1 above the table at 9,152 and 2 above at 2,021, and 2 above the best published bound
  at 20. At these cells a stronger existence bound replaces a weaker one; nothing explicit is beaten.
- [`data/reached-by-published-bound.csv`](data/reached-by-published-bound.csv): **3,509 cells with `k >= 1`** where our
  bounds raise the table but Feng and Ma's 2004 bound already gives that value (all by 1). **Credited to Feng and Ma,
  not to us.** At 5 of them the value rests on the range `k = 2` (see below).
- [`data/published-bounds-table-does-not-show.csv`](data/published-bounds-table-does-not-show.csv): the **227 other
  cells where a published bound is above the table**, credited to it:
  - the **140 cells with `k = 0`**, from `n = 117` to 256, raised by 2 to 29 by Yuan and Zhu's Theorem A.1 (and,
    carried down, by Feng-Ma). At all 140 our plain GV value equals Theorem A.1. At 13 of them Feng-Ma's `n` odd,
    `k = 1` case, carried down, gives 1 more (flagged). **We claim none of these cells**;
  - **87 cells with `k >= 1`** raised by 1 by Feng-Ma that our bounds do not raise (8 above an explicit construction,
    79 above a GV entry). Of these, 30 rest on the range `k = 2`, 21 on the `n` odd, `k = 1` case, and 3
    (`[[196,1]]`, `[[206,1]]`, `[[238,1]]`) on one or the other (either suffices).
- [`data/all-cells-proven-d.csv`](data/all-cells-proven-d.csv): every value at all 33,152 cells, with no table values,
  for anyone who wants to compare with another copy of the table.
- [`data/live-check-2026-12-29.csv`](data/live-check-2026-12-29.csv): the 25 cells opened live (below). Its column
  `proven_d` is our Yuan-Zhu value as checked then.

## The published finite bounds evaluated here

Each is evaluated exactly (integers only) at every cell, then **carried** by Calderbank, Rains, Shor and Sloane (1998),
Theorem 6:
- (c) fewer logical qubits, `[[n,k,d]] -> [[n,k-1,d]]`, for `k >= 2` always and for `k = 1` only from a pure code; a pure
  code stays pure;
- (a) one more qubit, `[[n,k,d]] -> [[n+1,k,d]]`, for `k >= 1`. The longer code is not pure, so it is not carried on to
  `k = 0`.

`best_published_d` is the largest carried value. Below, `V(d) = sum_{i<d} C(n,i) 3^i`, and `r = n - k`.

| Column | Bound | Statement used (qubits) | Read? |
|---|---|---|---|
| `kkks30_d` | Ketkar, Klappenecker, Kumar and Sarvepalli, IEEE Trans. Inf. Theory 52 (2006), [arXiv:quant-ph/0508070](https://arxiv.org/abs/quant-ph/0508070), Lemma 30 | `k >= 1`: `(2^(n+k) - 2^(n-k)) (V(d) - 1) < 4^n - 1`; the code need not be pure | full text (arXiv v2) |
| `fm_d` | K. Feng and Z. Ma, IEEE Trans. Inf. Theory 50 (2004), Theorem 1.4 | pure; `r` even, `2 <= k <= n - 2`: `V(d) < 2^(r+2)` | **original not read (paywalled)**; used as restated by Galindo and Hernando ([arXiv:1403.4060](https://arxiv.org/abs/1403.4060)), by Yuan and Zhu ([arXiv:2601.18590](https://arxiv.org/abs/2601.18590), Lemma 2.4), and by Aswanth and Kashyap ([arXiv:2610.14192](https://arxiv.org/abs/2610.14192)), which agree once Galindo and Hernando's denominator is read as `q^2 - 1` |
| `fm_k1_d` | Feng and Ma, the case `n` odd, `k = 1` | `2^n + 1 > sum_{1<=i<d} C(n,i) (2 * 3^(i-1) + (-1)^(i+1) 3^(i-1))`; treated as pure | original not read; **one restatement only** (Galindo and Hernando) |
| `jx_d` | C. Jin and C. Xing, ISIT 2011, [arXiv:1308.3578](https://arxiv.org/abs/1308.3578), Corollary 4.3 | pure; `1 <= r <= n`: `r (V(d) - 1) prod_{i<r} (2^(2n-2i-1) - 1) < prod_{i<r} (2^(2n-2i) - 1)` | full text |
| `yz_a1_d` | C. Yuan and R. Zhu, [arXiv:2601.18590](https://arxiv.org/abs/2601.18590), Theorem A.1 | pure to `d`; `1 <= r <= n`, `4(d - 1) < 3n`: `(2^(n+k) - 1) V(d) < 4^n` | full text, with its proof |

- **The range of Feng-Ma.** Yuan and Zhu, arXiv:2611.16447, Lemma 2.6, state Feng-Ma's range as `k >= 3`; the other
  restatements give `k >= 2`. We use the wider range to decide what is beyond published bounds, which can only shorten
  our list. Cells whose published value rests on `k = 2` are flagged in `best_published_flag`. So are cells that rest
  on the `n` odd, `k = 1` case, and cells that rest on one or the other of the two (either suffices).
- **The table's GV entries.** At all 15,011 cells that the table copy marks "missing construction", its lower bound
  equals KKKS Lemma 30 exactly. We observed this in the data; the table does not cite it.
- **Left out: KKKS Lemma 31** (an `F_4`-linear version). Read with `k >= 1`, its statement gives `[[3,1,2]]`
  (`(2^4 - 2^2) * 3 = 36 < 63`), which does not exist: the table's upper bound at `[[3,1]]` is 1. Its proof uses
  transitivity on all nonzero vectors, which fails for Hermitian codes. `programs/tests/test_published.py` shows the
  `[[3,1,2]]` case.
- **Also read, adding nothing here:** Ekert and Macchiavello (1996) and Gottesman (1997) state bounds for general
  codes, not stabilizer codes. Calderbank, Rains, Shor and Sloane (1998) contain no finite GV statement. Aswanth and
  Kashyap's own Corollary 3(a) and Calderbank, Rains, Shor and Sloane (PRL 1997, Theorem 2) raise no cell.
- **Our `gv_d`** is the plain union bound for a uniformly random isotropic space, `(V(d) - 1)(2^(n+k) - 1) < 4^n - 1`.
  For `k >= 1` it is never above KKKS Lemma 30, and at `k = 0` it equals Theorem A.1 at every `n`. We did not find our
  exact form stated in a source, so it is not counted as published, and it adds nothing beyond the published bounds.
- The published evaluators were written independently by two Claude Opus 5.5 helpers on 29 December 2026: an
  independent reviewer, and an independent literature search that did not see the review. Both are in
  [`programs/published.py`](programs/published.py). `programs/tests/test_published.py` checks that the two Feng-Ma
  programs agree at all 16,129 cells in range. `verify.py --published-all` recomputes every published column at all
  33,152 cells with a third, separately written evaluation. **Codex's independent check (below) was of our own
  columns only and did not include Feng-Ma or any other published bound.**

## Independent check

Independent check of our own columns `gv_d`, `yz_modeA_d` and `yz_tight_d` (Codex, OpenAI, 29 December 2026; files in
[`independent-check/`](independent-check), see its README). It was made on an earlier draft of these lists, counted
against the table alone (16,359 cells with `k >= 1`). Our three columns have not changed since.

- **Blind stage.** Codex read Yuan and Zhu itself and wrote its own exact finite evaluation of Lemmas 4.6 to 4.8 and
  4.11 (integers and fractions, no floating point in any decision; plan and proof in `PLAN.md` and `PROOF.md`). It
  sealed its results by SHA-256 at 00:38:48 Pacific, **before** it opened our list (first read 00:39:23). Comparison
  values came from Markus Grassl's live whole table, fetched once at 00:28:11 (33,152 entries). Against the table
  alone, our mode A raised 15,243 cells with `k >= 1` and Codex's blind primary test 14,830. The difference comes from
  the conventions:
  - Codex's primary test keeps the exact `p` and the intermediate form (7)-(8) of Lemma 4.8, about half the closed
    form (6), and sums every circuit size up to `2(k+1)+1` with no Markov term;
  - ours uses the paper's closed forms with the best cutoff `L`.

  At the listed cells our mode A is never below Codex's primary test and is one higher at 712 cells; 413 of those are
  raises (15,243 - 14,830). Its primary test matched 12,886 of our listed distances and was one lower at the other
  3,473 (`BLIND-DIFF.csv`). Its best blind variant (odd circuits and an optimized Markov cutoff) matched 13,826. No
  blind variant raised an unlisted cell or exceeded an upper bound.
- **Matched stage.** Codex then implemented our additional counting step from our written description, without reading
  or running our programs (`MATCHED-PROOF.md`), and **confirmed all 16,359 cells with `k >= 1` then listed**. The
  tight column gives +1 at 14,217 and +2 at 2,142 over the table, never more. Codex also reproduced our `gv_d` and
  `yz_modeA_d` at every listed cell, and found **no omitted raise among the 16,537 cells not listed**. A second checker
  of its own confirmed every one of 6,275 positive certificates with different arithmetic.
- **The table.** All 16,359 cells then listed match the live table (29 December 2026) at both bounds. No proven value
  exceeds a live upper bound.
- **Scope.** The 140 `k = 0` cells were outside this check, and so were the published bounds. It audits the numerical
  list only, not priority and not the map's best-known labels.
- `TR-CODEX.csv` keeps Codex's columns `your_d` (its tight value), `our_d` and `agree` for all 32,896 cells with
  `k >= 1`; the table's bounds were removed from it.

## Columns

| Column | Meaning |
|---|---|
| `n`, `k` | the cell (`k` logical qubits) |
| `table_lower`, `table_upper` | the table's bounds as listed at codetables.de on 4 November 2026 (cited, see below) |
| `table_lists_construction` | `yes` if the table copy gives a construction for the lower bound; `no (missing construction)` otherwise |
| `proven_d` | in the two `raised-above` lists: our value, the larger of `yz_modeA_d` and `yz_tight_d`; in the two published lists: `best_published_d`; in `all-cells-proven-d.csv`: the largest of every column, the largest `d` proved by the bounds evaluated here |
| `proven_by` | `paper lemmas (mode A)`, `with extra count (tight)` or `published bound` |
| `raise_over_table` | `proven_d - table_lower` |
| `kkks30_d`, `fm_d`, `fm_k1_d`, `jx_d`, `yz_a1_d` | the published bounds above, carried (blank where a bound gives nothing at or near the cell) |
| `best_published_d`, `best_published_by` | their largest value and the bounds that attain it |
| `best_published_flag` | set when that value rests on the Feng-Ma range `k = 2`, on its `n` odd, `k = 1` case, or on one or the other of the two (either suffices) |
| `raise_over_best_published` | `proven_d - best_published_d` |
| `modeA_beyond_published` | `yes` if mode A alone is above both the table and every published bound |
| `gv_d` | plain union bound for a uniformly random isotropic space (see above) |
| `yz_modeA_d` | finite Yuan-Zhu with the paper's closed forms for Lemmas 4.7 and 4.8 (the conservative column) |
| `yz_tight_d` | finite Yuan-Zhu with the additional count (see below) |
| `our_d` | in the published lists: the largest of `gv_d`, `yz_modeA_d`, `yz_tight_d` |
| `best_known_d`, `best_known_kind` | the best distance known to the project's map at the cell, and its kind: `table`, `public`, `derived` (follows from public codes by standard rules) or `ours` |
| `raise_over_best_known` | `proven_d - best_known_d` (negative: a known code is better) |

## The argument, in short

Let `m = n - k - 1`. Choose a uniformly random isotropic `m`-dimensional subspace `C` of the symplectic space
`F_2^{2n}`, and let `B` be the set of Pauli strings of weight below `d`. The construction fails only if:
- (i) `C` meets `B` outside 0;
- (ii) the number `Z` of nonzero short words in the commutant of `C` is larger than a chosen `L` (Markov's inequality);
- (iii) the short classes are linearly dependent modulo `C` in a minimal set of size `3 <= t <= L`.

If none of these happens, one further check that anticommutes with every short class (Lemma 4.6) gives an
`(n-k)`-dimensional isotropic space whose commutant has no nonzero word of weight below `d`: a pure `[[n,k,>=d]]` code.
The bound `U` adds the probabilities of (i) to (iii); `U < 1` proves existence.

- **Mode A** follows the paper step by step. It replaces the paper's asymptotic estimate (Lemma 4.9) by the exact count
  `N_t` of `t`-tuples in `B` that add up to zero, the quantity that estimate bounds. It keeps the paper's closed forms
  `2^{-m r}` (Lemma 4.7) and `2^{-m t - 2(n-m) + t}` (Lemma 4.8). Two valid sharpenings are used: `Pr[Z > L] <=
  E[Z]/(L+1)` (the paper has `E[Z]/L`), and cutoffs `L = 0, 1, 2` are allowed, with no circuit term.
- **Tight** keeps the products from the proofs of Lemmas 4.7 and 4.8 (each factor an upper bound) and the exact
  expected value of `Z`. In the case where the dependent set adds up to a nonzero word `c`, it counts only tuples whose
  sum commutes with every member, bounded by a character sum; the other tuples have probability zero, as the proof of
  Lemma 4.8 notes. **That count is not in the paper**; it was added in this project and checked (see below).
- From `[[n,k,>=d]]` one gets `[[n,k-1,>=d]]` by fixing a logical qubit. A cell's value is the largest `d` whose
  largest `k` reaches the cell.

## How it was computed and checked

- Programs (in [`programs/`](programs)):
  - `yz_bound.py`: the bound in exact integers and fractions;
  - `engine.py`: for each `n` and `d`, the largest `k` each of our bounds reaches. It decides in floating point (base
    2) when `U < 0.999` or `U > 1.001`, and with exact fractions otherwise;
  - `all_cells.py`: our values at the whole table;
  - `published.py` and `add_published.py`: the published bounds, carried, added to every cell;
  - `compare_table.py`: the four lists.

  The whole-table run of our bounds took 289 s with 12 processes on a laptop, at a peak of 212 MB. The published bounds
  take a few seconds.
- **No value exceeds an upper bound.** At none of the 33,152 cells does any column exceed the table's upper bound.
- **Controls.** 2,086 cells have an exact table value (lower bound = upper bound) and a proven `d` of at least 2. The
  bounds reach the exact value at 640 and stay below it at the rest; they never go above. An earlier control covered
  5,004 claims at `n = 4` to 36 and `n = 44, 52, 64`: none above the upper bound.
- **Exact spot checks.** Seven raised cells were recomputed fully in fractions. At each the listed `d` is reached
  (`U` = 0.15 to 0.54) and `d + 1` is not (`U` >= 35): `[[79,13,14]]`, `[[80,32,10]]`, `[[104,39,13]]`,
  `[[112,41,14]]`, `[[113,42,14]]`, `[[200,43,30]]`, `[[200,47,29]]`. The floating-point values agree with exact
  arithmetic to 7e-15 relative.
- **Small sizes.** `programs/tests/test_small.py` checks the counts against direct enumeration at 2 to 4 qubits, and
  the probabilities of Lemmas 4.7 and 4.8 against an enumeration of all isotropic subspaces at 3 qubits.
  `check_modeB.py` checks the character-sum count against the exact count. `run_cases.py` reproduces nine finite cases
  first evaluated by Codex, with a separately written program. `test_published.py` checks the published evaluators.
- The release checks are listed under [Versions](#versions).

## The table copy and the live check

- **The copy.** Table values are those of Markus Grassl's tables at codetables.de as read on 4 November 2026. They come
  from Marin Girard's snapshot of codetables.de taken 4 November 2026, the file `comparison/codetables-2026-11-04.csv`
  in his repository
  [MarinAndreGirard/qubit-stabilizer-codes-2026](https://github.com/MarinAndreGirard/qubit-stabilizer-codes-2026)
  (commit `1dfc1a45364bfafeb5226227761ee0c335dce39e`; file SHA-256
  `5edaa62541b8db25753ede6c26a1c61b5ee2a33a63010f1fa4c1ac6f78149d6b`). The repository accompanies
  [arXiv:2611.08744](https://arxiv.org/abs/2611.08744); it is MIT for code and CC BY 4.0 for Girard's own codes and data,
  and the snapshot itself is Markus Grassl's published data, not covered by those licences. **The snapshot is not
  included here.** We quote single cell values from it as cited facts, and `compare_table.py` reads it from a local
  copy and checks its hash. The table marks "missing construction" at 15,011 cells (`n = 100` to 256), and at each of
  them its lower bound equals KKKS Lemma 30.
- **The live check (29 December 2026).**
  - **Whole table, our earlier list.** All 16,359 cells with `k >= 1` listed in the earlier draft, and the absence of
    unlisted raises by our columns, were checked against the live whole table (one request; Codex).
  - **Single pages.** 25 cell pages were opened one at a time, 4 seconds apart: the five cells with a raise of 2 above,
    ten cells with a raise of 1 (`n` = 99 to 222), five `k = 0` cells and five "missing construction" cells. **All 25
    agree with the 4 November copy in both bounds.** One "missing construction" page, `[[127,10,23]]`, says
    "Construction type: GV".
  - **`k = 0`.** The 140 `k = 0` cells were checked live at only those 5 pages.
  - **Not checked live.** The published-bound lists were not checked against the live table.

## How to check it yourself

You need Python 3.8 or later. Nothing else.

```
python verify.py --selftest
python verify.py --cell 116 40 15 tight
python verify.py data/raised-above-explicit-construction.csv --sample 20 --seed 1 --full
python verify.py data/published-bounds-table-does-not-show.csv --full
python verify.py --published-all data/all-cells-proven-d.csv
python programs/tests/test_published.py
python programs/all_cells.py ours-again.csv                 # about 5 minutes with 12 processes
python programs/add_published.py ours-again.csv all-again.csv
python programs/compare_table.py all-again.csv codetables-2026-11-04.csv data
```

`verify.py` uses no floating point in its decisions. `CONFIRMED` means one of two things:
- for our bounds, `U < 1` was computed exactly for the stated bound at the stated cell;
- for published bounds, its own evaluation of the published statements, carried, gives the stated value.

With `--full` it also confirms that each of our columns is the largest its bound gives at that `k`.

## Earlier and related work

- C. Yuan and R. Zhu, *arXiv:2611.16447* (12 November 2026): the argument used here. Their Lemma 2.6 restates Feng and
  Ma's bound.
- C. Yuan and R. Zhu, *Improvement of the Gilbert-Varshamov bound for linear codes and quantum codes*,
  [arXiv:2601.18590](https://arxiv.org/abs/2601.18590). It gives Theorem A.1, used above, and a restatement of
  Feng-Ma (Lemma 2.4).
- K. Feng and Z. Ma, *A finite Gilbert-Varshamov bound for pure stabilizer quantum codes*, IEEE Trans. Inf. Theory 50
  (2004), Theorem 1.4. It is a separate finite bound for pure codes, stronger than plain GV. **Not read (paywalled)**;
  used through the restatements named above.
- A. Ketkar, A. Klappenecker, S. Kumar and P. K. Sarvepalli, *Nonbinary stabilizer codes over finite fields*, IEEE
  Trans. Inf. Theory 52 (2006), [arXiv:quant-ph/0508070](https://arxiv.org/abs/quant-ph/0508070), Lemmas 30 and 31.
- C. Jin and C. Xing, *Quantum Gilbert-Varshamov bound through symplectic self-orthogonal codes*, ISIT 2011,
  [arXiv:1308.3578](https://arxiv.org/abs/1308.3578).
- C. Galindo and F. Hernando, [arXiv:1403.4060](https://arxiv.org/abs/1403.4060), and Aswanth and Kashyap,
  [arXiv:2610.14192](https://arxiv.org/abs/2610.14192): restatements of Feng-Ma.
- A. R. Calderbank, E. M. Rains, P. W. Shor and N. J. A. Sloane, *Quantum error correction via codes over GF(4)*, IEEE
  Trans. Inf. Theory 44 (1998), [arXiv:quant-ph/9608006](https://arxiv.org/abs/quant-ph/9608006), Theorem 6: the rules
  used to carry values between cells.
- M. Girard, *Random encoders and expurgation improve 1,873 entries of the Grassl qubit code tables*,
  [arXiv:2611.08744](https://arxiv.org/abs/2611.08744) (5 November 2026), with 192 explicit codes and a first-moment
  predictor (an estimate, not a proof). It notes that at large `n` the table often gives a lower bound without an
  explicit code. Its codes are among the map's public sources, and its repository holds the table snapshot used here.
- M. Grassl, the tables at [codetables.de](https://www.codetables.de/).
- Searches on 28 and 29 December 2026 (web search, arXiv listings, the works citing both Yuan-Zhu papers in OpenAlex,
  and an independent search for published finite bounds) found no published finite evaluation of the Yuan-Zhu bound of
  arXiv:2611.16447 for quantum codes.

## Credit

Steven Joseph Johnson publishes this work and directed it. The ideas, programs, computations and writing were done
almost entirely by AI systems:

- the underlying argument is by Chen Yuan and Ruiqi Zhu (above). The published bounds are by their authors, named
  above;
- an initial finite evaluation of nine cases in this project, with the paper's closed forms (mode A), and the
  additional character-sum count for the case `c != 0`, were made by **OpenAI's Codex**;
- the following were made by **Anthropic's Claude** (Opus 5.5): the independent exact program `yz_bound.py`, the
  step-by-step check of the argument and of the additional count, the tight version, `engine.py`, the whole-table
  run, the controls and the 25-page live check;
- the evaluation of the published bounds (`programs/published.py`) was made by two independent **Claude Opus 5.5**
  helpers, a reviewer and a literature search;
- this release, including its text and the merging of the published bounds, was assembled by **Claude Opus 5.5**;
- the independent check above (blind and matched stages) is by **Codex**;
- the comparison values are Markus Grassl's table at codetables.de, through Marin Girard's snapshot.

Google's Gemini did not take part in this repository. The record does not show who chose the per-cell presentation.

## Limits

- **Existence only.** No matrix for any listed cell is known to us from this work, and the bounds give none.
- **Pure codes.** Our argument proves pure codes. An impure code could be better; the bound says nothing about that.
- **Published bounds.** Only the finite bounds named above were evaluated. Feng and Ma's paper was not read; its
  statement, range and `n` odd, `k = 1` case are taken from restatements, and cells that depend on the range or on
  that case are flagged. A published finite bound we did not find could reach some listed cells.
- **Not best possible.** A listed value is what the bounds prove, not the true best distance. A fully exact count (not
  run on the whole table) could add a raise at up to 6,609 further cells; these are not claimed and not listed.
- **The table copy is from 4 November 2026.** Our earlier list of 16,359 cells with `k >= 1`, and the absence of other
  raises by our columns, were checked against the live whole table on 29 December 2026 (one request, Codex); 25 cell
  pages were opened one by one; the 140 `k = 0` cells were checked live at only 5 pages. Explicit codes published
  since 4 November appear only through the map's `best_known_d`, which can miss codes.
- **The map's best known value** comes from the project's map, edition 2 (28 December 2026). Its sources are cited in
  its own repository; it was not rechecked for this release.
- **Literature.** The searches were made with AI assistants and are not complete; only free sources were read. Google
  Scholar was not searched, and Semantic Scholar refused the request.
- **What was not re-proved:** the standard step from a symplectic self-orthogonal space to a stabilizer code, the
  published bounds themselves, and the quantum Singleton bound. The paper arXiv:2611.16447 was read in its HTML form
  (v1), not the PDF.

## Files

| File | What it is |
|---|---|
| `data/raised-above-explicit-construction.csv` | the 1,677 cells above an explicit construction and every published bound (main list) |
| `data/raised-above-gv-entry.csv` | the 11,173 cells above a "missing construction" (GV) entry and every published bound |
| `data/reached-by-published-bound.csv` | the 3,509 cells where Feng-Ma already gives our value (credited to it) |
| `data/published-bounds-table-does-not-show.csv` | the 227 other cells a published bound raises, among them all 140 with `k = 0` |
| `data/all-cells-proven-d.csv` | every value at every cell, no table values |
| `data/live-check-2026-12-29.csv` | the 25 live pages against the copy (bounds and dates only) |
| `PROOF-EXTRA-STEP.md` | the proof of the additional counting step |
| `verify.py` | exact recheck of listed claims |
| `programs/` | our bound, the engine, the published bounds, the whole-table run, the comparison, and tests |
| `independent-check/` | Codex's independent check of our columns (see its README) |
| `SHA256SUMS.txt` | SHA-256 of every file except itself |
| `CITATION.cff` | how to cite |

## Licence

The data files and this text: [CC BY 4.0](LICENSE-CC-BY-4.0.txt). The programs (`verify.py` and `programs/`):
[MIT](LICENSE-MIT.txt). The table values in the data files are Markus Grassl's, cited per cell; they are facts about his
table, not covered by our licence.

## How to cite

Steven Joseph Johnson, *Existence bounds above the qubit code table, n up to 256*, version 1.0.0, 29 December 2026.
https://github.com/stevej52/qubit-code-table-existence-bounds. Please also cite C. Yuan and R. Zhu, arXiv:2611.16447,
for the argument, and the authors of the published bounds for the cells credited to them.

## Versions

- **1.0.0** (29 December 2026): first release.
  - Release checks (laptop, 29 December 2026, under a 2,500 MB memory cap):
    - `verify.py --selftest` passed (11 known claims confirmed, 9 false claims refused);
    - `verify.py --published-all` recomputed every published column at all 33,152 cells: 0 mismatches;
    - `verify.py --full`: all 227 rows of `published-bounds-table-does-not-show.csv` and all 3,509 rows of
      `reached-by-published-bound.csv` CONFIRMED; random samples of 30 main-list cells and 20 GV-entry cells (seed 29)
      CONFIRMED, each with its published bound recomputed and below the listed `d`;
    - `compare_table.py` found all four lists identical to a recomputation from `data/all-cells-proven-d.csv` and the
      4 November snapshot (SHA-256 checked). No value is above an upper bound, and KKKS Lemma 30 equals the table's
      lower bound at all 15,011 "missing construction" cells;
    - the tests `test_published.py`, `test_small.py`, `test_engine.py` and `check_modeB.py` passed. `run_cases.py` was
      not rerun for this version (the Yuan-Zhu programs did not change since it last passed).
