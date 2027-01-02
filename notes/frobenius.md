# What a Frobenius trace can determine

For the [sign argument](leading-term.md) only a smooth bound in weight one is needed. To recover a distribution one must control tensor moments. Identifying conjugacy classes inside the Sato–Tate group makes a further demand on the coefficients of projectors. These are successively stronger uses of Paper VII.

## The one term that needs cancellation

Write $a_v$ for the Frobenius trace at a good place of norm $q_v$. Let $b$ be a class function on a finite Galois quotient and omit ramification. [Theorem 1.3 of Paper VII](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L536-L563) bounds

$$
\sum_v \frac{\log q_v}{q_v}a_v b(\operatorname{Frob}_v)
            \psi(\log(q_v/X))=O_\varepsilon(X^\varepsilon)
$$

for smooth compactly supported $\psi$, with control in finitely many derivative norms on a fixed support. Individual square-root bounds on $a_v$ would allow a sum on the scale of $\sqrt X$.

Here is [the use of those derivative norms](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L370-L393). Let $w$ be smooth with compact support and with integer translates summing to one. For $X=e^m$ and large $m$ take

$$
\psi(t)=w(t)e^{(1-s)t}/(m+t).
$$

Multiplication by $X^{1-s}$ cancels the logarithm and produces $q_v^{-s}$. On a compact subset of $\operatorname{Re}s>1$ the required norms are $O(1/m)$. Choosing $\varepsilon<\min(\operatorname{Re}s-1)$ gives a summable bound $O(e^{(1-\operatorname{Re}s+\varepsilon)m}/m)$ for the first powers. The contribution from powers $j\ge2$ is already $O(q_v^{1-2\operatorname{Re}s})$ per good place. Restoring finitely many local logarithms gives the logarithm of the Euler function. Exponentiating proves [nonvanishing](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L1853-L1879). For a real character, reflection from absolute convergence gives positivity on the real ray.

## How the proof detects overlap without joint coordinates

[The fixed interval reduction](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L2322-L2361) converts a hypothetical large sum into a problem about changing which digits are read on two systems of prime graphs. The [energy of the average filtration](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L3390-L3416) measures overlap. Two filtrations have a joint description, but a simultaneous description of all of them may fail. The actual argument uses their least-squares mean, computing upper levels by maximizing threshold scores.

One can calculate exactly what this measures in the [coordinate case](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L4494-L4520). Take $N$ readings of $T$ independent centered scores of variance one. Each reading omits $b$ positions. With $\pi_j$ the fraction omitting position $j$, the variance of the mean of the unnormalized sums is

$$
\sum_j(1-\pi_j)^2=T-2b+\sum_j\pi_j^2.
$$

For three readings of six positions, each omitting two, always omitting the same pair gives variance four. Omitting three disjoint pairs gives $8/3$. Every individual variance is four. More generally, confinement to $F$ positions forces $\sum_j\pi_j^2\ge b^2/F$, while disjoint omissions give $b/N$. This explains the direction of the strict inequality when $F<Nb$.

[The near graph estimate](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L4630-L4640) proves separation with auxiliary readings even without a common encoding. On the far graph [transport at bounded clipping height](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L5555-L5595) instead forces the difference of energies to tend to zero. Matching the two comparisons gives a contradiction. The paper [identifies the precise inputs from the section theory](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L509-L517). The route to the sign does not presuppose the general leading coefficient.

## A root at every place can disappear globally

For an elliptic curve without complex multiplication, write the good local roots as $\alpha_v,\beta_v$ with $\alpha_v\beta_v=q_v$. The normalized symmetric square has eigenvalues

$$
\alpha_v^2/q_v,\quad 1,\quad \beta_v^2/q_v.
$$

There is a local eigenvalue one everywhere. Yet in the normalized tensor square the invariant endomorphisms are scalars, and the corresponding line lies in the **alternating** summand. The symmetric summand has no nonzero common invariant. [VII gives this example](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L5965-L5988) before identifying the pole order.

Under the hypotheses of [the tensor theorem](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L5994-L6039), the shifted twisted Euler product takes the form

$$
L^S(V,\tau,\alpha+s)=\zeta_K^S(s)^{m(V,\tau)}\exp H(s)
\quad(\operatorname{Re}s>1/2).
$$

Here $m$ measures the matching Tate multiplicity after semisimplification. Extracting one linear factor from each local polynomial would give the wrong inference about this pole. Tensor products of characteristic-polynomial coefficients and their conjugates test the moments of the [joint law](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L6214-L6245).

## From the joint law to Sato–Tate

```mermaid
flowchart TD
  A["Smooth trace bounds"] --> B["Tensor moments and poles"]
  B --> C["Joint polynomial law"]
  D["Mumford–Tate"] --> E["Rational commutant"]
  F["Milne rationality"] --> G["Traces with projectors"]
  E --> G
  G --> H["Irreducible characters"]
  C --> H
  H --> I["Sato–Tate classes"]
```

The [full Sato–Tate theorem](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L6326-L6360) identifies a single compact group and conjugacy classes independent of realization. A polynomial in the original representation can miss characters of that group. The proof uses [Mumford–Tate](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L109-L116) to obtain a rational commutant on tensor powers and then tests an individual projector.

For $e=\sum_i t_i\otimes a_i$ split over a number field, [the trace of a power on its image](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L6450-L6486) is $\sum_i a_i c_{v,r}(t_i)$. Why are the $c_{v,r}$ common rationals? [The graph of Frobenius](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L6420-L6441) is the inverse image of the origin under $(x,y)\mapsto y-\pi^r x$. The point class of a $d$-dimensional variety here is $\theta^d/\int\theta^d$ for an ample class. Pairing the graph with the specialized Hodge class of $t_i$ therefore needs exactly rationality for products of divisors. [Milne's rationality statement](https://github.com/openai/math/blob/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/00_intro.tex#L29-L56) gives that rational number. Newton identities recover the characteristic polynomial of the summand. The irreducible characters now separate compact conjugacy classes.

The paper also treats [connected monodromy and the abelian part](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L7301-L7325) for compatible systems. Isomorphism of the connected groups is the general conclusion. Conjugacy inside the ambient general linear group there uses irreducibility of the connected action.

## Two October inputs with different jobs

[001.1, CM transport](https://github.com/openai/math/blob/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/02_transport.tex#L777-L793) pulls the specialized class back from a CM variety on the special fiber. Its [main proof](https://github.com/openai/math/blob/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/05_reduction.tex#L227-L249) transfers the rationality of pairings along this map. The stronger [algebraicity after specialization](https://github.com/openai/math/blob/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/05_reduction.tex#L375-L399) uses [032.1](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/build/sections/01-introduction.tex#L17-L29) as an additional input.

In 032.1, balanced sign functions $v_1+v_2=v_3+v_4$ specify a [four-factor Hodge line](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/build/sections/02-tensors.tex#L303-L312). The [assembly](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/build/sections/06-assembly.tex#L10-L97) combines a nonvanishing mixed theta period and the [extraction of one-form classes](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/build/sections/05c-cm-types.tex#L395-L416) on a common cover. The [reduction](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/build/sections/02-tensors.tex#L332-L336) then puts the general CM class in the rational cycle span. This concerns complex **CM** abelian varieties, their powers and products.

Paper VII invokes the CM result separately to [identify pole orders with dimensions of numerical classes](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L6661-L6695) in every codimension for CM varieties. In the general case this corollary assumes the rational Hodge conjecture in codimension $\min(j,d-j)$. The CM input belongs on that branch. The graph pairing used for Sato–Tate only needs the rationality statement of 001.1. The two October papers cite each other in applications, which can obscure this distinction.

---

[All chapters](../README.md#reading-order) · [← 29 · The leading coefficient](leading-term.md) · [31 · Artin twists](twists.md) →
