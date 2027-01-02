# Bounded denominators and mode ranks

**Repository derivation** · [Overview](README.md)

This calculation uses elementary rank-one algebra and the uniqueness of the best matrix rank-one approximation in the presence of a singular-value gap. It needs no assertion from the arithmetic tensor curve. The motivating example is the [incompatible pair of local minimizers](weighted-labels.md).

## Problem and result

Fix a prime $p$, an integer $s\ge2$, and the tensor
$Y=e_1^{\otimes s}+p e_2^{\otimes s}$.
Write $\operatorname{den}(D)$ for the least positive integer $q$ for which $qD$ has integral entries. This is a common denominator in the displayed basis. It is distinct from projective height. Define

$$
 E_s(Q)=\min_D\|Y-D\|_F^2,\qquad
 \operatorname{rank}_{\mathbb Q}D\le1,\quad
 \operatorname{den}(D)\le Q,\quad \|Y-D\|_p\le p^{-1},
$$

with the maximum entry norm at $p$ and $Q\ge1$. A minimum exists. The first summand is feasible. Within its error ball finitely many integral numerators occur for each allowed denominator.

Then $E_s(1)=p^2$, while

$$
 \lim_{Q\to\infty}Q^{2/s}(E_s(Q)-1)=
 \begin{cases}
  2(p-1),&s=2,\\
  s\,p^{2-2/s},&s>2.
 \end{cases}
$$

For every finite $Q$ the constrained optimum is strictly above one. The real minimum without the congruence is $1$, attained only by $p e_2^{\otimes s}$. This follows by flattening the first mode against the others. The two positive singular values are $p$ and $1$. That minimizer violates the finite constraint. For $Q=1$ every entry of the difference is a multiple of $p$, so the best nonzero error is at least $p$ in norm and is attained.

## Construction

For $m\ge1$ put $q_m=1+p^{s-1}m^s$ and

$$
 D_m=q_m^{-1}(e_1+pm e_2)^{\otimes s}.
$$

The first entry is $1/q_m$, which proves that the denominator is exactly $q_m$. It is congruent to one modulo $p$, and every other entry vanishes modulo $p$. The last entry is $p(1-1/q_m)$. Subtraction and the binomial theorem give the exact excess

$$
 \|Y-D_m\|_F^2-1
 =-\frac2{q_m}+\frac{1+p^2}{q_m^2}
 +\sum_{j=1}^{s-1}\binom{s}{j}\frac{(pm)^{2j}}{q_m^2}.
$$

Here $j$ counts second coordinates. After multiplication by $q_m^{2/s}$ only $j=s-1$ survives in the sum, giving $s p^{2-2/s}$. The negative linear term survives only at $s=2$. Taking the largest $m$ with $q_m\le Q$ gives the same limit for the upper bound since $q_{m+1}/q_m\to1$.

## Why unequal factors cannot improve the leading constant

Choose minimizers $D$ as $Q$ increases. The construction forces their real squared errors to approach one. The real rank-at-most-one set is closed, since all mode flattenings have rank at most one. Boundedness and uniqueness of the limiting real minimizer give

$$
 x=D_{1,\ldots,1}\longrightarrow0,\qquad
 a=D_{2,\ldots,2}\longrightarrow p.
$$

The finite constraint forces $x\ne0$ and hence $|x|\ge1/Q$. Let $b_i$ be the entry with a single first coordinate at position $i$ and all other coordinates second. For any simple tensor, multiplying these $s$ entries gives $x a^{s-1}$, even when the factors differ. Thus

$$
 \|Y-D\|_F^2-1
 \ge -2|x|+\sum_i b_i^2
 \ge \left(s |a|^{2-2/s}-2|x|^{1-2/s}\right)|x|^{2/s}.
$$

The coefficient tends to the positive constant in the result. Using the denominator bound proves the lower limit. At order two dropping the term $-2|x|$ would change the answer.

## A finite check

For $s=3$, $p=2$, $m=1$, the common denominator is five. The entries grouped by the number of second coordinates are $1/5,2/5,4/5,8/5$ with multiplicities $1,3,3,1$. The squared error is $80/25=3.2$. This is the error of the explicit construction. The asymptotic argument alone does not prove optimality at $Q=5$.

## Any fixed number of retained directions

The same leading term holds for each fixed $r\ge1$. Relabel the discarded coordinate by zero, work in dimension $r+1$ at every site and set

$$
 Y=e_0^{\otimes s}+T_*,\qquad T_*=p\sum_{j=1}^r e_j^{\otimes s}.
$$

Replace the rank bound by $r$. In fact the answer has the same leading term if only the ranks of the $s$ individual mode flattenings are at most $r$. Keep directions $2$ through $r$ exactly and apply the preceding construction to directions zero and one. This proves the upper bound even with the stronger tensor rank constraint. For the lower bound work with the weaker flattening constraint.

**The retained coordinates determine the other rows.** As before, the best real rank-$r$ matrix approximation in the first flattening is unique by the gap from $p$ to $1$. Thus minimizers converge to $T_*$. The set with bounded mode ranks is closed, and the denominator argument gives existence even for the original rational rank constraint. Let $T$ be the subtensor on indices $1,\ldots,r$ only. Each mode flattening $T_{(i)}$ has least singular value $p+o(1)$. Its $r$ rows are independent for large $Q$. The corresponding full rows of $D$ are therefore independent as well. Since each full mode rank is at most $r$, its row zero is a linear combination of the other rows with some vector of coefficients $v_i\in\mathbb R^r$.

**The entries with one zero cannot all be small.** Denote the block with just one zero, at site $i$, by $B_i$. It is a contraction of $T$ by $v_i$ and satisfies $\|B_i\|_F\ge(p-o(1))\|v_i\|_2$. Applying the row identities successively at every site gives $x=D_{0,\ldots,0}=T(v_1,\ldots,v_s)$. For $s\ge2$, Hölder's inequality gives
$|\sum_j\prod_i(v_i)_j|\le\prod_i\|v_i\|_s\le\prod_i\|v_i\|_2$.
The contribution of $T-T_*$ is at most $\|T-T_*\|_F\prod_i\|v_i\|_2$. Consequently

$$
 |x|\le (p+o(1))\prod_i\|v_i\|_2,\qquad
 \sum_i\|B_i\|_F^2\ge (s p^{2-2/s}+o(1))|x|^{2/s}.
$$

The blocks are disjoint and the target vanishes on all of them. Adding the contribution $-2x+x^2$ from the all-zero entry and using $|x|\ge 1/Q$ gives the preceding lower limit, including the correction $-2$ for $s=2$. The construction attains it. At $Q=1$ exact equality still requires mode rank $r+1$ and omitting one $p$ term gives squared error $p^2$.

The proof uses full mode rank and a singular-value gap of the retained block. It establishes a result for this diagonal family. It supplies no lower bound for arbitrary tensors under a single logarithmic spectral constraint.

---

[All chapters](../README.md#reading-order) · [← 41 · Shared labels of unequal weight](weighted-labels.md) · [D5 · One omitted direction](retained-block.md) →
