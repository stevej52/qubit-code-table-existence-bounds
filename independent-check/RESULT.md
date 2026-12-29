# TR-CODEX — independent check of the qubit existence list

**0 upper-bound violations. 0 unresolved disagreements. 3,473 differences in the blind first comparison, all one distance lower.** [Every initial difference](BLIND-DIFF.csv) is retained. After reading the description of the extra counting step and independently implementing it, I verified all 16,359 listed improvements at k ≥ 1. The initial numerical differences therefore require no correction to the list.

**Credit matters.** The paper supplies the underlying existence argument. The finite calculation and the extra count for tuples whose sum commutes with every member are additional work. The strongest column should not be attributed to Yuan and Zhu alone. This check proves existence at the stated distance or higher. It supplies no matrices, optimality result or novelty finding.

## What passed

* All 32,896 places with 1 ≤ k ≤ n ≤ 256 were evaluated. Every one of the 16,359 listed places matches the live table at both endpoints. I reproduced all three reported numerical columns at each of those places, including ordinary GV and mode A.
* The tight bound increases the table lower bound by one at 14,217 places and by two at 2,142. No larger increase occurs. All 16,537 places missing from the list were checked for omitted raises. None qualifies under the same test.
* Mode A alone raises 15,243 places, with 14,746 gains of one and 497 of two. The tight calculation gives a larger distance than mode A at 2,761 listed places. Plain GV raises none in scope.
* All 3,668 equal-bound cells passed. The tight test reaches the table value at 1,254 and is weaker at 2,414. No result exceeds the live table upper bound. No listed distance exceeds the extra upper limit recorded in upper_used.
* The 140 listed k=0 stabilizer states lie outside this assignment. They are excluded from every comparison count and have no verdict here.

## Independence and the first comparison

On 29 December 2026 Pacific time, I read [Chen Yuan and Ruiqi Zhu, arXiv:2611.16447v1](https://arxiv.org/abs/2611.16447v1), posted 12 November 2026, especially [§4](https://arxiv.org/html/2611.16447v1#S4), and fetched [Markus Grassl's whole qubit table](http://www.codetables.de/QECC/Tables_color.php?q=4&n0=1&n1=256&k0=0&k1=256) once. The response at 00:28:11 contained 33,152 linked entries. I checked each title against its link and separately read the grid by position. The publication list and its method notes were kept closed until the computations and sample files were recorded.

Theorem 4.1 and Corollary 4.13 are asymptotic. The first evaluation therefore used the finite counting steps of Lemmas 4.6–4.8 and 4.11, with no fitted constants. I predeclared a primary all-circuit test and six variants in [PLAN.md](PLAN.md). All seven are in [BLIND.csv](BLIND.csv). The primary variant matched 12,886 listed distances and was lower by one at 3,473. It raised 14,830 live cells, including 198 by two. Even the most successful blind variant here, using odd circuits and an optimized Markov cutoff, only matched 13,826 listed distances. None of the blind variants raised an unlisted cell or exceeded an upper bound.

* 00:38:48 — BLIND.csv recorded. SHA-256 fa93707997ff18a6c3194ea965be5417a0e1991964763b77ee5561686cedfb67
* 00:38:51 — primary and binary samples sealed. At 00:39:14 the seven separate draws were recorded in DRAWS.csv.
* 00:39:23 — first read of the requested TABLE-RAISE.csv. SHA-256 33eb52784720ea81bb57b878a7608284879b0c54af71ab0c6a495db263e65013
* Table SHA-256 26245491ba119789eb338424ade4e6b5a74dd46e12df7cec47dd79845de4b0b6. URL, response size and time are in live.json.

## What resolved the differences

The list builders' TABLE-RAISE.md and GV-CHECK.md describe extra conditions and a different cutoff convention. In particular the sum of any witness tuple in the nonzero-sum case must commute with every member. The start of Lemma 4.8 requires this. Counting the surviving tuples by a character sum is a further step. I derived that count from the description and wrote my own implementation. I did not use the list builders' programs. The matched calculation is an independent implementation **after comparison**, separate from the blind result.

The nine finite examples of GV-CHECK.md §3 reproduced to all nine printed decimal places. The secondary checker enumerated 21 small tuple cases and then confirmed every one of 6,275 positive length-distance certificates using different arithmetic and a more conservative product. Of those, 3,822 distinct certificates cover the listed claims. No threshold remained undecided. Larger omitted radii were checked separately without relying on monotonicity of the extra character estimate. Decisions use integers and fractions throughout.

The closest selected secondary certificate used [[250,208,≥7]]. With the first passing cutoff L=107, the exact union bound lies between 0.999999860422559 and 0.999999860422560. Checking all cutoffs by exact fractions gives L=250 and a bound below 0.437208043967277. The distance claim is secure under either cutoff. See MARGIN.json.

## Reading the files

* [TR-CODEX.csv](TR-CODEX.csv) is the final seven-column comparison for all 32,896 places. your_d is my recomputed tight bound and our_d is the list builders' yz_tight_d. A blank our_d means the place was unlisted. In that case yes confirms absence of a raise, and makes no claim about an unpublished numerical value.
* [TR-CODEX-BLIND.csv](TR-CODEX-BLIND.csv) has the same columns using the frozen primary calculation, with initial disagreements first. [DETAIL.csv](DETAIL.csv) gives both stages side by side. [BLIND-DIFF.csv](BLIND-DIFF.csv) lists all 3,473 differences and the resolution for each.
* [CHECK-SAMPLE.csv](CHECK-SAMPLE.csv) selects all 2,142 tight gains of two, 200 other places at n=79..256 and 50 disjoint equal-bound controls. Among the random 200, 115 were listed and 85 were unlisted. This grouping uses the tight results after comparison. The pre-comparison groups are in [DRAWS.csv](DRAWS.csv). Every cell in either selection had a distance saved before the list was opened. Each draw uses Python Random(20261229), sorted (n,k) pairs and sampling without replacement, drawing the 50 from the remainder.
* [Blind proof](PROOF.md), [additional counting proof](MATCHED-PROOF.md), [certificates](CERTIFICATES.csv) and [replay instructions](REPLAY.md) document the checks.

## Attribution and scope

Credit Chen Yuan and Ruiqi Zhu for the underlying argument. The list builders' notes credit the finite evaluation to Codex and Claude under Steven Joseph Johnson's direction, and specifically credit the additional commuting-tuple bound to earlier Codex work. Credit Markus Grassl for the live comparison table. This is an audit of the numerical existence list. It does not audit priority, the map's best-known-source labels or the separate optimistic column.

Desktop CPU, BelowNormal, 29 December 2026, approximately 25 minutes including verification. Highest measured individual Python working set was 169,242,624 bytes (161.4 MiB) during the join. No database, sign-in, upload, submission or publication. All output stayed in the new TR-CODEX folder.
