# What does the logarithm measure?

The letters $F$, $H$, $P_\lambda$ and $h$ denote different functions. In particular, the value of a spectral point is dimensionless and its logarithm is additive on tensor products. The logarithm depends on a normalization. An arithmetic height also depends on the coefficients.

## The original terminology

[Euclidean geometry, introduction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L12-L25) uses *price* for a positive multiple of the logarithm of a spectral point. The [fixed-set convention](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L8-L35) uses base two. [Arithmetic tensor curve I](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1068-L1108) defines an *ordinary price* using a width and a natural logarithm. Author terminology remains searchable through the source maps and the TeX labels.

The Chinese descriptions in the table are explanatory translations for this guide. They do not claim a standard translation in the literature.

| Symbol | English in the sources | 中文说明 | Mathematical role |
|---|---|---|---|
| $\mathcal X$ in this note | asymptotic spectrum | 渐近谱 | The space of all normalized monotone semiring homomorphisms for the specified tensor preorder. |
| $F$ or $\phi_S$ | spectral point | 谱点 | A function on tensors. It adds on full direct sums and multiplies on tensor products. |
| $H$ | price, ordinary price | 对数谱泛函，取值称为对数谱值 | For an ordinary system on distinct sites of positive width, $H(T)=c(S)\log\phi_S(T)$. The positive scale is part of the geometry. |
| $W(S)$ | normalized mean width | 归一化平均宽度 | Geometric factor for a common binary index in the base-two convention. |
| $P_\lambda$ | local price | 含赋值项的局部泛函 | A local functional with specified response to scalar multiplication. Its monotonicity concerns integral local maps. |
| $h(T)$ | projective height | 射影高度 | Weighted sum of local log norms. Scalar invariance follows from the product formula. |

The word *spectral* has several uses later. A spectral point here is a function, a multiplicity in a measure is a number, and a self-adjoint generator acts on a Hilbert space. [The section argument](returns.md) explains the steps between them.

## A calculation that detects a change of convention

Place the two matrix indices a distance $d>0$ apart. Row and column operations reduce a rank-$r$ matrix to a diagonal with $r$ ones, up to zero padding. The inverse operations are local too. Additivity and normalization then give $\phi(M)=r$. Thus

$$
 H_2(M)=d\log_2 r,\qquad H_{\mathrm{nat}}(M)=d\ln r=(\ln 2)H_2(M).
$$

For $d=2,r=4$ these values are $4$ and $4\ln2$. On a fixed set $S$ with at least two distinct Euclidean sites one has $H_{\mathrm{nat}}(T)=W(S)\ln\phi_S(T)$. A base-two value at an individual spectral point on a fixed full party set can instead have scale one. Restriction to fewer sites may require [renormalizing the spectral point](spectrum.md).

For a rank-one tensor the value of either ordinary logarithm is zero. It does not count instructions needed to write its coefficients. For an ordinary sum $X+Y$ there can be cancellation. Only $X\oplus Y$ makes disjoint blocks at every site.

## A calculation that detects the place

At a finite place $v$ of a number field, write $\ell_v(T)=\ln\max |T_i|_v$. At infinity use the log Euclidean norm of the entries. For $a\ne0$ the [local theorem](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1949-L1996) gives

$$
 H(aT)=H(T),\qquad
 P_\lambda(aT)=P_\lambda(T)+\lambda\ln |a|_v.
$$

At distance one and $v$ over $p$, the [matrix example](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1998-L2017) gives $H(\operatorname{diag}(1,p))=\ln2$ and $P_\lambda=\ln(1+p^{-\lambda})$. Over a different rational prime the local value is $\ln 2$. In general the scale-invariant local difference in this theorem is $H+\lambda\ell_v-P_\lambda$. Dropping the norm term changes it under scalar multiplication.

For a number field $K$ write $v_0$ for the place of $\mathbb Q$ below $v$ and use $n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$. In $h(T)=\sum_v n_v\ell_v(T)$ the scalar terms sum to zero. No local sample or scale $\lambda$ is needed to define this height. For $H$ and $P_\lambda$ on zero use the extended value $-\infty$. The height here is defined on nonzero tensors.

## How to read a claim

A chapter in the source guide reports the result under the cited manuscript's assumptions. A [derivation](../derivations/README.md) states which results it uses and what the additional argument proves. The [research questions](../research/README.md) have no arrows into the manuscript proof graph. A Lean comparator describes the target. Its [implementation](../formal/README.md) is a separate source.

---

[All chapters](../README.md#reading-order) · [01 · One common bit](one-bit.md) →
