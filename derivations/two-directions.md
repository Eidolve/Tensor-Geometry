# Two omitted directions and a varying rational block

**Repository derivation** · [Overview](README.md)

With one omitted direction a scalar fixes the denominator. With two, the discrete datum is a whole tensor. When the retained and omitted dimensions agree, one can attain the real variational bound even if the fixed retained tensor admits no rational maps to that datum.

## The variational bounds

Use the [assumptions and notation for $T,p,G_i$](retained-block.md#statement), take $s\ge3$, $r_i\ge2$, and adjoin **two** new coordinates to every mode. The target is $Y=\Delta_2+T$ with $\Delta_2$ supported entirely on the new coordinates. Impose the same mode rank bounds $r_i$, common denominator at most $Q$ and agreement modulo $p$. Write $E_2(Q)$ for the minimum squared error. The best real squared error under the mode bounds is two by the singular-value gap.

Let $U_i$ have size $2\times r_i$ and let $T[U]$ apply all $U_i$. For $K=\mathbb R,\mathbb Q$ define

$$
 C_K=\inf_{U_i\in K^{2\times r_i}}\ \sum_i\operatorname{tr}(U_iG_iU_i^\top)
 \quad\text{subject to}\quad
 T[U]=Z,\quad Z\text{ integral},\quad Z\equiv a\Delta_2\bmod p,\quad p\nmid a.
$$

The scalar $a$ can be any residue unit. Set the infimum of an empty set equal to infinity. Then

$$
 C_{\mathbb R}\le\liminf_{Q\to\infty}Q^{2/s}(E_2(Q)-2)
 \le\limsup_{Q\to\infty}Q^{2/s}(E_2(Q)-2)\le C_{\mathbb Q}.
$$

**Lower bound.** Consider any sequence with bounded scaled excess. As in the [one-direction proof](retained-block.md#lower-bound), the retained block $A$ tends to $T$, and the new rows are linear combinations of the old ones via matrices $V_i$. The squared norms of blocks with just one new position sum to $\sum_i\|V_i A_{(i)}\|_F^2$. The row singular values are bounded below, so $V_i\to0$. Put $t=\max_i\|V_i\|_F$. The sum is at least a fixed positive multiple of $t^2$. The inner product of the fully new block $A[V]$ with $\Delta_2$ is $O(t^s)$. All other contributions to the excess are nonnegative. Thus $t=O(Q^{-1/s})$.

For the least denominator $q\le Q$, the integer numerator $Z=q A[V]$ is bounded. The congruence forces $p\nmid q$ and $Z\equiv q\Delta_2\bmod p$. Pass to a subsequence giving the lower limit where $Z$ is constant and $q^{1/s}V_i$ converge. Their limits $U_i$ take $T$ to $Z$. The fully new cross term tends to zero after scaling by $Q^{2/s}$. Scaling the single-new-position terms by the smaller $q^{2/s}$ now gives the asserted lower bound.

**Rational upper bound.** For a rational feasible tuple choose a fixed positive integer $b\equiv a\bmod p$ and put $q=b+h^s$. Adjoin rows $U_i/h$ to the identity maps in each mode and apply the maps to $(1-b/q)T$. In $qD$ the fully new block is $Z$. Every other block with $k$ new positions is $h^{s-k}$ times a fixed rational partial contraction. Take $h$ through multiples of $p$ times a common denominator of these finitely many contractions. Each such block is integral and divisible by $p$. The result is feasible. The retained block differs by $O(h^{-s})$ and the squared errors of blocks with just one new position supply the entire leading constant. Consecutive $q$ have ratio tending to one. Taking an infimum proves the upper bound.

## Equality with the real bound for square maps

Assume all $r_i=2$. Then the limit equals $C_{\mathbb R}$, including the infinite case. Indeed, take any feasible **real** tuple. Each mode of $Z$ has rank two modulo $p$, so all $U_i$ are invertible over the reals. Write $W_i=U_i^{-1}$. Thus $T=Z[W]$.

Fix $\varepsilon>0$. There are positive integers $h$ with bounded gaps for which every $h W_i$ is within $\varepsilon$ entrywise of a matrix $B_i$ with entries in $p\mathbb Z$. To see this, put the entries of all $W_i$ into one vector $w$ modulo $p\mathbb Z^N$. The closure of its integer multiples is compact. A finite set of multiples $j w$ covers that closure by $\varepsilon$-balls. For every integer $n$ one such $j$ gives $(n-j)w$ within $\varepsilon$ of zero. The finite range of possible offsets gives the bounded gaps.

Take $q=h^s+b_h$ where $0\le b_h<p$ and $q\equiv a\bmod p$. Use the following numerator, stacking the retained rows above the new rows in each mode,

$$
 qD=Z\left[\binom{B_1}{I_2},\ldots,\binom{B_s}{I_2}\right].
$$

It is integral, has the required congruence after division by $q$, and has mode ranks at most two. The bounded gaps let us choose $h$ with $q\le Q$ and $h/Q^{1/s}\to1$ for fixed $\varepsilon$. The retained block is $T+O(\varepsilon/h)+O(h^{-s})$. A block with one new position, multiplied by $h$, converges to $T$ contracted at that mode by $U_i$. Blocks with $k\ge2$ new positions are $O(h^{-k})$. After subtracting two, the fully new cross term is $O(h^{-s})$. Hence the upper limit is at most the objective for $U$ plus $O(\varepsilon^2)$, with a constant uniform for $0<\varepsilon\le1$. Let $\varepsilon$ decrease and take the infimum over feasible tuples.

## An example with no rational tuple

Use the [non-diagonal binary example](retained-block.md#a-non-diagonal-example-with-irrational-maximizing-directions) at $p=2$. In the following decomposition each pair of vectors in a given mode is linearly independent,

$$
 T=\sum_{\eta=\pm1}
 (e_1+\eta\sqrt2\, e_2)\otimes(e_1+\eta\sqrt2\, e_2)
 \otimes(e_1+\eta e_2/\sqrt2).
$$

The inverse changes of basis give a real tuple for $Z=\Delta_2$. Over the rationals take the determinant of the two-slice pencil in the third mode. Here it is $8x^2-4y^2$ with discriminant $128$. Applying invertible matrices in the first two modes multiplies the quadratic by the product of their determinants. The third mode makes an invertible change of the two variables. Both operations change the discriminant by a nonzero rational square, as follows from the determinant of the symmetric matrix of the quadratic.

Every permitted $Z$ reduces to $\Delta_2$ modulo two. Its pencil reduces to $xy$, so its integral discriminant is odd. The exponent of two in $128$ is seven, which cannot become zero by multiplication by a rational square. Consequently $C_{\mathbb Q}=\infty$ while $C_{\mathbb R}<\infty$. The fixed-block rational parametrization fails, yet allowing the retained block to vary reaches the real bound.

## Computing one feasible sequence

Let $W_i$ have the two columns displayed in the decomposition of $T$. Then $U_i=W_i^{-1}$ give the objective $9+9+18=36$ from the row Gram matrices. This supplies one upper bound on $C_{\mathbb R}$. It need not minimize the objective.

Start with $(a,b)=(1,1)$ and repeat $(a,b)\mapsto(a+2b,a+b)$. This negates $a^2-2b^2$, so $a-\sqrt2 b=O(1/b)$. With $h=4b$ and $q=1+h^3$, take the first row of each $B_i$ to be $(h,h)$. The second rows are $(4a,-4a)$ at the first two sites and $(2a,-2a)$ at the third. These rows are even and approximate $hW_i$ with error $O(1/h)$. The graph construction gives two odd entries of the numerator, both on the new diagonal. At eleven recurrence steps the [exact calculation](../compute/README.md#two-omitted-directions) gives scaled excess approximately $35.99992846$. The limit 36 refers to this tuple only.

---

[All chapters](../README.md#reading-order) · [← D5 · One omitted direction](retained-block.md)
