# Blind evaluation plan

29 December 2026, the desktop. Only the instructions, public paper, public table and project context have been used. No comparison file or list builders implementation has been opened.

Use Chen Yuan and Ruiqi Zhu, [arXiv 2611.16447v1](https://arxiv.org/html/2611.16447v1#S4), section 4. Their theorem is asymptotic, so there is no unique numerical finite test. Evaluate finite, sufficient inequalities from the proof separately. No fitted constant or entropy approximation.

* Primary independent calculation (all). Apply Lemma 4.6 by excluding every minimal circuit. Count zero sums in the nonzero short ball exactly, keep the conditional factor in the proof of Lemma 4.8 and discard zero sums from the nonzero-sum count.
* Binary check (odd). To pair to 1 with every class it suffices to exclude odd circuits. Keep the same counts and conditional factor. Report its own maximum, even if it differs.
* Sensitivity checks. Repeat the two tests with the looser last bound (6) and all short tuples in its numerator. Also calculate the full-ball all-circuits version of (9) by using exact zero-sum counts in the ball including 0. Separately test the optional Markov cutoff from the proof with the exact mean and an integer threshold, allowing all possible cutoffs in the primary and binary tests.
* For each variant compute its own largest certified distance at every 1 <= k <= n <= 256 without table bounds in the decision. No propagation or external results. Do not treat failure as nonexistence.
* Use lexicographic (n,k) order and Python Random(20261229).sample without replacement for 200 entries at n >= 79 outside the primary +2 or larger set, then 50 disjoint equal-bound controls. Also provide the corresponding stratification for the binary variant. Check every equal-bound control and every upper bound regardless of sampling.
* Freeze the whole blind output and sample membership with SHA-256 before reading the list. Compare raw primary results, any departures and any like-for-like variant. Never impute an exact value for an unlisted place.

Source table requested once on the desktop at the URL specified in the order. The unmodified response and metadata are live.html and live.json. Keep these files local.
