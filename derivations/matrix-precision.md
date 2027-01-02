# Rank and simultaneous approximation at several places

**Repository derivation** · [Overview](README.md)

Take a nonzero matrix $M$ over a number field $F$, of rank $r$. Put its two legs one unit apart. [Paper I, Example 3.2](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1995-L2013) expresses the local functional at a finite place using the elementary divisors. [Simultaneous adelic comparison](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L91-L113) bounds the sum of these local differences. Here we ask the approximation question from [Theorem 2.2](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1173-L1197) directly.

How much exponential accuracy can one obtain if the rank of the approximant must save a fixed exponent? In the following calculation we may choose the exponent arbitrarily small and positive. Requiring a particular saving changes the optimum.

## Exact envelope for two sites

Use the Euclidean norm of all entries at an infinite place and their maximum absolute value at a finite place. Write $C=\bigwedge^r M$ in the exterior bases, so its entries are all $r$-rowed minors. Put $h(M)=\sum_v n_v\log\|M\|_v$, using the weights of [Chapter 32](../notes/prices.md).

For a set of places $S$, let $A_S$ be the supremum of $\sum_{v\in S} n_v a_v$ with $a_v\ge0$ such that, for some **common fixed** $\delta>0$ and arbitrarily large common powers $k$, matrices $B_{v,k}$ over $F$ satisfy

$$
\operatorname{rank} B_{v,k}\le r^k e^{-k\delta},\qquad
\|M^{\otimes k}-B_{v,k}\|_v\le \|M\|_v^k e^{-k a_v}.
$$

A zero rate permits the zero matrix. For a finite set the answer is a sum of local numbers,

$$
A_S=\sum_{v\in S}n_v b_v,\qquad
b_v=\log\|M\|_v-\frac1r\log\|C\|_v
    -\mathbf 1_{v\mid\infty}\frac{\log r}{2}.
$$

Only finitely many $b_v$ are nonzero. Taking the supremum over finite sets gives the following identity derived here for the matrix case.

$$
\boxed{\displaystyle
A_{\mathrm{all}}=h(M)-\frac12\log r-\frac1r h(\bigwedge^r M).}
$$

Both subtractions matter. The first comes from the number of singular directions sharing Euclidean energy. The second records the projective position of the maximal minors. For an invertible square matrix the second vanishes by the product formula. Under $M\mapsto cM$, $C$ scales by $c^r$ and every $b_v$ remains unchanged.

## Proof by counting directions

Work over the completion first. Let $s_1,\ldots,s_r$ be the positive singular values at infinity, or the absolute values of the nonzero diagonal entries in local Smith form at a finite place. If a scalar was used to clear denominators, undo it on the diagonal. The change of basis is unitary or integral with integral inverse, respectively. Both preserve the designated norm. Thus

$$
\|C\|_v=\prod_i s_i,\qquad
\mu=\frac1r\sum_i\log s_i.
$$

At infinity this is Cauchy–Binet, equivalently the top exterior power has rank one. At finite places use the largest minor of a diagonal matrix. The $r^k$ directions of the tensor power have sizes $s_{i_1}\cdots s_{i_k}$. Their logarithms under **uniform counting of the directions** are sums of independent variables of mean $\mu$.

**Optimal truncation.** In Euclidean norm a rank-$R$ approximation leaves at least the sum of the squares of the discarded sizes as squared error. Indeed projection on any $R$-dimensional column space retains at most the largest $R$ squared singular values, by writing its trace against the diagonal squared singular matrix. At a finite place error at most $t$ requires retaining every size strictly larger than $t$. On their square diagonal submatrix, multiplying the error by the inverse diagonal gives a matrix of norm $<1$. Adding it to the identity leaves an invertible matrix. Keeping exactly those directions suffices.

**Upper bound.** For each $\epsilon>0$, a fraction $1-o(1)$ of the directions have size at least $e^{k(\mu-\epsilon)}$. An exponentially smaller rank can remove only a vanishing fraction. In the finite-place norm this leaves error at least $e^{k(\mu-\epsilon)}$. At infinity the lower bound has the additional factor $(1-o(1))r^{k/2}$. Divide by $\|M\|_v^k$ and let $\epsilon$ decrease to zero.

**Attainability below the endpoint.** Keep just the directions of size $>e^{k(\mu+\epsilon)}$. Their count is at most $r^k e^{-k\delta_v}$ for some $\delta_v>0$. Indeed for a uniform index $I$, $\log\mathbb E\,s_I^t=t\mu+O(t^2)$ as $t\downarrow0$. Apply the exponential Markov bound at sufficiently small $t>0$. The discarded sizes give precisely the reverse estimates, with $+\epsilon$ in place of $-\epsilon$. For positive $b_v$ take $a_v<b_v$ and leave enough slack to approximate a rank factorization by matrices over $F$, dense in the completion. Zero rates use zero. A minimum over the finitely many positive savings works for all large $k$. This proves the supremum, including the case of equal sizes where $b_v=0$.

**A stronger simultaneous form.** Even a single $F$-matrix per power suffices for a finite set if its height is unconstrained. Pad all local factorizations to the common rank allowance and use weak approximation on their two lists of entries. For $r>1$ choose the common saving smaller than $\log r$. At an infinite place with rate zero retain at least one singular direction, giving strict slack. At a finite place the allowed closed ball is also open. Thus continuity of multiplication suffices. For $r=1$ all rates are zero and one uses the zero matrix everywhere. This argument supplies no denominator bound. It would be invalid to import it into a model that constrains the size of the approximant.

## A pair that the real spectrum cannot distinguish

The two matrices of [Chapter 32](../notes/prices.md) have $MM^\top=\operatorname{diag}(1,25)$, rank two and height $\frac12\log 26$. Their maximal minors are $(5,0,0)$ and $(3,4,0)$. Thus $h(C)$ is respectively $0$ and $\log 5$.

| Quantity in nats per copy | $A$ | $B$ |
|---|---:|---:|
| Archimedean supremum | $\frac12\log(13/5)$ | $\frac12\log(13/5)$ |
| Supremum at $5$ | $\frac12\log5$ | $0$ |
| Sum | $1.282475$ | $0.477756$ |

The difference is visible **at finite powers**. For primitive integer $M$ and positive Smith factors $d_i$, put $F_p(z)=\sum_i z^{\operatorname{ord}_p d_i}$. The minimum rank for relative maximum error at most $p^{-b}$ is

$$
R_p(k,b)=\sum_{m<b}[z^m]F_p(z)^k .
$$

This is exact over the rationals using integer Smith operations. The strict inequality excludes a direction of size exactly $p^{-b}$. For $A$, $F_5=1+z$. For $B$, $F_5=2$. At $k=64,b=16$ the answers are $224\,723\,513\,577\,529$ and $18\,446\,744\,073\,709\,551\,616$. No tensor power has to be stored.

Run the [calculation](../compute/matrix_precision.py) with Python and SymPy.

```sh
python3 compute/matrix_precision.py '[[1,0,0],[0,5,0]]' --local 5 64 16
python3 compute/matrix_precision.py '[[1,0,0],[0,3,4]]' --local 5 64 16
```

The program divides out the content, computes Smith form and obtains $\|C\|_\infty^2$ from the first nonzero coefficient counted from the constant end of the smaller Gram characteristic polynomial. If $F=\sum f_j z^j$ and $D=F^k$, the identity $FD'=kF'D$ computes the needed coefficients in increasing order. Rank counts are integers. Displayed logarithms are rounded.

## How far the calculation travels

For a primitive integer matrix the slope at zero of $\log r-\log\sum_i |d_i|_p^\lambda$ is exactly $b_p$. At infinity the answer is half the relative entropy from the uniform distribution to $s_i^2/\sum_j s_j^2$. The uniform measure appears because the rank constraint counts directions. A target with ordinary vanishing relative error leads to a different rate problem.

A flattening of a higher tensor gives the same result **if the model constrains the rank of that flattening**. A decrease of a general logarithmic spectral value need not force an exponential decrease in this rank. No implication for arbitrary higher tensors follows from this calculation.

[Chapter 41](weighted-labels.md) gives the full tradeoff at fixed rank exponent and a higher-order case that can be solved without a rank bound. It also gives an example where restricting denominators changes an infimum to a larger minimum.

---

[All chapters](../README.md#reading-order) · [← 26 · Two pairings and a missing third](pairings.md) · [41 · Shared labels of unequal weight](weighted-labels.md) →
