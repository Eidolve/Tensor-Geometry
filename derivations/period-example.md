# Which relation survives when four periods become five coordinates?

**Repository derivation** · [Overview](README.md)

Take an elliptic curve $E$ over a number field with **no geometric complex multiplication**. Write $V=H^1(E)$, with an integral Betti basis $e_1,e_2$ and an algebraic de Rham basis $f_1,f_2$. The period matrix in the [conventions of the monodromy manuscript](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L139-L163) goes from de Rham to Betti coordinates.

$$
P=c_V^{-1}=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\qquad Pf_1=ae_1+ce_2,\qquad Pf_2=be_1+de_2.
$$

Now record a fifth measurement $\tau$, the comparison coefficient from $f_1\wedge f_2$ to $e_1\wedge e_2$. Functoriality gives $\tau=ad-bc$. How can one distinguish this forced equation from an accidental relation among the five numbers, especially if measurements of the arithmetic action are available only modulo a power of two?

The [period orbit theorem](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3210-L3225) and the [identification of the group for this curve](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L189-L212) are the inputs from the paper. The four matrices, finite-precision count and relation ideal below are a worked calculation. We can separate the exact dimension loss from the cost of finite precision before taking any limit.

## Turn a quadratic relation into one row

Use the system $U=(V\otimes V)\oplus\bigwedge^2 V$. It comes from tensor products, a quotient and a direct sum in the [allowed class of presentations](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L189-L198). Use the exterior quotient with $e_1\wedge e_2$ as integral generator. There is no division by two. Order the tensor coordinates $11,12,21,22$ and put the exterior coordinate last.

Let $\varepsilon=(0,1,0,0,1)$ be an integral Betti row. For algebraic coefficients $\alpha,\beta,\gamma$ define

$$
v=\left(\alpha f_1\otimes f_2+\beta f_2\otimes f_1,\ \gamma f_1\wedge f_2\right).
$$

Reading the $12$ coordinate after applying $P\otimes P$ gives $\alpha ad+\beta bc$. Thus

$$
\varepsilon c_U^{-1}v=\alpha ad+\beta bc+\gamma\tau.
$$

The [common-kernel argument](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3255-L3322) says that if this is zero then $c_U^{-1}v$ lies in the kernel of **every translate of the row**. The arithmetic action on $U$ applies the *same* $g$ to both tensor factors and its determinant to the exterior line. Allowing two unrelated matrices would destroy the very relation being tested.

For $g=\left(\begin{smallmatrix}p&q\\r&s\end{smallmatrix}\right)$ the translated row is

$$
R(g)=\varepsilon\left((g\otimes g)\oplus\det g\right)
=(pr,ps,qr,qs,ps-qr).
$$

Every row kills $z=(0,1,-1,0,-1)^{\mathsf T}$. The question now is whether the common kernel is any larger.

## Four translates, with the index kept visible

The open image assertion used in the [elliptic example](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L205-L212) allows us to work inside a principal congruence subgroup $g\equiv I\bmod 2^h$ of the dyadic image for some fixed $h\ge1$. We may first make the finite extension of the number field needed to define the tested algebraic column. The image then still has finite index. Choose $h$ afterwards and hold it fixed. The subgroup remains Zariski dense in the full group because its four entries range over an open dyadic box. Put $t=2^h$. Use the following matrices and rows.

| Matrix | $R(g)$ |
|---|---|
| $g_0=I$ | $(0,1,0,0,1)$ |
| $g_1=\left(\begin{smallmatrix}1&0\\t&1\end{smallmatrix}\right)$ | $(t,1,0,0,1)$ |
| $g_2=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$ | $(0,1,0,t,1)$ |
| $g_3=\left(\begin{smallmatrix}1&t\\t&1\end{smallmatrix}\right)$ | $(t,1,t^2,t,1-t^2)$ |

The last determinant is odd, so the last matrix is invertible over $\mathbb Z_2$. Subtract row zero from rows one and two. Replace row three by the original combination $R(g_3)-R(g_1)-R(g_2)+R(g_0)$. Applied to a column $x$, the four resulting readings are

$$
x_{12}+x_5,\qquad t x_{11},\qquad t x_{22},\qquad t^2(x_{21}-x_5).
$$

The final reading is a mixed difference. Varying just one off-diagonal entry at a time would leave $x_{21}-x_5$ invisible. Moreover, these four rows generate the row lattice of the whole principal subgroup. Indeed,

$$
R(g)x=ps(x_{12}+x_5)+pr\,x_{11}+qs\,x_{22}+qr(x_{21}-x_5),
$$

and both $q,r$ are multiples of $t$. In the coordinates $x_{12}+x_5,x_{11},x_{22},x_{21}-x_5,x_5$, an integral invertible change of variables, the nonzero elementary divisors are $1,t,t,t^2$. The common kernel in characteristic zero is exactly the line generated by $z$. The subgroup has already detected the full rational row span.

## How many digits did the measurements lose?

Modulo $2^m$, the last coordinate is free. A coordinate multiplied by $2^j$ contributes $\min(j,m)$ free bits in its kernel. Hence the kernel of these four measurements has

$$
\log_2|\ker R_m|
=m+2\min(h,m)+\min(2h,m).
$$

For example, at $h=2,m=12$ the five coordinates contain 60 bits. The four outputs recover $12+10+10+8=40$ independent bits. The remaining 20 consist of 12 from the true kernel and 8 from the finite index. This numerical example concerns the level-four subgroup. A given curve need only contain a sufficiently deep principal subgroup.

The excess $4h$ stays bounded as $m$ grows at fixed $h$. It is precisely the logarithm of the row lattice index in its saturation. The [general orbit estimate](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2730-L2750) and [elementary divisor calculation](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2806-L2825) replace this explicit computation when the arithmetic image varies. Their control of index is necessary because a large elementary divisor can look like a new free direction across a whole finite band.

Consider the alternative sign column $z'=(0,1,1,0,-1)^{\mathsf T}$. Its first three readings vanish. The fourth is $2t^2$, invisible through $2h+1$ binary digits. At $h=2$, modulo 32 the readings agree with those of $z$, while modulo 64 the fourth is 32. These are finite measurements of **Betti coefficient vectors**. No reduction of a complex period modulo 32 has been used.

## Where the arithmetic theorem enters

One row has a four-dimensional kernel. Even computing all translates of that row cannot, by linear algebra alone, turn vanishing of the original reading into vanishing of the rest. The [transport and quotient step](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3264-L3322) makes precisely that inference. In this example the quotient has dimension four. Write $A$ for the manuscript's bound on absolute weights and Hodge indices. If the tested line survived the quotient, assigning it active index $n$ would give

$$
8R-12A+2\eta_0n
\le \operatorname{size}Y_Q
\le \operatorname{size}X_Q
\le 8R+12A .
$$

Once $n>12A/\eta_0$ these are incompatible. The upper bound uses all four image estimates on a common subgroup. The [subdivision into digit intervals](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3024-L3066) allows a translated row to be transported back to the original row at the marking's resolution. A bounded index costs a vanishing fraction of a growing interval.

We can now pull the common kernel back through comparison. Its generator is the image, up to the nonzero factor $\det P$, of

$$
\left(f_1\otimes f_2-f_2\otimes f_1,\ -f_1\wedge f_2\right).
$$

Therefore the algebraic triples giving zero are exactly $(\alpha,\beta,\gamma)=u(1,-1,-1)$. The forced alternating relation survives. The symmetric alternative fails.

## All degrees at once

Let $F(A,B,C,D,T)$ over $\overline{\mathbb Q}$ vanish at $(a,b,c,d,\tau)$. Divide as a polynomial in $T$ by the monic polynomial $T-AD+BC$. The remainder $S(A,B,C,D)$ vanishes at $P$. By the [polynomial orbit step](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3318-L3332) it vanishes on $\mathrm{GL}_2(\mathbb C)P$, which is every invertible matrix. Since these form a dense open subset of matrix space, $S=0$. Thus the full relation ideal is

$$
\boxed{(T-AD+BC)}.
$$

This conclusion uses the full monodromy group. For a smaller group the orbit may fail to fill matrix space, and the density step would require a different calculation. The [general chapter](../notes/periods.md) follows the two parts separately through other applications, first transporting a row relation and then identifying how much of the target space its orbit covers.

---

[All chapters](../README.md#reading-order) · [← 12 · A twelve-terminal example](two-error-example.md) · [D3 · Sums of networks](branch-sums.md) →
