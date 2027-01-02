# Correlation for a sum of tensor networks

**Repository derivation** · [Overview](README.md)

Use the [shared-label theorem](../notes/correlation.md) with $Y$ a product of independent labels, $w(Y)$ its value in base two, $W(S)$ the normalized width of the output sites and $\gamma$ the absolute Frobenius cosine with $Y$. Work on a modular spectral flat as in the source theorem.

The following calculation is a consequence of the preceding results. Assume $W=W(S)>0$ and let $X=\sum_{j=1}^m X_j$. Each branch is obtained by local contractions of its own independent internal wires and arbitrary local tensors. Branch $j$ can use any auxiliary sites in the flat. Let its total wire cost be at most

$$
B_j=\sum_{e\text{ in branch }j}\ell_e\log_2 r_e ,
$$

where $\ell_e$ is the Euclidean length and $r_e$ the dimension. A local auxiliary tensor can be folded into the linear map at its site. Keeping only the external legs after contraction leaves a tensor on $S$ of logarithmic value at most $B_j$ for every $H$.

Normalize on $S$ **after** eliminating the auxiliary indices. Pointwise in $H$ we have

$$
2^{H(X)/W}\le\sum_j2^{H(X_j)/W}\le\sum_j2^{B_j/W}.
$$

The first inequality follows by forming a direct sum and forgetting its branch coordinates. Therefore

$$
\boxed{\gamma(X,Y)^2\le \min\left\{1,\sum_j 2^{(B_j-w(Y))/W}\right\}.}
$$

The argument allows arbitrary complex coefficients and cancellation between branches. No bound on the sizes of the local maps was used. A single branch with cost $B+W$ contributes exactly as much to the right side as two branches with cost $B$. The formula bounds achievable overlap. Equality of those bounds need not produce equivalent implementations.

An equivalent squared-error statement follows by minimizing over a complex scalar $\lambda$,

$$
\inf_\lambda\frac{\|Y-\lambda X\|_F^2}{\|Y\|_F^2}=1-\gamma(X,Y)^2 .
$$

This form applies even if the proposed approximation came with a poorly chosen overall normalization.

## Full cut ranks with vanishing possible overlap

Place three sites on a unit equilateral triangle. Let $Y$ have an independent $q$-symbol wire on each edge. Thus $W=3/2$, $w=3\log_2q$. Give every branch cost at most $2\log_2q$. The last formula implies

$$
\gamma^2\le m q^{-2/3}.
$$

At fixed squared overlap $c>0$, at least $c q^{2/3}$ branches are required. For $m=3$ and $q=2^{15}$, the squared cosine is at most $3/1024$.

Now let $D=q^2$. Consider three branches with coefficients

$$
X_{ijk}=\delta_{ij}\delta_{k1}+\delta_{jk}\delta_{i1}+\delta_{ki}\delta_{j1},
\qquad 1\le i,j,k\le D.
$$

Each term uses only one $D$-dimensional wire. In the first flattening the columns $(j,1)$ form a diagonal submatrix with diagonal $(3,1,\ldots,1)$. By symmetry all three cut ranks are $D$. The target has the same ranks. A test using only those three ranks cannot see this obstruction.

One can calculate the actual overlap for this specific $X$. Index each site by a pair in $[q]^2$ in cyclic order, with the distinguished letter $(1,1)$. A target entry satisfying any chosen branch requires all three edge letters to be $1$. Hence $\langle X,Y\rangle=3$. The distinct pairs of branches share exactly one nonzero entry, so $\|X\|_F^2=3q^2+6$ and $\|Y\|_F^2=q^3$. Consequently

$$
\gamma^2=\frac{3}{q^3(q^2+2)} .
$$

This can be much smaller than the uniform bound. The latter constrains **every** allowed three-branch architecture. The exact value concerns one choice of coefficients. Neither calculation establishes optimality of the exponent for this class.

[Evaluate the inequalities without constructing the tensor](../examples/overlap.py) · [Two-error estimate](../notes/arithmetic.md) · [Common-label geometry](../notes/rigidity.md)

Rescale one slice at a time before applying the same inequality. This gives the exact error for [unequal shared amplitudes](weighted-labels.md), including arbitrary off-diagonal approximants.

---

[All chapters](../README.md#reading-order) · [← 16 · An elliptic period matrix](period-example.md) · [20 · Two-stream learning and fidelity](learning.md) →
