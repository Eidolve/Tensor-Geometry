# What is fixed when a spectral point varies?

**Literature comparison** · [Overview](../README.md#literature-comparisons)

This comparison keeps the claims of each source distinct. The geometric argument depends on which configurations must coexist.

## A fixed number of tensor factors

Strassen's *The asymptotic spectrum of tensors*, Journal für die reine und angewandte Mathematik 384 (1988), 102–152, develops the dual description of asymptotic tensor comparison. For a fixed number of factors the points are normalized, monotone semiring homomorphisms. [Christandl, Vrana and Zuiddam](https://arxiv.org/abs/1709.07851) construct quantum functionals for complex tensors. These supply concrete points on the full family of complex tensors of the given order.

[Vrana and Zuiddam](https://arxiv.org/abs/2611.34664), in a 2026 preprint, prove path connectedness for complex tensors of every fixed order $k\ge3$. Each point can be joined to any one-leg flattening rank. Their interpolation uses decomposition into types associated with symmetric-group representations. Evaluation on a given tensor is continuous in the pointwise topology. Compactness then makes its image a closed interval.

The hypotheses stop at fixed order and field. A path that keeps a list of label values fixed would have to lie in a fiber of the evaluation map. Path connectedness of the ambient space alone implies no such assertion about a fiber. Even a continuous path from minus one to one need not keep the square of the coordinate fixed.

## A finite set and its subsets

[Bryant and Tupper](https://arxiv.org/pdf/2612.34058), Theorems 2–3, reformulate the compatibility across subsets using spectral semidiversities. A semidiversity assigns a number $\delta(A)$ to a finite subset, allowing zero on some sets of size greater than one. The term *spectral* imposes realization by a compatible family of functionals. On a finite set $X$ normalized by $\delta(X)>0$, the information carried by one spectral point on the full set includes

$$
 \delta(A)=\delta(X)\log_2\phi_X(\operatorname{pad}_X\Delta_A(2)).
$$

Padding supplies a one-dimensional factor at each site outside $A$. The inverse direction needs the direct-sum renormalization in [the fixed-set argument](../notes/spectrum.md). Knowing the numbers $\delta(A)$ alone is weaker than specifying $\phi_X$ on all coefficient arrays.

Their Theorem 5 identifies the matrix multiplication exponent by the ratio

$$
 \omega=\sup_\delta
 \frac{\delta(\{1,2\})+\delta(\{1,3\})+\delta(\{2,3\})}
      {\delta(\{1,2,3\})},
$$

over nonzero spectral semidiversities on three sites in the paper's setting. Indeed the three padded binary wires multiply to the matrix tensor $M_2$. Taking a logarithm adds their evaluations. Asymptotic rank duality then takes the supremum. The ratio formula does not by itself evaluate the supremum.

## A whole flat and an arithmetic extension

If the three sites must sit in a compatible Euclidean flat, [the mean-width theorem](../notes/rigidity.md) fixes the denominator at half the numerator. The restricted ratio is exactly two. A homogeneous tripod imposes different extension conditions, as in the [matrix exponent argument](../notes/matrix.md). There is no conflict between the value of a restricted ratio and a supremum over a larger domain.

For the [arithmetic tensor curve](../notes/prices.md) one needs a rational Euclidean system, compatibility on the stipulated placements, and a bound on centered dyadic residues. A path in a complex spectrum of fixed order is insufficient to supply these hypotheses. The [last paper in the series](../notes/comparison-curves.md) compares systems arising after the arithmetic construction. It does not identify all initial spectral points.

The [original collection](https://github.com/openai/math) describes mixed stages of verification. The two 2026 arXiv contributions above are cited as preprints. None of the implications here requires treating a public release as independent verification of another release.

---

[All chapters](../README.md#reading-order) · [L2 · Matrix multiplication identities](multiplication.md) →
