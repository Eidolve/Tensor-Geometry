# Three questions about matrix multiplication

The phrase *matrix multiplication* can name three distinct mathematical objects. Keep the input, the admissible operations and the limit explicit.

| Problem | What varies? | What is bounded? |
|---|---|---|
| Decompose $M_4$ | A sum of simple tensors over a fixed field | Number of terms in a particular bilinear algorithm |
| [The exponent](matrix.md) | All input sizes and families of algorithms | Infimum of asymptotic exponents in a specified model |
| [Iterated matrix multiplication, family 135](https://github.com/openai/math/blob/main/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/build/paper.tex#L21-L32) | Degree and width both grow, depth stays at five | Size of a syntactically homogeneous arithmetic circuit |

The last input is the polynomial $f=(X^{(1)}\cdots X^{(n)})_{11}$ in independent variables. It has $n^{n-1}$ path monomials. A short algorithm for multiplying one pair of matrices does not impose the required five homogeneous layers on an iteration. Conversely a lower bound with fixed depth places no such restriction on arbitrary algorithms for two factors.

## The linear operator

Separate layers into groups $V,U$ of sizes $k,m$ with $k+m=n$. Let $\mathcal H_E(t)$ be the homogeneous polynomials of degree $t$ in the variables $E$. Take the bidegree $(k,m)$ component of $g$. In the [rank map](https://github.com/openai/math/blob/main/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/build/sections/02-rank.tex#L11-L39), differentiation acts only on $V$ and multiplication only on $U$.

$$
 F_g=g_{[k,m]}(\partial_V,U):
 \mathcal H_V(a)\otimes\mathcal H_U(b)
 \longrightarrow\mathcal H_V(a-k)\otimes\mathcal H_U(b+m).
$$

All substituted operators commute. The untruncated substitution respects products. To estimate a specified bidegree of a product one still sums over its possible intermediate degrees. The rank of each composition is at most the dimension of any intermediate space. This is how the [circuit bound](https://github.com/openai/math/blob/main/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/build/sections/03-circuits.tex#L1-L25) uses homogeneity. The variable partition in that bound is arbitrary among those with the specified layer counts.

## Why this operator separates the two sides

The [lower bound for the target](https://github.com/openai/math/blob/main/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/build/sections/04-moments.tex#L5-L60) chooses a specific partition. The layers assigned to differentiation are separated by runs of one or two multiplication layers. On homogeneous polynomial spaces over $\mathbb C$ use normalized monomials $z^M/\sqrt{M!}$. Set $B=F_f^*F_f$. On its nonzero eigenvalues Cauchy–Schwarz gives

$$
 \operatorname{rank} F_f\ \ge\ (\operatorname{tr} B)^2/\operatorname{tr}(B^2).
$$

The substantive estimate in the paper controls the fourth moment of the singular values by counting paired paths. A bound on the trace alone would allow a single dominant direction. With the common normalizing dimension $D$ and circuit size $S$ the two estimates are

$$
 D e^{-C_1\sqrt n}\le\operatorname{rank}F_f
 \le 2S^2 D e^{C_2\sqrt n}n^{-\sqrt n/100}.
$$

After canceling $D$ and taking square roots, the exponent is $\sqrt n/200$ with a factor exponential in $-\sqrt n$. Since $\log n$ diverges, [the paper obtains](https://github.com/openai/math/blob/main/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/build/sections/06-completion.tex#L9-L28) $S\ge n^{\sqrt n/400}$ above an absolute threshold. Its [block expansion](https://github.com/openai/math/blob/main/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/build/sections/06-completion.tex#L68-L86) gives an upper bound $n^{\sqrt n+4}$ over every field.

## Where the field enters

In ordinary monomial bases the map $F_f$ has integer entries. Nonzero integer minors remain nonzero in every characteristic-zero field, so the rank obtained over $\mathbb C$ transfers by the [argument in Section 6](https://github.com/openai/math/blob/main/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/build/sections/06-completion.tex#L31-L63). This step can fail after reduction modulo a prime. Compare the [finite matrix decompositions](../references/multiplication.md) and the [Lean statement](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/DepthFive.lean#L118-L129).

The mechanism here is subadditivity of an operator rank and a dimension estimate under composition. [Spectral comparison](spectrum.md) requires multiplicativity on tensor products, additivity on full direct sums and monotonicity under restriction. The circuit argument supplies no identification of its operator rank with a spectral point.

---

[All chapters](../README.md#reading-order) · [← 08 · Circuits and set systems](circuits.md) · [09 · Fourier transforms and tapes](fourier.md) →
