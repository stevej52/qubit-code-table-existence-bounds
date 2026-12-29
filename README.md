# Existence bounds above the qubit code table, n up to 256

**Publisher:** Steven Joseph Johnson  
**Version:** 1.0.0, 29 December 2026

## What this is

For every cell `(n, k)` of the table of best-known qubit stabilizer codes at
[codetables.de](https://www.codetables.de/) (Markus Grassl), with `n` from 1 to 256, this repository gives the largest
`d` for which a counting argument **proves that a pure qubit stabilizer code `[[n,k,>=d]]` exists**, and it lists the
cells where that `d` is above the table's lower bound.

**These are existence statements only. No check matrix is given, and none follows from the argument.** The proof is a
probability bound below 1, computed exactly; nothing is sampled. Each statement is about pure codes, with distance at
least the value given.

The underlying argument is that of **Chen Yuan and Ruiqi Zhu**, *arXiv:2611.16447* (v1, 12 November 2026), Section 4
(Lemmas 4.6 to 4.8, and the proofs of Lemma 4.11 and Theorem 4.1). Yuan and Zhu state their result only for large
enough `n`, with unspecified constants, and give no finite sizes. The finite evaluation, cell by cell, is this
project's work (see [Credit](#credit)). No claim of priority is made for the argument. **The results come in two tiers,
and only the first rests on the paper alone:**

1. **The paper's own finite lemmas** (column `yz_modeA_d`, "mode A"). Evaluated by two independent programs with
   slightly different conventions: ours raises **15,243** cells with `k >= 1` (14,746 by 1, 497 by 2); Codex's
   blind evaluation, written from the paper before it saw our list, raises **14,830** (198 by 2). Of the 2,091 cells of
   the main list, mode A raises 1,829 and Codex's blind evaluation 1,737. The conventions differ in the Markov cutoff
   (ours: best cutoff `L` with the expected number of short words; Codex's primary test: all circuit sizes up to
   `2(k+1)+1`, no cutoff) and in the closed forms kept; see [Independent check](#independent-check).
2. **With an additional counting step that is not in the paper** (column `yz_tight_d`, "tight"; it gives every raise
   listed here). In the case where a dependent set of short words adds up to a nonzero word `c`, only tuples whose sum
   commutes with every member can occur (the paper notes this at the start of the proof of Lemma 4.8), and this
   project bounds their number by a character sum. The full proof of that step is in
   [`PROOF-EXTRA-STEP.md`](PROOF-EXTRA-STEP.md). **The tight column must not be attributed to Yuan and Zhu alone.** It
   was checked by two separately written implementations, which agree at all 16,359 listed cells.

Table values are cited per cell as facts: "as listed at codetables.de on 4 November 2026", read from the copy described
under [The table copy](#the-table-copy-and-the-live-check). The table's constructions and matrices are not copied.

## The main list: 2,091 cells above an explicit construction

[`data/raised-above-explicit-construction.csv`](data/raised-above-explicit-construction.csv) holds the **2,091 cells
with `k >= 1` where the table, as listed on 4 November 2026, gives an explicit construction for its lower bound, and the
finite bound proves that a pure code with a larger distance exists.**

- The proven `d` is 1 above the table's lower bound at 1,970 cells and **2 above at 121 cells**; never more.
- `n` runs from 79 to 256, and the proven `d` from 5 to 37.
- At 1,958 of the 2,091 cells the table's lower bound equals the plain Gilbert-Varshamov value; at the other 133 it is
  above it.
- **Other explicit codes.** The table copy is from 4 November 2026, and explicit codes have been published since. The
  column `best_known_d` gives the best distance known to this project's map (edition 2) at the cell: the table, other
  public sources, codes that follow from those by the standard rules, and our own codes. Against that:
  - at **1,043** of the 2,091 cells the proven `d` is also above every explicit code the map knows (by 1 at 963 cells,
    by 2 at 80);
  - at 840 cells a known explicit code already has the proven `d`;
  - at 208 cells a known explicit code is better than the proven `d` (by 1); there this list adds nothing.
  
  The map's sources are listed in its own repository,
  [stevej52/qubit-stabilizer-code-map](https://github.com/stevej52/qubit-stabilizer-code-map). The map can miss codes,
  so a positive `raise_over_best_known` is "above every code we know of", not "above every code".
- The smallest cells with a raise of 2:

  | Cell | Table lower bound (4 Nov 2026) | Best known to the map | Proven to exist |
  |---|---:|---:|---:|
  | `[[104,39]]` | 11 | 12 | 13 |
  | `[[112,41]]` | 12 | 13 | 14 |
  | `[[113,42]]` | 12 | 13 | 14 |
  | `[[116,40]]` | 13 | 13 | 15 |
  | `[[124,42]]` | 14 | 14 | 16 |

  On the live pages (29 December 2026) these five lower bounds come from cyclic, BCH or stored-matrix constructions,
  with pages dated 2006-04-03.

## The other lists

- [`data/raised-above-gv-entry.csv`](data/raised-above-gv-entry.csv): **14,268 cells with `k >= 1`** where the table
  copy has no construction ("missing construction"). At every one of them the table's lower bound equals the plain
  Gilbert-Varshamov value. There a stronger existence bound replaces a weaker existence bound; nothing explicit is
  beaten. Together with the main list these are **16,359 cells with `k >= 1`** (raised by 1 at 14,217 and by 2 at
  2,142). Plain GV alone raises none of them: the table copy meets plain GV at every cell with `k >= 1`.
- [`data/k0-states-plain-gv.csv`](data/k0-states-plain-gv.csv): **140 cells with `k = 0`** (stabilizer states), kept
  apart. See the caution below.
- [`data/all-cells-proven-d.csv`](data/all-cells-proven-d.csv): our three values at all 33,152 cells, with no table
  values, for anyone who wants to compare with another copy of the table.
- [`data/live-check-2026-12-29.csv`](data/live-check-2026-12-29.csv): the 25 cells opened live (below).

**Caution about `k = 0`.** The 140 cells run from `n = 117` to 256, with raises of 2 to 29; for example `[[250,0]]`
has table lower bound 20, best known 24 and plain GV 49. All 140 come from the **plain** Gilbert-Varshamov bound of the
1990s, not from Yuan and Zhu: a random self-dual (Lagrangian) space has no nonidentity element of weight below `d`
with positive probability, which is the `k = 0` convention of the table (`d` is the least weight of a nonidentity
stabilizer element). The table copy's `k = 0` column lies far below its `k = 1` column at large `n` (at `n = 256`:
22 against 50), and on the five `k = 0` pages opened live the lower bounds come from explicit self-dual or cyclic
constructions (dated 2019 to 2022), none from GV. So these cells say only that **the table's `k = 0` column lies below
plain GV**. We did not check which paper first states the `k = 0` case of the bound. Do not mix these cells with the
`k >= 1` lists.

## Independent check

Independent check (Codex, OpenAI, 29 December 2026; files in [`independent-check/`](independent-check)):

- **Blind stage.** Codex read Yuan and Zhu itself, wrote its own exact finite evaluation of Lemmas 4.6 to 4.8 and 4.11
  (integers and fractions, no floating point in any decision; plan and proof in `PLAN.md` and `PROOF.md`), and sealed
  its results by SHA-256 at 00:38:48 Pacific **before** it opened our list (first read 00:39:23). Comparison values came
  from Markus Grassl's live whole table, fetched once at 00:28:11 (33,152 entries). Its primary test matched 12,886 of
  our listed distances and was one lower at the other 3,473 (`BLIND-DIFF.csv`); its best blind variant (odd circuits
  and an optimized Markov cutoff) matched 13,826. No blind variant raised an unlisted cell or exceeded an upper bound.
- **Matched stage.** Codex then implemented our additional counting step from our written description, without reading
  or running our programs (`MATCHED-PROOF.md`), and **confirmed all 16,359 listed cells with `k >= 1`**: the tight
  column gives +1 at 14,217 and +2 at 2,142, never more; mode A alone gives 15,243 (14,746 and 497); plain GV raises
  none. It also reproduced our `gv_d` and `yz_modeA_d` at every listed cell, and found **no omitted raise among the
  16,537 unlisted cells**. A second checker of its own confirmed every one of 6,275 positive certificates with
  different arithmetic.
- **The table.** All 16,359 listed cells match the live table (29 December 2026) at both bounds. No proven value
  exceeds a live upper bound. Of 3,668 cells with equal bounds, the tight test reaches the table value at 1,254 and is
  weaker at 2,414 (Codex's count over `k >= 1`; our own control above counts cells with a proven `d >= 2`).
- **Scope.** The 140 `k = 0` cells were outside this check. It audits the numerical list only, not priority, not the
  map's best-known labels, and not the optimistic column (which is not published here).
- The published `TR-CODEX.csv` keeps Codex's columns `your_d` (its tight value), `our_d` (ours; blank if unlisted) and
  `agree` for all 32,896 cells with `k >= 1`; the table's bounds were removed from it (they are cited per listed cell
  in `data/`). Codex's other files (the blind output, draws, certificates, the captured table page and its programs)
  are kept in the project record and are not included.

## Columns

| Column | Meaning |
|---|---|
| `n`, `k` | the cell |
| `table_lower`, `table_upper` | the table's bounds as listed at codetables.de on 4 November 2026 (cited, see below) |
| `table_lists_construction` | `yes` if the table copy gives a construction for the lower bound; `no (missing construction)` otherwise |
| `proven_d` | the largest `d` proved, the largest of the next three columns |
| `proven_by` | which bound gives `proven_d`: `plain GV`, `paper lemmas (mode A)` or `with extra count (tight)` |
| `raise_paper_lemmas_only` | the raise over `table_lower` from the paper's lemmas alone (plain GV or mode A); 0 where only the tight column raises |
| `gv_d` | plain quantum Gilbert-Varshamov bound (random isotropic space, union bound) |
| `yz_modeA_d` | finite Yuan-Zhu, with the paper's closed forms for Lemmas 4.7 and 4.8 (the conservative column) |
| `yz_tight_d` | finite Yuan-Zhu, tight version (the main column; see below) |
| `raise_over_table` | `proven_d - table_lower` |
| `best_known_d`, `best_known_kind` | the best distance known to the project's map at the cell, and its kind: `table`, `public`, `derived` (follows from public codes by standard rules) or `ours` |
| `raise_over_best_known` | `proven_d - best_known_d` (negative: a known code is better) |

## The argument, in short

Let `m = n - k - 1`. Choose a random isotropic `m`-dimensional subspace `C` of the symplectic space `F_2^{2n}`, and let
`B` be the set of Pauli strings of weight below `d`. The construction fails only if (i) `C` meets `B` outside 0,
(ii) the number `Z` of short words in the commutant of `C` is larger than a chosen `L` (Markov's inequality), or
(iii) the short classes are linearly dependent modulo `C` in a minimal set of size `t >= 3`. If none of these happens,
one further check that anticommutes with every short class (Lemma 4.6) gives an `(n-k)`-dimensional isotropic space
whose commutant has no nonzero word of weight below `d`: a pure `[[n,k,>=d]]` code. The bound `U` adds the
probabilities of (i) to (iii); `U < 1` proves existence.

- **Mode A** follows the paper step for step. It replaces the paper's asymptotic estimate (Lemma 4.9) by the exact
  count `N_t` of `t`-tuples in `B` that add up to zero, which is the quantity that estimate bounds, and keeps the
  paper's closed forms `2^{-m r}` (Lemma 4.7) and `2^{-m t - 2(n-m) + t}` (Lemma 4.8).
- **Tight** keeps the exact products from the proofs of Lemmas 4.7 and 4.8 and the exact expected value of `Z`. In the
  case where the dependent set adds up to a nonzero word `c`, it counts only tuples whose sum commutes with every member
  (the other tuples have probability zero, as the proof of Lemma 4.8 notes), bounded by a character sum. **That count
  is not in the paper**; it was added in this project and checked (see below).
- From `[[n,k,>=d]]` one gets `[[n,k-1,>=d]]` by fixing a logical qubit; a cell's value is the largest `d` whose largest
  `k` reaches the cell.

## How it was computed and checked

- Programs (in [`programs/`](programs)): `yz_bound.py` (the bound in exact integers and fractions), `engine.py` (for each
  `n` and `d`, the largest `k` each bound reaches; decisions from a floating-point evaluation in base 2 only when
  `U < 0.999` or `U > 1.001`, otherwise exact fractions), `all_cells.py` (the whole table) and `compare_table.py` (the
  lists). The whole-table run took 289 s with 12 processes on a laptop, at a peak of 212 MB.
- **No proven value exceeds an upper bound.** At none of the 33,152 cells does any of the three values exceed the
  table's upper bound, or the map's upper bound where that is lower.
- **Controls.** 2,070 cells have an exact table value (lower bound = upper bound) and a proven `d` of at least 2. The
  bound reaches the exact value at 617 and stays below it at the rest; it never goes above. An earlier control covered
  5,004 claims at `n = 4` to 36 and `n = 44, 52, 64`: none above the upper bound.
- **Exact spot checks.** Seven raised cells were recomputed fully in fractions: at each the listed `d` is reached
  (`U` = 0.15 to 0.54) and `d + 1` is not (`U` >= 35): `[[79,13,14]]`, `[[80,32,10]]`, `[[104,39,13]]`,
  `[[112,41,14]]`, `[[113,42,14]]`, `[[200,43,30]]`, `[[200,47,29]]`. The floating-point values agree with exact
  arithmetic to 7e-15 relative.
- **Small sizes.** `programs/tests/test_small.py` checks the counts against direct enumeration at 2 to 4 qubits, and
  the probabilities of Lemmas 4.7 and 4.8 against an enumeration of all isotropic subspaces at 3 qubits.
  `check_modeB.py` checks the character-sum count against the exact count. `run_cases.py` reproduces nine finite cases
  first evaluated by Codex, with a separately written program.
- For this release, after the files were written: `verify.py --selftest` passed (7 known cells confirmed, 5 false
  claims refused); `compare_table.py` recomputed all three lists from `data/all-cells-proven-d.csv` and the 4 November
  copy and found them identical; and random samples were rechecked in exact arithmetic with `verify.py` (results in
  [Versions](#versions)).

## The table copy and the live check

- **The copy.** Table values are those of Markus Grassl's tables at codetables.de as read on 4 November 2026, taken
  from the file `comparison/codetables-2026-11-04.csv` in Marin Girard's repository
  [MarinAndreGirard/qubit-stabilizer-codes-2026](https://github.com/MarinAndreGirard/qubit-stabilizer-codes-2026)
  (which accompanies [arXiv:2611.08744](https://arxiv.org/abs/2611.08744)). That file is a snapshot of Grassl's
  published bounds and carries no licence, so it is **not included here**; `compare_table.py` reads it from a local copy.
  The table lists the flag "missing construction" at 15,011 cells (`n = 100` to 256); at 14,995 of them its lower bound
  equals our plain GV value and at 16 it is one more.
- **The live check (29 December 2026).** 25 cell pages were opened one at a time, 4 seconds apart: the five cells with a
  raise of 2 above, ten cells with a raise of 1 (`n` = 99 to 222), five `k = 0` cells and five "missing construction"
  cells. **All 25 agree with the 4 November copy in both bounds.** One "missing construction" page, `[[127,10,23]]`,
  says "Construction type: GV". Cells changed on the live site since 4 November elsewhere in the table would not show
  in these lists.

## How to check it yourself

You need Python 3.8 or later. Nothing else.

```
python verify.py --selftest
python verify.py --cell 116 40 15 tight
python verify.py data/raised-above-explicit-construction.csv --sample 20 --seed 1 --full
python programs/all_cells.py all-cells-again.csv            # about 5 minutes with 12 processes
python programs/compare_table.py data/all-cells-proven-d.csv codetables-2026-11-04.csv data
```

`verify.py` uses no floating point in its decisions. `CONFIRMED` means `U < 1` was computed exactly for the stated
bound at the stated cell; with `--full` it also confirms that each column's value is the largest its bound gives.

## Earlier and related work

- C. Yuan and R. Zhu, *arXiv:2611.16447* (12 November 2026): the argument used here. Their earlier paper
  *Improvement of the Gilbert-Varshamov bound for linear codes and quantum codes*,
  [arXiv:2601.18590](https://arxiv.org/abs/2601.18590), gives a weaker factor and no finite sizes either.
- K. Feng and Z. Ma, *A finite Gilbert-Varshamov bound for pure stabilizer quantum codes*, IEEE Trans. Inf. Theory 50
  (2004): the plain finite GV bound for pure stabilizer codes (our `gv_d`).
- M. Girard, *Random encoders and expurgation improve 1,873 entries of the Grassl qubit code tables*,
  [arXiv:2611.08744](https://arxiv.org/abs/2611.08744) (5 November 2026), with 192 explicit codes and a first-moment
  predictor (an estimate, not a proof). It notes that at large `n` the table often gives a lower bound without an
  explicit code. Its codes are among the map's public sources.
- M. Grassl, the tables at [codetables.de](https://www.codetables.de/).
- A search on 28 December 2026 (web search, arXiv listings, and the works citing both Yuan-Zhu papers in OpenAlex)
  found no published finite evaluation of the Yuan-Zhu bound for quantum codes.

## Credit

Steven Joseph Johnson publishes this work and directed it. The ideas, programs, computations and writing were done
almost entirely by AI systems:

- the underlying argument is by Chen Yuan and Ruiqi Zhu (above);
- the first finite evaluation of nine cases, with the paper's closed forms (mode A), and the additional character-sum
  count for the case `c != 0` were made by **OpenAI's Codex** in this project;
- the independent exact program `yz_bound.py`, the step-by-step check of the argument and of the additional count, the
  tight version, `engine.py`, the whole-table run, the controls, the live check and this release were made by
  **Anthropic's Claude** (Opus 5.5);
- the independent check above (blind and matched stages) is by **Codex**;
- the comparison values are Markus Grassl's table at codetables.de.

Google's Gemini did not take part in this repository. The record does not show who chose the per-cell presentation.

## Limits

- **Existence only.** No matrix for any listed cell is known to us from this work, and the bound gives none.
- **Pure codes.** The argument proves pure codes. An impure code could be better; the bound says nothing about that.
- **Not best possible.** A listed value is what the bound proves, not the true best distance. A fully exact count (not
  run on the whole table) could add a raise at up to 6,609 further cells; these are not claimed and not listed.
- **The table copy is from 4 November 2026.** Only 25 cells were rechecked live. Explicit codes published since then
  appear only through the map's `best_known_d`, which can miss codes.
- **The map's best known value** comes from the project's map, edition 2 (28 December 2026). Its sources are cited in
  its own repository; it was not rechecked for this release.
- **Literature.** The search for earlier finite uses of the bound was made with AI assistants and is not complete; only
  free sources were read. Google Scholar was not searched, and Semantic Scholar refused the request.
- **What was not re-proved:** the standard step from a symplectic self-orthogonal space to a stabilizer code, and the
  quantum Singleton bound. The paper was read in its HTML form (v1), not the PDF.
- The `k = 0` cells rest on a different, older bound; see the caution above.

## Files

| File | What it is |
|---|---|
| `data/raised-above-explicit-construction.csv` | the 2,091 cells above an explicit construction (main list) |
| `data/raised-above-gv-entry.csv` | the 14,268 cells above a "missing construction" (GV) entry |
| `data/k0-states-plain-gv.csv` | the 140 cells with `k = 0` |
| `data/all-cells-proven-d.csv` | our three values at every cell, no table values |
| `data/live-check-2026-12-29.csv` | the 25 live pages against the copy (bounds and dates only) |
| `verify.py` | exact recheck of listed claims |
| `programs/` | the bound, the engine, the whole-table run, the comparison, and tests |
| `SHA256SUMS.txt` | SHA-256 of every file except itself |
| `CITATION.cff` | how to cite |

## Licence

The data files and this text: [CC BY 4.0](LICENSE-CC-BY-4.0.txt). The programs (`verify.py` and `programs/`):
[MIT](LICENSE-MIT.txt). The table values in the data files are Markus Grassl's, cited per cell; they are facts about his
table, not covered by our licence.

## How to cite

Steven Joseph Johnson, *Existence bounds above the qubit code table, n up to 256*, version 1.0.0, 29 December 2026.
https://github.com/stevej52/qubit-code-table-existence-bounds. Please also cite C. Yuan and R. Zhu, arXiv:2611.16447,
for the argument.

## Versions

- **1.0.0** (29 December 2026): first release.
  - Release checks (laptop, 29 December 2026, under a 2,500 MB memory cap): `verify.py --selftest` passed; `compare_table.py` found all three lists identical to a recomputation (0 differences); exact rechecks with `verify.py`: 30 random cells of the main list with `--full` (seed 20261229; 191 s) and 20 of the GV-entry list (72 s), all CONFIRMED; the tests `test_small.py`, `test_engine.py`, `check_modeB.py` and `run_cases.py` passed.
