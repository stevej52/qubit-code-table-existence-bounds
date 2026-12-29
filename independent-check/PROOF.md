# What the finite test proves

## Source and scope

Chen Yuan and Ruiqi Zhu, [A Θ(n)-Multiplicative Improvement of the Gilbert–Varshamov Bound for Linear and Quantum Codes](https://arxiv.org/abs/2611.16447v1), arXiv:2611.16447v1, 12 November 2026, consulted 29 December 2026. See [§2.2](https://arxiv.org/html/2611.16447v1#S2.SS2) for Definition 2.2 and Lemma 2.3 and [§4](https://arxiv.org/html/2611.16447v1#S4) for Lemmas 4.6–4.8, the two cases of Lemma 4.11 and the counting argument in the proof of Theorem 4.1. Theorem 4.1 and Corollary 4.13 themselves require sufficiently large n and leave a constant unspecified. There is no unique finite numerical threshold in their statement. Below is a finite evaluation of their proof for qubits. The character count, finite limits, optional binary simplification and precise slack tests are spelled out so that every number has a checkable meaning.

A pass proves the existence of a pure binary stabilizer with parameters [[n,k,≥d]]. It supplies neither a matrix nor an upper bound on what any code can attain. A failure means only that this sufficient inequality did not certify that distance. The test uses no table values, entropic cutoff, fitted parameter or numerical approximation to an exponential.

## Random checks

Here k means encoded qubits. The paper's k in §4 is n−k in this notation. For 1 ≤ k < n put

    m = n−k−1,  A = 2^m,  h = n−m = k+1,  N = 4^n,  T = 2h+1.
    W = {x in F₂^(2n) with 1 ≤ symplectic weight(x) ≤ d−1}.
    M = |W| = sum_{i=1}^{d−1} binom(n,i) 3^i,  p = (A−1)/(N−1).

Draw a uniform isotropic m-space C in the binary symplectic space. Every fixed nonzero vector belongs to C with probability p by transitivity, so the probability of any short check in C is at most Mp. Work next in the nondegenerate quotient C^perp/C of dimension 2h. Take the distinct nonzero cosets of the short errors in C^perp. A minimal dependent set of them has size 3 through T since deleting one member leaves independent cosets. It suffices to count sets up to T, even when T is larger than n. No large-n estimate is used.

If there are no short checks and the cosets are independent, choose a vector in the quotient pairing to 1 with each coset by nondegeneracy, as in Lemma 4.6. The pairing ensures it is nonzero. If there are no cosets, choose any nonzero quotient vector. Lifting it extends C by one isotropic dimension and removes every nonzero short error from the dual. Lemma 2.3 gives the claim. The boundary k=n is the full Hilbert space and d=1. Distance 1 is always available.

**Binary variant.** The same pairing equations are consistent exactly when every zero-sum relation among the cosets has even length. Over F₂, a zero-sum subset is a disjoint union of minimal zero-sum subsets by repeatedly removing one. Thus it suffices to exclude only odd minimal circuits. Equivalently the all-ones target is orthogonal to every left-kernel relation of the pairing matrix. Even circuits need not prevent the extension.

## Counting circuits

Write Z_t for the number of ordered t-tuples in W summing to zero in the original vector space. Let x₁,…,x_t be short representatives of a minimal circuit and c their sum in C.

* If c=0, the first t−1 are independent and their span meets C trivially. Lemma 4.7 bounds the probability for any eligible tuple by A^(1−t). Counting all Z_t tuples can only enlarge this bound.
* If c≠0, the t vectors are independent and their span intersects C exactly in the line spanned by c. First require c in C, with probability p. If any representative is not orthogonal to c, the event is impossible. Otherwise condition on c in C and quotient by its line inside its orthogonal complement. The resulting uniform isotropic space has dimension m−1, and the image of the tuple spans t−1 dimensions that must meet it trivially and lie in its dual. Lemma 4.7 gives conditional probability at most (2/A)^(t−1), as in Lemma 4.8, equations (7)–(8). If m=0 this entire case is impossible and p=0. At most M^t−Z_t tuples have nonzero sum.
* Each circuit gives at least t! ordered tuples by permuting representatives. Counting arbitrary tuples above only overcounts the eligible ones. A union bound over sizes and the short-check event gives the following **strict** certificate.

    B(I) = Mp + sum_{t in I} [Z_t + p 2^(t−1) (M^t−Z_t)] / [t! A^(t−1)] < 1.

BLIND.csv uses all sizes 3..T in the column all and only odd sizes in odd. Neither calculation assumes that events are independent. The use of this argument for finite lengths follows from the finite counting steps directly. The large-n probability bound of Lemma 4.9, the exponential in Corollary 4.12 and the entropy hypothesis of the asymptotic theorem are unnecessary here.

## Optional comparisons recorded before opening the list

* eq6_all and eq6_odd replace p in the bracket only by 2A/N and M^t−Z_t by M^t. This gives the looser last inequality (6) since (2A/N)(2/A)^(t−1) = A^(−t) 2^(−2h+t). The short-check term remains Mp.
* full_ball additionally counts tuples in the whole ball, including zero, with M+1 choices per coordinate of the tuple. Use its own zero-sum count as well, and all circuit sizes. An occurrence of zero is harmless overcounting in these two numerators.
* cut_all and cut_odd also allow a Markov cutoff. Let X count the nonzero short vectors in C^perp. Its exact mean is μ = M(N/A−1)/(N−1). For a cutoff L<T, take the corresponding sum only through L and add μ/(L+1), because a larger circuit implies X≥L+1. Use the best of these sufficient tests and the complete sum with no tail. L=2 dominates smaller cutoffs. For odd sizes only, a cutoff just before the next odd size dominates earlier cutoffs with the same partial sum. All of these are rigorous finite alternatives.

## Integer counts and decisions

For a character with j nontrivial coordinates the transform λ_j of 1_W is the sum of coefficients of degrees 1 to d−1 in

    (1 + 3x)^(n−j) (1 − x)^j.

There are binom(n,j) 3^j such characters. A trivial character contributes three positive signs on the three nonzero symbols of a site. For a nontrivial character the three signs sum to −1. Summing a character over the whole dual group annihilates every nonzero vector. Consequently

    Z_t = (1/N) sum_{j=0}^n binom(n,j) 3^j λ_j^t.

The whole-ball transform is λ_j+1. The main program generates coefficients by differentiating the polynomial and checks the second moments and exact divisibility by N. Integer slack after size t uses denominator N(N−1) A^(t−1) t!. Equality to one fails. The following shortcuts preserve the exact decisions.

1. When V=M+1 ≤ A, Mp ≤ A²/N ≤ 1/16. Every summand is bounded by (1 + 2^t/16)/t! since there are at most V^(t−1) zero sums. Starting at t=3 the two series have consecutive ratios at most 1/4 and 1/2. Their sum plus 1/16 is below one.
2. If Z₃ ≥ 6A² and μ≥3 then even the shared size-three term reaches one, and stopping before it costs at least one in the cutoff test.
3. After size t the first omitted term is bounded by [V^t + (2A/N) 2^t V^(t+1)] / [(t+1)! A^t]. The subsequent majorant ratio is at most 2V/[A(t+2)]. Whenever this is less than one, the infinite geometric upper bound can certify a pass. Otherwise keep going. A nonpositive slack already fails for complete sums. Cutoffs are tested before each next term until a pass or until no later cutoff can pass.
4. Enlarging W increases the counts of zero-sum and nonzero-sum tuples separately. All failure bounds at fixed cutoff are nondecreasing in radius, and so is their minimum. After all variants fail for a fixed (n,k), no later radius can help. No distance is clipped to the table or to a known upper bound.

## Independent verification

small.py compares direct XOR convolution with character counts, enumerates small pairing systems, and uses Python fractions with every term through T for lengths 2–20, including radii far outside the useful range.

cross.py reads the table by row and column independently of the link coordinates. It extracts the transform by direct binomial sums using the coefficient of x^(d−1) after dividing the polynomial by 1−x and subtracting the zero vector. It checks the successful radius and first failed radius for all, odd, cut_all and cut_odd. Distance 1 is vacuous. Every contribution is enclosed by consecutive integer multiples of 10^(−36), with an assertion on any undecided threshold. When t is even, Z_(t+j) ≤ M^j Z_t follows termwise from |λ|≤M. This gives an alternate tail bound by summing two geometric series with ratios M/((t+1)A) and 2M/((t+1)A) after an even t. These are rational enclosures, with no floating point in the verdict.
