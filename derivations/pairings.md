# Two pairings and a missing third

**Repository derivation** · [Overview](README.md)

How much can two independent matrix products recover of a third pairing? There are three answers worth computing. They measure the information available to a single cut, to all Euclidean placements in the shared-label bound, and to the actual network. Already on four terminals the three answers have different asymptotics.

The geometric input is the [correlation estimate](../notes/correlation.md) with [one placement shared across branches](cuts.md). The optimization over placements, the projection argument and the regression application below are deductions in this guide. The geometric calculation uses the [shared-label theorem](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2418) in finite-dimensional Euclidean flats. The projection proof is independent of that theorem.

## A bilinear layer with a fixed output order

Let $q\ge 2$ be an integer. Let $x,y$ be independent real vectors with $\mathbb E xx^\top=\mathbb E yy^\top=I_q$. The desired output is $y x^\top$. Allow a scalar interaction with a learned template, together with a product of separate linear maps in the opposite order,

$$
F(x,y)=(x^\top M y)N + (C^\top x)(D^\top y)^\top .
$$

All four matrices are arbitrary $q\times q$ matrices. A free output transpose or swapping the inputs to the second term would solve the problem exactly. The question concerns the cost of **fixed wiring**.

The coefficients of the predictor and target are respectively

$$
X_{ijkl}=M_{ij}N_{kl}+C_{ik}D_{jl},\qquad
Y_{ijkl}=\delta_{il}\delta_{jk}.
$$

The products $x_i y_j$ form an orthonormal family. Consequently the squared population error is $\|X-Y\|_F^2$, and the target energy is $q^2$. Rescaling $X$ is allowed. The minimum relative error equals one minus the largest squared cosine between $X$ and $Y$.

| Information used | Best squared-overlap ceiling |
|---|---:|
| One cut, optimized over all bipartitions | $1$ |
| Euclidean wire budgets, optimized over all dimensions | $\min(1,2q^{1-\sqrt 2})$ |
| Exact optimization over $M,N,C,D$ | $4/q^2$ |

At $q=16$ the geometric ceiling is about $0.634$. Exactly $1/64$ of the energy is attainable. The remaining $63/64$ is irreducible in this architecture. At $q=2$ the two branches recover the target perfectly. The tensor proof below works over the real or complex field with the Frobenius inner product.

## What an individual cut misses

Each matrix factor is the image of one dimension-$q$ wire under local maps. Let $A,B,D_0$ be the total distances of the three matchings under a placement of the four sites. Write $d_{ij}=\|z_i-z_j\|$ and $W$ for the normalized mean width of the whole set.

$$
A=d_{12}+d_{34},\qquad B=d_{13}+d_{24},\qquad D_0=d_{14}+d_{23}.
$$

The two branch budgets are $A\log_2 q$ and $B\log_2 q$. The target value is $D_0\log_2 q$. From the [direct sum calculation](branch-sums.md) the squared cosine is bounded above by the following quantity, clipped at one,

$$
U=q^{(A-D_0)/W}+q^{(B-D_0)/W},\qquad W>0.
$$

Here is the entire cut calculation. Counts give crossing wires. The singleton row represents all four choices.

| Cut | $A$ | $B$ | $D_0$ | $U$ |
|---|---:|---:|---:|---:|
| Singleton | 1 | 1 | 1 | $2$ |
| $12\mid34$ | 0 | 2 | 2 | $1+q^{-2}$ |
| $13\mid24$ | 2 | 0 | 2 | $1+q^{-2}$ |
| $14\mid23$ | 2 | 2 | 0 | $2q^2$ |

Allowing arbitrary probabilities on these rows and averaging the exponents would give $2/q$. Indeed the sum of the two exponents is always at least $-2$, and equal weights on the middle two rows attain equality with both exponents $-1$. But this mixture would require $d_{14}=d_{23}=1$ and all other distances $1/2$. Sites 2 and 3, both forced to be midpoints of the first diagonal, would have to coincide, contradicting the unit length of the other diagonal. **The unrestricted averaging rule for triangles cannot be used here.** Its value is a relaxation of the optimization problem. Its validity as a ceiling does not follow from this argument.

## No ambient dimension improves on a rectangle

For a placement in any Euclidean space define the half-diagonal vectors

$$
u=(z_1-z_4)/2,\quad v=(z_2-z_3)/2,\quad
a=\|u+v\|,\quad c=\|u-v\|.
$$

Exchange sites 2 and 3 if necessary so that $a\ge c$. The two side totals are at least $2a$ and $2c$ in corresponding order by the triangle inequality on the paired differences. Also,

$$
2a\le D_0=2(\|u\|+\|v\|)\le 2\sqrt{a^2+c^2}.
$$

The last step is Cauchy–Schwarz and the parallelogram identity. For any projection direction $g$ the projected range dominates the longer of the two projected diagonals,

$$
2\max(|\langle g,u\rangle|,|\langle g,v\rangle|)
=|\langle g,u+v\rangle|+|\langle g,u-v\rangle|.
$$

Take a standard Gaussian $g$. The [segment normalization](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L25-L58) multiplies expected range by $\sqrt{\pi/2}$. Hence $W\ge a+c$.

These bounds hold simultaneously with equality on a rectangle with side lengths $a,c$ and diagonal pairing $14,23$. Replacing the placement by this rectangle can only decrease each exponent. For example, if $B\ge2a$,

$$
\frac{B-D_0}{W}\ge\frac{2a-D_0}{W}
\ge\frac{2a-D_0}{a+c}\ge\frac{2a-2\sqrt{a^2+c^2}}{a+c}.
$$

The intermediate numerator is nonpositive. This is the sign needed when decreasing the denominator. If $a+c=0$, both target edges collapse and $U\ge2$.

### Why the square is optimal whenever the ceiling is informative

Put $t=(a-c)/(a+c)$ and $s=\ln q$. On the rectangle the sum is

$$
F(t)=2\exp\!\big(s(1-\sqrt{2(1+t^2)})\big)\cosh(st),\qquad 0\le t\le1 .
$$

On the open interval the sign of its derivative is the sign of $s-h(t)/t$, where

$$
h(t)=\operatorname{atanh}\!\left(\frac{\sqrt 2\,t}{\sqrt{1+t^2}}\right),
\qquad h'(t)=\frac{\sqrt 2}{(1-t^2)\sqrt{1+t^2}}.
$$

The derivative of $h$ is increasing and $h(0)=0$. Thus $h(t)/t$ increases. An interior turning point can only be a maximum. The endpoint values are $2q^{1-\sqrt2}$ and $1+q^{-2}$. Clipping at one proves the middle row of the table. The second endpoint is a limit if distinct sites are required.

## Exact overlap from the angle between two subspaces

Here the proof changes what we optimize. Fix $M,C$ and vary the other two matrices. On the first three sites define

$$
P=M_{12}\otimes H_3,\qquad Q=C_{13}\otimes H_2,\qquad L=P+Q,
\quad H_i=\mathbb F^q.
$$

The allowed four-site tensors now form $L\otimes H_4$. Assume $M,C$ have unit Frobenius norm, absorbing their scales in the free factors. A missing branch can only decrease the optimum. Contract the second and third sites by the map $(Tz)_i=\sum_j z_{ijj}$. The columns of $Y$ indexed by $l$ are $T^* e_l$. With $\Pi_L$ the orthogonal projector,

$$
\|(\Pi_L\otimes I)Y\|_F^2
=\sum_l\|\Pi_L T^*e_l\|^2
=\|T\Pi_L\|_{\mathrm{HS}}^2 .
$$

We need to bound the energy on the right **even when the two branches nearly cancel**.

**Individual contributions.** Contracting the orthonormal basis $M_{12}\otimes e_k$ of $P$ gives the columns of $M$. Thus $\|T\Pi_P\|_{\mathrm{HS}}^2=1$, and the same calculation gives one for $Q$.

**Overlap between the spaces.** The cross Gram matrix of their two bases has entries $G_{kj}=\sum_i\overline{M_{ij}}C_{ik}$. Its singular values $\sigma_r$ are the principal cosines. Their sum is constrained before any choice of the remaining factors,

$$
\sum_r \sigma_r=\|(M^* C)^\top\|_*
\le \|M\|_F\|C\|_F=1 .
$$

For the inequality, pair $M^* C$ with a unitary maximizing its trace pairing and apply Cauchy–Schwarz to the two factors.

**Correction for double counting.** The singular vectors give orthonormal bases $p_r$ and $v_r$ in the two spaces with $\langle p_r,v_j\rangle=\sigma_r\delta_{rj}$. For $\sigma_r<1$ the normalized sum and difference $w_r^\pm=(p_r\pm v_r)/\sqrt{2(1\pm\sigma_r)}$ have eigenvalues $1\pm\sigma_r$ under $\Pi_P+\Pi_Q$. Both eigenvalues under $\Pi_L$ are one. The correction in the contracted energy is precisely

$$
\sigma_r\big(\|Tw_r^-\|^2-\|Tw_r^+\|^2\big).
$$

If $\sigma_r=1$ there is just one common vector and its correction is nonpositive. Every unit $z\in L$ satisfies $\|Tz\|^2\le2$. Indeed each slice at fixed $i$ is a sum of two rank-one matrices on sites two and three. Its trace has magnitude at most its nuclear norm, at most $\sqrt 2$ times its Frobenius norm. Sum the squared inequalities over $i$.

It follows that

$$
\|T\Pi_L\|_{\mathrm{HS}}^2\le 1+1+2\sum_r\sigma_r\le4 .
$$

This calculation uses the singular values of the cross Gram matrix and a rank bound on each slice. The geometric wire estimate retained neither constraint on the relative positions of the branch spaces.

## Equality and the cost of changing the wiring

Let $J$ be identity on the first two coordinates and zero elsewhere. Set $E_{12}=1$, $E_{21}=-1$, and all other entries of $E$ to zero. The two-dimensional determinant identity gives

$$
J_{ik}J_{jl}-E_{ij}E_{kl}=J_{il}J_{jk}.
$$

Take $C=D=J$, $M=-E$ and $N=E$. The output agrees with the target on exactly four nonzero coefficients and vanishes elsewhere. Its squared cosine is $4/q^2$. Together with projection this proves

$$
\boxed{\displaystyle\min_F
\frac{\mathbb E\|F(x,y)-yx^\top\|_F^2}{\mathbb E\|yx^\top\|_F^2}
=1-\frac4{q^2}.}
$$

The [rational solver](../compute/pairings.cpp) optimizes the two free matrices for arbitrary supplied first factors, including singular intersections. [Run the examples](../compute/README.md#exact-projection-for-two-pairings) to compare the equality construction with nearly coincident subspaces.

A useful extension is immediate. Allow a separate square-integrable function of $x$ or $y$ at each **input** terminal in each branch. Project the output onto the span of $x_i y_j$. Independence makes that projection act locally, as in [the two-stream argument](learning.md). The projected coefficients still have the two allowed factorizations, and the orthogonal remainder only adds error. The same optimum holds. A joint encoder with access to both inputs before the constrained interaction lies outside this model.

---

[All chapters](../README.md#reading-order) · [← 21 · Cuts and mixtures](cuts.md) · [33 · Rank and simultaneous accuracy](matrix-precision.md) →
