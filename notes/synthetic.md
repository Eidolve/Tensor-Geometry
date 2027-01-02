# From a tensor functional to arithmetic sections

Take two maps of curves. A section evaluated at the two images normally gives two independent numbers. Where the graphs meet, the evaluations agree. In a local parameter $t$, the evaluation matrix on the constant and linear functions is

$$
\begin{pmatrix}1&f_1(t)\\1&f_2(t)\end{pmatrix}.
$$

Subtract the rows. The local cokernel has length $\operatorname{ord}_t(f_2-f_1)$ at an isolated intersection. A transverse crossing costs one. This calculation explains the [opening picture in Paper II](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L131-L180). Keep the diagram of restrictions and its lengths, and one can ask for an intersection theory even without an underlying arithmetic surface.

The eight manuscripts in [family 387](../PAPERS.md#synthetic-arithmetic-cohomology) use two numberings. **Paper II** is *Synthetic arithmetic cohomology I*. Papers III, IV and VI are the next three installments. Here the Roman numerals always count papers in the family.

```mermaid
flowchart TD
  A["Artin zeros with multiplicities"] --> B["Positive interpolation"]
  B --> C["Null corrections to a seam"]
  C --> D["Riemann–Roch for a sharp system"]
  E["Euclidean convexity"] --> F["Pressure from weighted bases"]
  G["Homogeneous bounds"] --> F
  F --> H["Operators on a common site"]
  H --> I["Grid inequality and joint sections"]
  D --> J["Arithmetic divisor complexes"]
  I --> J
```

The two sides answer different questions. The left gives formulas conditional on the right kind of section objects. The right supplies objects on which the formulas, jet conditions and entropy bounds hold together. The paper [applies the conditional result twice](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L35381-L35425). The first application supplies sections used to set up the grid equations.

## A positive correction to a signed condition

On two axes, a *seam* $a(x,g)$ records a condition coupling the axes. Its arguments are the difference of the real coordinates and the quotient of the Galois labels. Write $f(x,g)=e^{x/2}a(x,g)$. Nullity requires its Fourier matrices to vanish at the relevant Artin zeros. The first problem is that one starts with a **signed** divisor. Imposing an extra vanishing condition requires a **nonnegative** correction.

[Paper I](https://github.com/openai/math/blob/main/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L142-L166) first resolves the sign of each Artin multiplicity. Knowing the divisor of the product permits cancellation between poles and zeros of individual factors. The [interval inequality and recurrence](https://github.com/openai/math/blob/main/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L1506-L1589) give nonnegativity of a quadratic form on a cone of translates. The recurrence argument accumulates almost identical translates with amplitudes of order $1/W(t)$. The total amplitude diverges, while the accumulated error allowance grows at most linearly in that amplitude. Divide the quadratic inequality by its square.

To isolate an irreducible type $\tau$ and frequency $v$, the paper [averages the translates](https://github.com/openai/math/blob/main/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L1591-L1650) with weight

$$
\dim\tau+\operatorname{Re}\!\left(e^{-ivt}\chi_\tau(g)\right).
$$

The constant makes the expression nonnegative. Time and group averaging leave its contribution only at frequency zero in the trivial representation, where $\zeta(1/2)\ne0$. Orthogonality selects the requested pair and its complex conjugate. Their orders agree, so the inequality determines their common sign. The paper expressly discusses prior proofs. Its important additional input for the next paper is interpolation **with a prescribed support**.

For a zero of order $m$, [Corollary 6.5](https://github.com/openai/math/blob/main/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L1874-L1903) matches the transform and its first $m-1$ derivatives. In the underlying scalar interpolation the jet at frequency zero may change by a constant common to all labels. Averaging against $\rho(g)^{-1}$ turns the discrepancy into a multiple of the projection onto the invariant subspace. It vanishes for each nontrivial irreducible. The trivial type has no zero there. The [construction](https://github.com/openai/math/blob/main/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L2279-L2312) iterates a positive approximation with contracting remainder, then sums the remainders in every derivative norm.

[Paper II uses only the values](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2313-L2324) for this application. For a compact smooth seam, interpolate $-f$ and $f$ by nonnegative $P$ and $P'$ far from the original support. Set $q=e^{-x/2}P$ and $q'=e^{-x/2}P'$. Then

$$
q\ge0,\qquad a+q\text{ is null},\qquad
0\le q\le q+q',\quad q+q'\text{ is null}.
$$

Thus the condition to be imposed sits inside one the theory can already measure. The support constraint forces a quantitative lower bound. [On a fixed bounded interval](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2372-L2396), disjointness and the lower bound for the packet transform force positive residual energy when $a\ne0$. Exact disjoint corrections extend arbitrarily far. Truncation gives approximation.

## Where the old tensor geometry is used

Read [Paper II, the cost of imposing an order](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L31452-L31534) alongside [Euclidean placement](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L502-L512) and [the dilation argument in arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7573-L7583). The issue is that the available functional has no assumed homogeneity. On a Euclidean page, for a nonzero scalar array set $g(s)=\mathsf P_{sx}(T)$. Joint convexity and $g(0)=0$ give, for $0<s<t$,

$$
g(s)\le (s/t)g(t),\qquad
\lim_{s\downarrow0}\frac{g(s)}s\le g(1)
\le\lim_{t\to\infty}\frac{g(t)}t .
$$

Transport bounds the slopes. Both limits are homogeneous, so the basis formula applies at both ends. They give the same **pressure** for the strict model. Equality of the two bounds on this observable is enough. No equality of the two functionals on arbitrary tensors is required.

Here is the finite calculation inside that step. Suppose forms $u_i$ have nonnegative weights $w_i$. Write $r(t)=\dim\operatorname{span}\{u_i:w_i>t\}$. For any independent selection the number above $t$ is at most $r(t)$. Greedy selection in decreasing weight attains all the bounds at once. Integrating gives

$$
\max_{B\text{ basis}}\sum_{i\in B}w_i=\int_0^\infty r(t)\,dt .
$$

For signed weights translate all weights by the same constant and subtract it times the common rank. The argument in II uses a difference of basis weights, integrates against the measure on that page and reads the increment as a rank increase on the active cells. The [scored exterior power theorem](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7462-L7477) explains the earlier calculation. II specifies its own pressure measure and uses the basis formula from 386.3. Interchanging the distributions would change the answer.

## Why a single realization matters

Suppose three one-dimensional cuts in a plane have pairwise intersection zero. Each pair can be placed on the two coordinate axes. No one coordinate frame realizes three distinct lines as axes. Pairwise fits by themselves cannot justify a common-coordinate calculation.

Paper II starts with [finite systems of equations admitting Laurent realizations](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L31030-L31051). The spectral extension realizes the letters as commuting multipliers on one site. A packet indexed by a region has the specified mass, intersections correspond to intersections of regions and multiplication respects Minkowski addition. The [operator theorem](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L32427-L32447) and [grid inequality](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L33652-L33683) bring repeated copies into the same calculation. [Conditioning on other axes](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L35413-L35425) preserves the fraction occupied by the cut on each positive-length piece. This is how the proof obtains the product rule needed to pass from [exchangeable cuts](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L34508-L34530) to [joint sections](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L35428-L35462).

Write $w(B)$ for the available width. The length of a one-axis section object is $w(B)_+$ and intersection is meet of pole bounds. If disjoint evaluations remove total width $u$, the common kernel has length $(w(B)-u)_+$. [The image length](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L35820-L35850) is therefore $\min(w(B)_+,u)$. This is a rank calculation inside the same system that supports the cohomology.

## What Riemann–Roch actually computes

For a forest of nonnull seams [Paper II](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L819-L857) gives $\chi(D)=\det M_D$. Expanding the determinant leaves only fixed vertices and edge transpositions, since a longer cycle needs a cycle in the forest. Each unmatched vertex contributes $w_i$ and each selected edge contributes $-\mathcal E(p_{ij})$. A path $1$–$2$–$3$–$4$ consequently gives

$$
\chi=w_1w_2w_3w_4-E_{12}w_3w_4-E_{23}w_1w_4-E_{34}w_1w_2+E_{12}E_{34},
\qquad E_{ij}=\mathcal E(p_{ij}).
$$

The last term requires disjoint edges. It disappears on a star. This expansion alone gives no theorem for cycles. Even on two axes $\chi=w_1w_2-E_{12}$ is an **alternating** length. When $w_1w_2\le0$ the paper puts the surviving length in degree one. For sufficiently large positive widths the same formula measures sections in degree zero. The next question is which classical arithmetic maps these complexes recover.

---

[All chapters](../README.md#reading-order) · [← 25 · What citations imply](context.md) · [28 · Localization and volume](comparison.md) →
