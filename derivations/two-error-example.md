# Twelve short wires, arbitrarily large carries

**Repository derivation** · [Overview](README.md)

Put twelve terminals on a regular dodecagon of side one. Each must receive the same 64-bit word. A proposed construction adds twelve tensors, each obtained by local linear maps on a network of weighted wire length at most 64. A wire of dimension $d$ between sites distance $a$ apart costs $a\log_2 d$. The networks can use different edges and intermediate points. Only their outputs have to agree in format.

Suppose the summed array $Z$ has entries in $\tfrac14\mathbb Z$. We allow arbitrary entrywise changes by multiples of $2^{126}$ before measuring the relative Frobenius error against the target. **Even with these changes the relative error must exceed $1/22$.** Every cut taken separately admits enough rank. The obstruction concerns how many different short constructions can serve the cuts collectively.

This example extends the [three-site comparison in Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L304-L335). The numbers and the cycle argument below are worked out here.

## Why no single flattening forces the result

Write $q=2^{64}$ and index the basis at every site by $0,\ldots,q-1$. Put

$$
Y=\sum_{j=0}^{q-1}e_j^{\otimes12},
\qquad
U=\sum_{\{a,b\}\in E(C_{12})}\sum_{j=1}^{q-1}
e_j^{(a)}\otimes e_j^{(b)}\otimes
\bigotimes_{c\notin\{a,b\}} e_0^{(c)} .
$$

Each edge summand of $U$ costs $\log_2(q-1)<64$. On a nontrivial cut $A\mid B$, the flattening of $Y$ has rank $q$. To compute the rank of $U$, group the rows and columns by the number of nonzero symbols.

- With one nonzero on each side the block is the crossing adjacency matrix $M_{AB}$ tensored with $I_{q-1}$.
- Two nonzeros on $A$ leave the zero word on $B$. This block has rank one if $A$ contains an edge, zero otherwise. The reversed block works the same way.

These blocks occupy disjoint row sets and disjoint column sets. Thus

$$
r_U(A)=(q-1)\operatorname{rank}M_{AB}
+\mathbf1_{E(A)\ne\varnothing}+\mathbf1_{E(B)\ne\varnothing}.
$$

Every cut crosses an edge. If either side contains an edge we already have $r_U(A)\ge q$. Otherwise the cut alternates around the cycle. Two distinct vertices on one side have distinct two-element neighborhoods, so two rows are linearly independent and $r_U(A)\ge2(q-1)\ge q$. This argument works over any field. The candidate $U$ passes all the necessary rank comparisons simultaneously, including reduction modulo two for these integer arrays.

## A joint lower bound with two kinds of error

The half-perimeter of the twelve sites is $\Delta=6$, and the shared label has logarithmic value $w=6\log_2 q=384$. Write $\mathcal P$ for the supremum of ordinary functionals on the entire Euclidean plane. For a sum of $m$ networks of length at most $C$, the [direct-sum rule followed by folding the blocks](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L276-L303) gives

$$
\mathcal P(Z)\le C+6\log_2m .
$$

All terms may choose their own wiring. In the proposed construction this bound is $64+6\log_2 12<85.51$.

For **any** integer array $K$ put $G=2^{126}K$ and $L=Y-Z-G$. The relative error after this correction is $\epsilon=\|L\|_F/\sqrt q$. The [two-error theorem](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2064) uses $D=2,B=2,Q=126$ and hence

$$
\alpha=\log_2(1+3\epsilon),\qquad
\beta=\frac2{2+126}=\frac1{64},\qquad
\theta=1-\alpha-\beta.
$$

The circumradius is $R=1/(2\sin(\pi/12))$. A center that prepares an arbitrary array and sends out twelve $q$-dimensional legs contributes $12R\cdot64$. The excess over $w$ therefore obeys $K_L,K_G\le\chi=(12R-6)64$. No norm bound on $K$ enters this calculation. Using the base-two entropy $\mathsf h$ of a three-outcome distribution, obtain for $\theta>0$

$$
\mathcal P(Z)\ge
384-\frac{(\alpha+\beta)\chi+6\mathsf h(\theta,\alpha,\beta)}{\theta}.
$$

For $0\le\epsilon\le1/22$ the right side decreases as $\epsilon$ increases. Indeed $\theta>\alpha$ there, so the derivative of the entropy with respect to $\alpha$ is $\log_2(\theta/\alpha)>0$ in the interior. The numerator increases and the denominator decreases.

| Allowed relative error | Lower bound on the value, rounded down | Necessary largest length for twelve terms, rounded down |
|---|---:|---:|
| $1/128$ | 325.22 | 303.71 |
| $1/64$ | 283.10 | 261.59 |
| $1/32$ | 192.95 | 171.44 |
| $1/22$ | 102.99 | 81.48 |

Even the last bound exceeds 64. Equivalently, at relative error at most $1/128$, holding the largest length to 64 forces $\log_2 m\ge(325.22-64)/6>43.53$. This is a necessary count, with no claim that a construction exists at the bound.

The same conclusion applies to the smallest residual after entrywise rounding to the nearest allowed multiple. The proof allows the minimizing integers to depend on the complete array.

### Keeping the polygon fixed while increasing the word length

For $n$ bits replace $q$ by $2^n$ and put $C=n$. Keep the same fractional precision, modulus and error tolerance $1/128$. With $m_n$ terms the result is

$$
\liminf_{n\to\infty}\frac{\log_2 m_n}{n}
\ge \frac56-\frac{(\alpha+\beta)(12R-6)}{6\theta}
>0.68.
$$

Here $\alpha$ is evaluated at the tolerance. The entropy surcharge is constant and disappears upon division by $n$. The cut construction still uses exactly twelve terms for every $n\ge1$. Increasing the local alphabet makes the separation exponential even at fixed nonzero relative error and fixed congruence precision.

## What the divisible term permits

Here is an admissible array whose ordinary relative error diverges. Choose a set $J$ of $q/1024$ words, let $\mathbf u=\sum_{j=0}^{q-1}e_j$, and for positive integers $M$ set

$$
L=\tfrac14\sum_{j\in J}e_j^{\otimes12},\quad
G=2^{126}M\mathbf u^{\otimes12},\quad
Z=Y-L-G.
$$

Then $Z$ lies on the quarter grid and $\|L\|_F/\sqrt q=1/128$. Meanwhile $\|G\|_F/\sqrt q=2^{126}M q^{11/2}$. Ignoring divisibility and using only the norm of $Y-Z$ would put the example far outside the small-error range.

Here $G$ is simple and $L$ is a restricted diagonal. Both excess terms are zero. Keeping them separate in the theorem gives $\mathcal P(Z)\ge384-6\mathsf h(\theta,\alpha,\beta)/\theta>381.93$. Knowing the exact support gives a sharper calculation. A local invertible rescaling takes $Y-L$ to $Y$ since the diagonal weights are $1$ and $3/4$. Apply the sum rule in both directions to $Y-L=Z+G$ with $\mathcal P(G)=0$.

$$
6\log_2(q-1)\le\mathcal P(Z)\le6\log_2(q+1).
$$

The earlier table permits a dense correction of completely unknown rank and an error on arbitrary entries. The extra accuracy of this last estimate comes from knowing which part of the observed array produced the large carry.

[Return to the proof of the two-error inequality](../notes/arithmetic.md) · [Use the inequality in a field trace](../notes/transfer.md)

---

[All chapters](../README.md#reading-order) · [← D2 · The tripod optimization](tripod-optimization.md) · [16 · An elliptic period matrix](period-example.md) →
