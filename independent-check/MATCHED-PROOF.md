# Verification of the additional finite counting step

This is the second stage, after the blind files had been saved. The requested list uses more than the argument in [Chen Yuan and Ruiqi Zhu, arXiv:2611.16447v1, §4](https://arxiv.org/html/2611.16447v1#S4), posted 12 November 2026 and read 29 December 2026. I used the descriptions in the list builders' TABLE-RAISE.md (sections “What the list is” and “How it was computed and checked”) and GV-CHECK.md (§§1–3 and the description of the tight version), both read 29 December. I wrote the following reconstruction without reading or running the list builders' source code. It takes no table or comparator distances as inputs.

Use the notation of PROOF.md, except that B is the ball including zero, V=M+1. Put F_j=λ_j+1, w_j=binom(n,j)3^j. Define

    Z_t = sum_j w_j F_j^t / N,      D_j = sum_i w_i |F_i|^j.

For fixed n,k,d use C of dimension m=n−k−1, A=2^m, N=4^n and h=k+1. Test each integer cutoff 2 ≤ L ≤ n. The union bound consists of a short-check term, a Markov term and a circuit sum over t from 3 to min(L,2h+1). When L exceeds the largest possible circuit size, the Markov charge is redundant but still safe. We retain it through L=n to check the specified numerical convention. Skipping intermediate L after all possible circuits have been summed is safe since the cost decreases with L. The sufficient condition is strictly less than one.

## Mode A

Use the paper's looser final forms for the two subspace probabilities. The first cost is (V−1)A/N and the second is V/[A(L+1)]. At each t the charge is

    [ Z_t/A^(t−1) + V^t 2^t/(A^t 4^h) ] / t!.

Using the full ball overcounts witnesses. The paper's asymptotic estimate for Z_t has been replaced by a finite integer identity.

## Tight version

Use (V−1)(A−1)/(N−1) and (V−1)(N/A−1)/[(N−1)(L+1)] for the first two costs. Define

    R(b,h,r) = product for u=h+1..b of (4^u−2^r)/(4^u−1).

This is the correction factor relative to 2^(−mr) when keeping the successive probability upper bounds in Lemma 4.7, with b=n. In the quotient used in Lemma 4.8 take b=n−1. These are exact products of upper bounds, not exact event probabilities.

When the tuple sum c is nonzero, the tuple can be a witness only if each representative pairs to zero with c. The need for these pairings appears at the start of the proof of Lemma 4.8. The finite counting inequality below is an additional step credited to the code factory's prior Codex work in GV-CHECK.md. It is absent from the arXiv theorem.

Let G_t count all ordered tuples in B^t satisfying the pairing condition, including any zero sums. For x₁,...,x_t in B put c equal to their sum. Expand the indicator of these t binary equations as

    2^(−t) product_i (1 + (−1)^[x_i,c]),

where [ , ] denotes symplectic pairing. A subset I in the expansion contributes the character pairing the sum in I with the sum in its complement, since a vector pairs to zero with itself. Empty and full subsets contribute V^t each after summing over tuples. For any other subset let a ≤ b be the two part sizes. For each fixed sum y of the smaller part there are at most V^(a−1) choices. Summing over the other part gives F_wt(y)^b. With j=ceil(t/2) ≤ b and |F| ≤ V, the absolute contribution is at most

    V^(a−1) V^(b−j) D_j = V^(t−1−j) D_j.

The total count is also at most V^t. Combining gives

    G_t ≤ V^t H_t / 2^(t−1),
    H_t = 1 + (2^(t−1)−1) min(1,D_j/V^(j+1)).

Thus, with r=t−1 and p=(A−1)/(N−1), the tight charge per t is

    [ Z_t R(n,h,r) + p V^t H_t R(n−1,h,r) ] / [t! A^r].

Here the factor 2^r from the conditional probability cancels the denominator 2^r of the count. When m=0 the nonzero-sum contribution is zero. The zero-sum term remains separate, and including zero sums in the upper bound on nonzero sums does no harm. Tuples involving the zero vector need never be actual witnesses.

## Decisions and reproducibility

matched.py evaluates the expressions using intervals with integer endpoints in units of 2^(−800). Starting with the multiplicity times this scale, repeated downward multiplication by |F|/V loses less than one unit per step because the multiplier is at most one. After t steps the aggregate error is at most t times the number of terms. Apply this both ways to signed sums. The products R similarly lose at most one unit per factor. Round rational lower endpoints down and upper endpoints up, including the Markov term. Accept only when the upper endpoint is strictly below one. Reject a cutoff only when its lower endpoint reaches one. A still-ambiguous decision would abort the run. No floating-point arithmetic selects a distance.

For fixed n,d search k in descending order. If the exact Markov term at L=n alone reaches one, this k is impossible for either test, and increasing k cannot help this necessary test. The first success gives the largest k with such a certificate. Every smaller k follows by increasing the isotropic space one dimension at a time, shrinking its dual and preserving the pure distance guarantee. For fixed n,k any larger radius can only increase the true tuple counts. The explicit D_j upper estimate need not itself be monotone in the radius. The stopping rule after a failed distance is therefore checked separately below.

### Completeness check

For clarity about increasing radii, the quantity V^t H_t is a sum of V^t and a positive multiple of min(V^t, V^(t−1−j) D_j). The absolute moments of odd order need not be presumed monotone. The separate check in complete.py covers all larger radii omitted at a length, using the exact mean alone when possible and explicitly evaluating any remaining radii. Of 32,895 pairs of length and radius at n=2..256, 6,275 have witnesses. The mean alone rules out 26,235 pairs for this cutoff test. The other 385 pairs took 1,251 individual unsuccessful tests after screening by the mean. These failures place no upper bound on actual codes. The cutoff search itself relies only on nonnegative costs and on the decrease of the Markov cost in L.

witness.py checks each positive tight frontier by a separate upper bound. It gets its polynomials from the derivative recurrence in audit.py instead of the binomial expansion in matched.py. It rounds unweighted powers on a finer grid before summing multiplicities and uses at most the first six factors of R. Omitting factors in (0,1] can only increase the bound. Its denominators are 2^768 for the final certificate. The full positive frontiers and the witness cutoffs are in CERTIFICATES.csv. The direct tests enumerate tuples at small n, including the zero vector, and verify both the commuting inequality and the zero-sum identity.

Plain GV is also checked. For a uniformly random final isotropic space of dimension n−k, the expected number of nonzero short words in its dual is (V−1)(2^(n+k)−1)/(N−1). Require this to be strictly less than one.
