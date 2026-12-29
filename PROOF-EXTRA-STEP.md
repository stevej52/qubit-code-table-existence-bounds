# The additional counting step behind the tight column

This step is **not in the paper** of C. Yuan and R. Zhu (arXiv:2611.16447). It was introduced in this project by
OpenAI's Codex, checked by Anthropic's Claude (Opus 5.5) with an exact count, and implemented again by Codex from a
written description in the independent check (`independent-check/MATCHED-PROOF.md`). Notation as in `README.md`:
`m = n - k - 1`, `B` the set of Pauli strings (vectors of `F_2^{2n}`) of symplectic weight at most `d - 1` including
0, `V = |B|`, and for `x` of weight `w`, `F_w = sum_{v in B} (-1)^{<x,v>}` (it depends only on `w`). `C` is a
**uniformly** random isotropic `m`-dimensional subspace.

Terms. A **witness** is an ordered tuple `(x_1, ..., x_t)` of nonzero short vectors in `C^perp` whose first `t - 1`
classes are independent modulo `C` and whose sum `c` lies in `C`. An **eligible tuple** is one with `<x_i, c> = 0` for
all `i`. Only eligible tuples can be witnesses when `c != 0` (below).

## Where it enters

In the proof of Lemma 4.11 a failure is a minimal dependent set of `t >= 3` short classes, with short representatives
`x_1, ..., x_t` whose sum `c` lies in the random isotropic space `C`. If `c != 0`, the proof of Lemma 4.8 begins: "If
<c, v_i>_S != 0 for some i, then c is not in C as v_i is in the dual of C. In this case, the probability is zero." So
only tuples whose sum `c` is symplectically orthogonal to every member can contribute. Mode A counts all `V^t` tuples
with the paper's closed form `2^{-mt-2(n-m)+t}`; the tight column counts only the eligible ones, through the bound
below.

## The bound

Let `G_t` be the number of ordered tuples `(x_1, ..., x_t)` in `B^t` with `<x_i, c> = 0` for all `i`, where
`c = x_1 + ... + x_t`. Write the indicator of these `t` equations as

    2^{-t} prod_i (1 + (-1)^{<x_i, c>}) = 2^{-t} sum_{I subset {1..t}} (-1)^{<a_I, c>},  a_I = sum_{i in I} x_i.

Since `<a_I, a_I> = 0`, `<a_I, c> = <a_I, b_I>` with `b_I` the sum over the complement. So

    2^t G_t = sum_I S(I),  S(I) = sum over tuples of (-1)^{<a_I, b_I>}.

- For `I` empty or full, `S(I) = V^t`.
- Otherwise let the two parts have sizes `a <= b`, `a + b = t` (if `I` is the larger part, swap the roles; the sum
  is symmetric). Summing first over the larger part gives `S(I) = sum_y N_a(y) F_{wt(y)}^b`, where
  `N_a(y) <= V^{a-1}` is the number of `a`-tuples in `B` with sum `y`. With `h = ceil(t/2) <= b` and `|F_w| <= V`,

      |S(I)| <= V^{a-1} sum_y |F_{wt(y)}|^b <= V^{a-1} V^{b-h} sum_w c_w |F_w|^h = V^{t-1-h} D_h,

  where `c_w = binom(n,w) 3^w` and `D_h = sum_w c_w |F_w|^h`.

There are `2^t - 2` such subsets, so

    2^t G_t <= T_t := min( (2V)^t , 2 V^t + (2^t - 2) V^{t-h-1} D_h ).

(The independent check writes the same bound as `G_t <= V^t H_t / 2^{t-1}` with
`H_t = 1 + (2^{t-1} - 1) min(1, D_h / V^{h+1})`.)

## How it is used

**Range of `t`.** A minimal dependent set in the `2(k+1)`-dimensional space `C^perp/C` has at most `2(k+1)+1`
members, so only `t <= 2(k+1)+1` can occur; the independent check sums exactly these. The programs here instead
take a product with an exponent `<= 0` as 0, which removes every `t >= 2k+5` and keeps one extra term, `t = 2k+4`,
whose event has probability 0. Keeping it only makes `U` larger.

In the case `c != 0` the probability that a given eligible tuple is a witness is at most
`Pr[c in C] * (conditional Lemma 4.7 product in the quotient c^perp/<c>)`, i.e.
`(2^m - 1)/(2^{2n} - 1) * prod_{i<m-1} (2^{2n-2-2i-(t-1)} - 1)/(2^{2n-2-2i} - 1)`. The Lemma 4.7 and 4.8 products are
products of per-step upper bounds from the proofs, not exact probabilities. The tight column multiplies this by
`T_t / 2^t` and divides by `t!`. The case `c = 0` keeps the Lemma 4.7 product of the proof times the exact count `N_t`
of `t`-tuples in `B` with sum 0, `N_t = 4^{-n} sum_w c_w F_w^t`. The short-check term is the union bound
`(V-1)(2^m-1)/(2^{2n}-1)`, and the Markov term uses the exact expected value,
`(V-1)(2^{2n-m}-1)/((2^{2n}-1)(L+1))` (Markov for an integer variable: `Pr[Z > L] <= E[Z]/(L+1)`). Existence is proved when the sum,
minimized over the cutoff `L`, is below 1. Code: `programs/yz_bound.py`, function `terms`, mode `XB`.

## Checks

- `programs/tests/check_modeB.py`: `2^t P_t <= T_t` for every `t <= n` at `(n,d)` = (3,2), (4,2), (6,3), (10,3),
  (121,12), (125,12), where `P_t` is the exact number of orthogonal tuples (computed by Krawtchouk transforms in
  `yz_bound.py`, itself checked by brute force at 2 to 4 qubits in `test_small.py`).
- The independent implementation (Codex, `independent-check/MATCHED-PROOF.md`) evaluates the same bound with integer
  interval arithmetic and agrees at all 16,359 listed cells.
