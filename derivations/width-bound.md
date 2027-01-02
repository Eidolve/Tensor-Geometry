# A bound in terms of squared distances

**Repository derivation** · [Overview](README.md)

For a measurable partition of Gaussian space let $z_i=\mathbb E[g\mathbf1_{A_i}]$. The [propeller result](../notes/context.md) bounds $\sum_i\|z_i\|^2$ by $9/(8\pi)$. Apply it to the cells of a finite configuration.

Let $x_1,\ldots,x_k$ be sites in a Hilbert space, work in their finite-dimensional span and put $\bar x=k^{-1}\sum_i x_i$. Take the cell where site $i$ maximizes $\langle x_i,g\rangle$, breaking ties by index. Subtracting a common center leaves the winning index unchanged. By the [score duality calculation](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/build/sections/extremizers.tex#L28-L72) and the [normalization of width](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L25-L58),

$$
\begin{aligned}
W(S)&=\sqrt{2\pi}\sum_i\langle x_i-\bar x,z_i\rangle\\
&\le\frac32\left(\sum_i\|x_i-\bar x\|^2\right)^{1/2}
=\frac32\left(\frac1k\sum_{i<j}\|x_i-x_j\|^2\right)^{1/2}.
\end{aligned}
$$

The mean minimizes the quadratic expression over all common centers. Multiplying by $\log_2 q$ gives a dimension-independent bound on a shared $q$-symbol label using only squared distances. It is sharp. For three sites on a unit equilateral triangle the centered sum is one and the width is $3/2$. Adding sites at the center changes neither side. A bound for a product of independent labels follows by applying the inequality on each support separately, then adding the values. A separate center per support can give a strictly smaller bound than using a single global center.

This is a derived connection. The Gaussian theorem optimizes over partitions. The [flat law](../notes/rigidity.md) fixes the value of a given configuration. Orthogonal symmetry of the Gaussian law permits projection to a smaller span in both problems. Translation of all the scores adds a common centered random variable, preserving expected maximum. The quadratic normalization of the list still changes under translation, explaining why centering improves the estimate.

---

[All chapters](../README.md#reading-order) · [D2 · The tripod optimization](tripod-optimization.md) →
