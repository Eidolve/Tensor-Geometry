# From the order of a zero to a named point

Suppose a stationary eigenspace has dimension two. Even an exact spectral decomposition leaves every rotation of an orthonormal basis possible. A dimension, a point, its norm and the phase of a leading coefficient require successively more information.

## Two inequalities for the dimension

For a geometric representation of weight $-1$, let $m$ be the central order at zero and $h$ the Bloch–Kato dimension. [XI](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XI/paper.tex#L219-L232) proves $h\le m$. For an extension of the unit, write Frobenius in a splitting as $z\mapsto Az+c$. Its fixed-point equation is $(1-A)z=c$. Changing the lift changes $c$ by a coboundary. Comparing the two copies on a graph cancels the common translation. This makes the extension accessible to a section count, although taking traces erases it.

[XII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XII/paper.tex#L209-L216) supplies the other inequality in the semisimple case. The [reduction](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XII/paper.tex#L721-L728) compares one system of equations in two realizations. Stationary forms give independent solutions after quotienting by lifts at infinity. At the coefficient prime the dimension available is bounded by the Selmer classes. Using two unrelated matrices of the right ranks would lose the argument.

For mixed $X$ use $X^!=X^\vee(1)$, and synchronize the omitted local factors with relaxed local conditions. The [statement in XIII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.tex#L251-L258) is

$$
 \operatorname{ord}_{s=0}L^S(X^!,s)=
 \dim_E H^1_{g,S}(F,X)-\dim_E X^{\Gamma_F}.
$$

The invariant term can produce a negative order. For a check, take the trivial line over $\mathbb Q$ with no finite omissions. Its Tate dual gives $\zeta(s+1)$ in the indicated convention, with a pole at zero. Dropping the subtraction could never reproduce that sign.

## Fixing the norm of the comparison

[XIV](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIV/paper.tex#L247-L268) identifies a rationally realized class with a stationary harmonic form. The comparison commutes with restriction, induction and trace. Its cup product, ordered as in the paper, has degree $i h_F(x,y)$ with field-summed height. For points on a polarized abelian variety the [absolute convention](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIV/paper.tex#L168-L191) is

$$
 \langle u_P,u_Q\rangle_L
 =\widehat h_L(P+Q)-\widehat h_L(P)-\widehat h_L(Q).
$$

In particular the diagonal is $2\widehat h_L(P)$. Multiplying every class map by two preserves linearity and quadruples the diagonal. The real line isolated by the [normalization theorem](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIV/paper.tex#L791-L809) therefore needs one nonzero height. This leaves one common sign.

One can check the calibration without evaluating an infinite product. For $E:y^2=x^3-25x$ and $P=(25/4,75/8)$ the tangent slope is $59/12$, so $x(2P)=(59/12)^2-2(25/4)=1681/144$. [Corollary 40.4](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIV/paper.tex#L17403-L17411) controls the later doublings. Adding $(0,0)$ instead gives $(-4,6)$. Both points give the same rational form because their difference is torsion. Their [integral lifts at two](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIV/paper.tex#L24907-L24932) distinguish them.

## Who supplies the numerical BSD equality?

Let $n=[F:\mathbb Q]$, $g=\dim A$, $r=\operatorname{rank} A(F)$. Center time at $s=1$. Removing $r$ stationary factors $(s-1)/(2\pi)$ contributes $(2\pi)^r$. [XV, Proposition 2.2](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.tex#L654-L665) gives the regularized determinant on the orthogonal complement,

$$
D_A^*(0)=(2\pi)^{r-ng}\frac{L^{(r)}(A/F,1)}{r!}.
$$

[Theorem 3.3](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.tex#L1143-L1156) computes the arithmetic volume ratio with the same factor $(2\pi)^{r-ng}$, now multiplying the period, regulator, Tate–Shafarevich order and Tamagawa factors divided by the two torsion orders. [The proof of Theorem 4.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.tex#L1335-L1358) **invokes the numerical BSD equality** from [family 387](leading-term.md) to identify the results. Under the order and finiteness assumptions it also gives the converse. Counting these two descriptions as independent proofs of the equality would be circular.

[Artin orientations in XV.A](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.A/paper.tex#L259-L271) and [individual terms in XV.B](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.B/paper.tex#L257-L271) retain data that cancel when complex conjugate factors are multiplied. For the [Gaussian example](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.B/paper.tex#L185-L205), derivatives $c$ and $\bar c$ contribute $|c|^2$. Replacing $c$ by $e^{i\theta}c$ leaves that product fixed. The signed calculation recovers the two phases $\pm\pi/16$. Compare [the older twist calculation](twists.md), where the ambiguity concerned orders.

## A movable zero can keep the same spectrum

[XVIII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVIII/paper.tex#L219-L239) varies the good factors for a non-CM elliptic curve over $\mathbb Q$ of positive rank. On a three-dimensional height space a real skew operator has a stationary axis and two conjugate directions. For a vector making angle $\theta$ with the axis the fractions are $\cos^2\theta,\sin^2\theta/2,\sin^2\theta/2$. Rotating the axis changes the fractions while preserving all three frequencies. In rank two the fractions are always equal. The [individual separation result](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVIII/paper.tex#L5521-L5547) needs the chosen deformation and exact data. The [deformed functions](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVIII/paper.tex#L2836-L2840) for small nonzero parameter leave the original cuspidal class.

---

[All chapters](../README.md#reading-order) · [← 35 · A common Hecke eigenfunction](cuspidal.md) · [37 · Which extensions come from cycles?](cycles.md) →
