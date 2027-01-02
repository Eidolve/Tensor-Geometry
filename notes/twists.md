# A product of four factors has a fourth-order zero. Which factors vanish?

Take $H=\mathbf Q(\zeta_{11})^+$, cyclic of degree five. [Paper VIII](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L225-L269) uses the rank-one curve

$$
F_1:y^2=x^3-4x^2-32x-16
$$

and the fourfold $A=\ker(\operatorname{Res}_{H/\mathbf Q}(F_1)_H\to F_1)$ of the trace. In this example $F_1(H)=F_1(\mathbf Q)=\mathbf Z P$, $P=(13,33)$. Thus $A(H)$ consists of five multiples of $P$ whose coefficients sum to zero. Cyclic permutation leaves no nonzero invariant vector. The two ranks are four and zero.

For a faithful character $\psi$,

$$
\prod_{j=1}^4 L(A/\mathbf Q,\psi^j,s)
       =\frac{L(A/H,s)}{L(A/\mathbf Q,s)}.
$$

[Ordinary BSD](leading-term.md) gives a zero of order four for the product. For holomorphic factors conjugation forces the orders to have the form $(a,2-a,2-a,a)$. All three rows below survive that test.

| Orders | Total | Do they match the actual representation? |
|---|---:|---|
| $0,2,2,0$ | 4 | No |
| $1,1,1,1$ | 4 | Yes |
| $2,0,0,2$ | 4 | No |

Here is the extra calculation. The action on the complexified point space is the regular representation minus the trivial representation. Its trace is $4$ on the identity and $-1$ on every other element. With $\omega=e^{2\pi i/5}$ the multiplicity of $\psi^j$ is

$$
m_j=\frac{1}{5}\left(4-\sum_{k=1}^{4}\omega^{-jk}\right)
=\begin{cases}0&j=0,\\1&1\le j\le4.\end{cases}
$$

Conversely, take any proposed row and form the trace at the generator with $\psi(g)=\omega$. The trace would be

$$
a(\omega+\omega^{-1})+(2-a)(\omega^2+\omega^{-2})
=-1+(a-1)\sqrt{5}.
$$

Every row agrees at the identity. One nonidentity trace of $-1$ distinguishes the actual row. This is a calculation on the representation side, conditional on interpreting the orders as multiplicities.

Fourier inversion determines the point multiplicities. The [individual rank theorem](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L2630-L2640) is what identifies these with analytic orders. Rank over every intermediate field would add no more equations here, since there are no proper intermediate fields.

## Follow one summand through both calculations

Let $F/K$ be finite Galois with group $G$, $\tau$ a complex representation, and $e$ an idempotent in $\operatorname{End}_K^0(A)\otimes_{\mathbf Q}\mathbf C$. [The convention in VIII](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L171-L192) takes inertia invariants after tensoring. For the corresponding summand the theorem states

$$
\operatorname{ord}_{s=1} L(A/K,e,\tau,s)
=\dim_{\mathbf C}\operatorname{Hom}_G\big(\tau,e(A(F)\otimes\mathbf C)\big).
$$

An irreducible of dimension $d$ occurs $d$ times in the regular representation. In its complex matrix block a rank-one idempotent selects a single copy. The proof has to use that same selection on both sides.

```mermaid
flowchart TD
  A["One projector"] --> B["Fixed subspace at original growth"]
  B --> C["Projected marked determinant"]
  C --> D["Multiplicity of the torus pole"]
  A --> E["Coefficient embedding with Frobenius"]
  E --> F["Projected Euler factors"]
  F --> G["Euler logarithm"]
  D --> H["Order and leading modulus"]
  G --> H
```

* **Arithmetic side.** [Taking germs too early](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L301-L320) can erase a class, since applying the projector may require a larger growth bound. Take its fixed subspace at the original bound, with the induced ball, then pass to germs. The height pairing identifies the complexified cocharacter space of the split torus with the point space. The projected marked determinant is regular at the center. Removing the torus leaves [one logarithmic singularity per retained direction](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L3425-L3448).
* **Euler side.** Knowing separately the multiplicities of coefficient embeddings and the roots of the full Euler polynomial does not assign roots to embeddings. [Adjoin Frobenius to the coefficient field](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L322-L344). Integral units preserve volume. The unit theorem and complex conjugation constrain the ranks of the joint embeddings and their sum is fixed by crystalline homology. This supplies [joint local multiplicities](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L3573-L3584) and [projected Euler comparison](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L3672-L3679). [The closing proof](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L3821-L3868) uses VII's weight-one estimate to reach the central disk.

## How far the formula extends

For $e=1$ and an integral virtual character taking rational values, [Artin induction](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L194-L220) gives $\chi_\tau=\sum_D b_D\chi_{\mathbf C[G/D]}$ with $b_D\in\mathbf Q$. Each permutation term is an ordinary BSD calculation over $F^D$. The real logarithm gives the leading Laurent coefficient

$$
C_\tau=\prod_D\mathcal B(A/F^D)^{b_D}.
$$

The use of the word *virtual* matters. For a quadratic extension the difference of the sign and trivial characters has order $\operatorname{rank} A(F)-2\operatorname{rank} A(K)$, possibly negative. In dimension zero the residual geometric discrepancy in the relative proof would cancel even before absolute calibration, since $\sum_D b_D [F^D:K]=0$ [by the dimension calculation](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L2267).

For a general complex summand [the determinant gives $|C|$](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L3869-L3884). A product of conjugate leading coefficients loses the phase. The argument can be followed analytically from infinity, but [a general arithmetic phase formula](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L345-L359) and [the integral comparison across characters](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L2808-L2813) remain distinct questions. The [four-derivative calculation](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L4836-L4852) does more for its particular field. The [published equivariant Lean target](../formal/README.md) concerns orders for $e=1$.

## Three consequences with different inputs

| Question | Mechanism and scope |
|---|---|
| Can a whole primary group be prescribed? | [Full order and density](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L8531-L8556) gives a cyclic primary group of order $n/e$ in the indicated trace kernel. For a nontrivial finite abelian $p$-group of exponent $d$, [the construction](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L8682-L8696) takes degree $d$ for odd $p$ and $2d$ at two, uses subfields for the cyclic factors and takes the product. The resulting abelian variety over $\mathbf Q$ varies with the group. This strengthens a direct-summand assertion in a different direction from [prescribing the splitting field](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L5925-L5942). |
| What do central values add to the higher weights? | [The cyclotomic argument](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L8698-L8713) uses the higher special values of V to test units. A denominator involving $p$ can hide a zero from such samples. Central coefficients from VII supply another test. The [height-one length equality](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L8754-L8773) excludes primes containing two. The separate branch determinant statement has a different scope. |
| What can two spectra reveal jointly? | [The moving-window theorem](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L10649-L10675) and [Gaussian limit](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L10708-L10723) use the same random height for a fixed finite list of objects. For abelian varieties over $\mathbf Q$ the covariance is the rank of $\operatorname{Hom}_{\mathbf Q}(A,B)$. For nonisogenous elliptic curves it vanishes. The statistic uses weighted residues of logarithmic derivatives in shrinking windows with $w\log T\to\infty$. |

---

[All chapters](../README.md#reading-order) · [← 30 · Frobenius traces](frobenius.md) · [32 · One functional across all places](prices.md) →
