# How much of a tensor can a cheaper network reproduce?

An exact construction can fail because one coefficient has the wrong sign. A good approximation could tolerate that. To rule out approximation one needs to turn a nonzero overlap with a target into a way of recovering the target. This chapter reconstructs such an argument and works out what it gives for a sum of networks with **unequal** budgets.

## Two Euclidean structures

Let $Y$ be a product of independent shared labels, placed on a finite set $S\subset\mathbb R^k$. A factor with alphabet $q_\nu$ is copied to the sites $P_\nu$. Write

$$
W(S)=\sqrt{2\pi}\,\mathbb E\max_{s\in S}\langle g,s\rangle,\quad
w(Y)=\sum_\nu W(P_\nu)\log_2 q_\nu,\quad
\mathcal P_k(X)=\sup_H H(X).
$$

The supremum runs over ordinary compatible prices on the entire flat over the chosen field. For a nonzero real or complex tensor $X$ in exactly the same format, set

$$
\gamma(X,Y)=\frac{|\langle X,Y\rangle|}{\|X\|_F\|Y\|_F}.
$$

These expressions use different spaces. Translating a particular leg changes the placement, keeping the coefficient array fixed. An invertible local change of basis can change the coefficient angle while leaving all prices fixed. The theorem relates both structures in one inequality.

Given a modular spectral $k$-flat, for $\gamma>0$ the [correlation theorem](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2418) gives

$$
\mathcal P_k(X)+W(S)\log_2(\gamma^{-2})\ge w(Y).
$$

The [flat existence argument](modular-flats.md) supplies the geometric premise. A bound on **one chosen price** of the approximant is insufficient for this use of the theorem. A network realization will give an upper bound uniform in $H$.

## From overlap to a sum of local images

First take a single common letter with $s$ copies. Independently assign a random sign to every letter on each of the first $s-1$ legs. Multiply each basis vector on the last leg by the product of its corresponding signs. For a tuple with a disagreement, some sign occurs once. Its expected coefficient vanishes. Every agreeing tuple survives. Next apply a common random permutation of the alphabet on all legs. Now all surviving coefficients have the same mean.

Apply this construction independently to each letter type. The mean operator is the orthogonal projection onto the line through $Y$. Each sample is an invertible local isometry. It preserves the norm and every spectral price. The mean costs something because combining samples requires an ordinary sum.

Take a positive integer $b$. Regard the $b$ copies of each alphabet as one enlarged alphabet. Scale $X^{\otimes b}$ so the projection equals $Y^{\otimes b}$. The modulus of the scale is fixed by the norm of the projection. If $U$ denotes the transformed sample and $Z$ averages $M$ independent samples, then

$$
\frac{\|U\|_F}{\|Y^{\otimes b}\|_F}=\gamma^{-b},\qquad
\frac{\mathbb E\|Z-Y^{\otimes b}\|_F^2}{\|Y^{\otimes b}\|_F^2}
=\frac{\gamma^{-2b}-1}{M}.
$$

For any fixed $0<\epsilon<1/3$, some average with $M=\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ has relative error at most $\epsilon$. Forgetting the branch index after a direct sum yields, simultaneously for every ordinary $H$,

$$
H(Z)\le bH(X)+W(S)\log_2 M.
$$

This is where the coefficient $W(S)$ appears. It is the price of a bit of branch identity shared by all output sites.

## The step that uses arithmetic

Suppose the claimed inequality fails by a fixed positive amount. Then $bw(Y)-\mathcal P_k(Z)$ grows at least linearly in $b$. Write $L=Y^{\otimes b}-Z$. The ordinary sum bound gives $\mathcal P_k(L)\le bw(Y)+W(S)$ for large $b$. In the [two-error estimate](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2064), take the branch with no divisible error, valid for arbitrary real or complex entries. Put $\alpha=\log_2(1+3\epsilon)<1$. With the actual error in the interval $[0,\epsilon]$ the loss is bounded by

$$
bw(Y)-\mathcal P_k(Z)\le
W(S)\max_{0\le a\le\alpha}\frac{a+h_2(a)}{1-a},
$$

where $h_2$ denotes binary entropy. This constant is independent of $b$. The contradiction proves the assertion. It uses the special target structure throughout. Replacing $Y$ by an arbitrary observed coefficient tensor would lose the stabilizer projection and the input to the two-error estimate.

The coefficient is sharp for a single common label. Keep $r$ of its $q$ nonzero diagonal entries. The retained price is $W(S)\log_2 r$ and $\gamma^2=r/q$.

## One average for an entire collection of comparisons

There is a quantifier change in the [next corollary](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2420-L2444). A probability measure on ordinary prices can serve all tests at once. A direct proof by taking tensor products of tests would charge each cosine with the width of the **union**. This can destroy every useful constant.

For a finite family, apply the averaging step separately with $\epsilon=1/2$. Each $Z_i$ is within half a target norm of $Y_i^{\otimes b}$ and hence has absolute cosine at least $\sqrt3/2$. For multiplicities $p_i$ take their product. The remaining penalty with the union width is bounded independently of $b$. The local averaging costs already have their individual widths. Divide by $b$, take the limit, then extend from integer multiplicities to all nonnegative real weights.

$$
\sup_H\sum_i p_i\bigl[H(X_i)-w(Y_i)+W(S_i)\log_2\gamma_i^{-2}\bigr]\ge0 .
$$

If the convex hull of these test vectors missed the nonnegative orthant, strict separation would contradict this inequality. Finite mixtures suffice for finitely many tests. Compactness of the probability measures gives a common measure for the entire family. Averaging prices preserves additivity on independent products. It need not preserve the nonlinear formula for direct sums.

## A derived bound for branches of unequal cost

The following calculation is a consequence of the preceding results. Assume $W=W(S)>0$ and let $X=\sum_{j=1}^m X_j$. Each branch is obtained by local contractions of its own independent internal wires and arbitrary local tensors. Branch $j$ can use any auxiliary sites in the flat. Let its total wire cost be at most

$$
B_j=\sum_{e\text{ in branch }j}\ell_e\log_2 r_e ,
$$

where $\ell_e$ is the Euclidean length and $r_e$ the dimension. A local auxiliary tensor can be folded into the linear map at its site. Keeping only the external legs after contraction leaves a tensor on $S$ of price at most $B_j$ for every $H$.

Normalize on $S$ **after** eliminating the auxiliary indices. Pointwise in $H$ we have

$$
2^{H(X)/W}\le\sum_j2^{H(X_j)/W}\le\sum_j2^{B_j/W}.
$$

The first inequality follows by forming a direct sum and forgetting its branch coordinates. Therefore

$$
\boxed{\gamma(X,Y)^2\le \min\left\{1,\sum_j 2^{(B_j-w(Y))/W}\right\}.}
$$

The argument allows arbitrary complex coefficients and cancellation between branches. No bound on the sizes of the local maps was used. A single branch with cost $B+W$ contributes exactly as much to the right side as two branches with cost $B$. The formula bounds achievable overlap. Equality in that accounting need not produce equivalent implementations.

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

[Evaluate the inequalities without constructing the tensor](../examples/overlap.py) · [Two-error estimate](arithmetic.md) · [Common-label geometry](rigidity.md)

Rescale one slice at a time before applying the same inequality. This gives the exact error for [unequal shared amplitudes](weighted-labels.md), including arbitrary off-diagonal approximants.

---

[All chapters](../README.md#reading-order)  ·  [← 18 · Zeros, ranks and cycles](arithmetic-applications.md)  ·  [20 · Two-stream learning and fidelity →](learning.md)
