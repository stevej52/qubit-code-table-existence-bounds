# Independent check (Codex, OpenAI, 29 December 2026)

These are Codex's own reports of its independent check of this repository's three columns `gv_d`, `yz_modeA_d` and
`yz_tight_d`, with private paths removed. **The check covered our own columns only.** It did not evaluate Feng-Ma 2004
or any other published bound; the published-bound columns (`kkks30_d`, `fm_d`, `fm_k1_d`, `jx_d`, `yz_a1_d`,
`best_published_d`) were added afterwards and are checked by `programs/tests/test_published.py` (two independent
Feng-Ma programs) and `verify.py --published-all` (a third, separately written evaluation of every published column).

| File | What it is |
|---|---|
| `RESULT.md` | Codex's summary: blind stage, matched stage, comparison with the live table |
| `PLAN.md`, `PROOF.md` | its plan and its proof of the blind finite evaluation |
| `MATCHED-PROOF.md` | its implementation of our additional counting step, written from our description |
| `REPLAY.md` | how its runs can be replayed |
| `TR-CODEX.csv` | for all 32,896 cells with `k >= 1`: `your_d` (Codex's tight value), `our_d` (ours; blank if not listed then) and `agree` |
| `BLIND-DIFF.csv` | the cells where its blind primary test differs from our listed value |

**Not included** (kept in the project record): the blind output files `BLIND.csv` and `TR-CODEX-BLIND.csv`, and
`DETAIL.csv`, `CHECK-SAMPLE.csv`, `DRAWS.csv`, `CERTIFICATES.csv` and `MARGIN.json`, to which `RESULT.md` links;
Codex's twelve programs and its own `SHA256SUMS.txt` (the manifest that `REPLAY.md` names, not the `SHA256SUMS.txt` of
this repository); and `live.html` and `live.json`, its capture of Markus Grassl's live table page, which is Grassl's
material. So `REPLAY.md` cannot be run from this repository alone.

`RESULT.md` and `MATCHED-PROOF.md` also name `TABLE-RAISE.md` and `GV-CHECK.md`. Those were internal drafts of this
release; their content is now in `../README.md` and `../PROOF-EXTRA-STEP.md`.

The lists in `TR-CODEX.csv` refer to an earlier draft of this release, when 16,359 cells with `k >= 1` were listed
against the table alone. This release lists only the cells above every published bound evaluated here, and moves the
others to `../data/reached-by-published-bound.csv`; the values of our three columns did not change.
