# One omitted direction and an arbitrary retained block

**Repository derivation** · [Overview](README.md)

The [diagonal calculation](denominators.md) uses only one omitted coordinate per mode. The other coordinates can interact. The optimum is then determined by a multilinear form normalized by the row Gram matrices of its mode flattenings. This proof is independent of the preprints.

## Statement

Take $s\ge 2$, a prime $p$ and a nonzero rational tensor $T$ of format $r_1\times\cdots\times r_s$. Assume the following.

- Every mode flattening $T_{(i)}$ has full row rank and least singular value strictly greater than one.
- Every entry belongs to $p\mathbb Z_{(p)}$, where $\mathbb Z_{(p)}$ consists of rationals whose reduced denominators are prime to $p$.

Adjoin coordinate zero in each mode and set $Y=e_0^{\otimes s}+T$. Minimize $\|D-Y\|_F^2$ over rational arrays with common denominator at most $Q$, entrywise congruence $D\equiv Y\bmod p$ in $\mathbb Z_{(p)}$, and mode ranks at most $r_i$. Denote the minimum by $E(Q)$. Define

$$
 G_i=T_{(i)}T_{(i)}^\top,\qquad
 L=\max_{v_i^\top G_i v_i=1\ \forall i}|T(v_1,\ldots,v_s)|.
$$

Each $G_i$ is positive definite. Compactness and a nonzero entry give $0<L<\infty$. Then

$$
 \lim_{Q\to\infty}Q^{2/s}\big(E(Q)-1\big)
 =sL^{-2/s}-2\mathbf 1_{\{s=2\}}.
$$

For $s=2$ the two full row ranks force a square invertible matrix. Its singular value decomposition gives $L=1/\sigma_{\min}(T)$. For the diagonal block $p\sum_{j=1}^r e_j^{\otimes s}$, Hölder gives $L=p^{1-s}$ with equality on a coordinate axis. Both recover the previous constants. Here the general assertion concerns mode ranks. A tensor rank constraint may exclude the retained block itself.

## Constructing one denominator for all partial contractions

Write $T=B/d$ with $B$ integral, $p\mid B$ entrywise and $p\nmid d$. Choose any integral vectors $u_i$ such that $c=B(u_1,\ldots,u_s)>0$, reversing one sign if necessary. Keep them fixed for now. For $m\ge1$ put

$$
 q=1+d c^{s-1}m^s,\qquad
 J_i z=z+\frac{u_i^\top z}{cm}\,e_0,\qquad
 D=(1-1/q)(J_1\otimes\cdots\otimes J_s)T .
$$

Local maps preserve the upper bounds on mode ranks. For a set $A$ of $k$ zero coordinates write $B[u_A]$ for contraction at those positions only. The corresponding block of $qD$ is

$$
 (qD)_A=c^{s-1-k}m^{s-k}B[u_A]\quad (k<s),\qquad
 (qD)_{\{1,\ldots,s\}}=B(u_1,\ldots,u_s)/c=1.
$$

Thus the least common denominator is exactly $q$. Every block except the last is divisible by $p$, and $q\equiv1\bmod p$. This is the step that allows arbitrary rational directions with no extra multiplier in the all-zero entry.

The blocks are disjoint. The squared error minus one is

$$
 -2/q+(1+\|T\|_F^2)/q^2+
 (1-1/q)^2\sum_{0<|A|<s}\frac{\|T[u_A]\|_F^2}{(cm)^{2|A|}}.
$$

Only the single-zero blocks contribute at order $q^{-2/s}$ in the sum. The linear term matters for matrices. Taking the largest $m$ with $q\le Q$ is sufficient since consecutive denominators have ratio tending to one. Hence

$$
 \limsup_{Q\to\infty}Q^{2/s}(E(Q)-1)
 \le \frac{\sum_i u_i^\top G_i u_i}{|T(u_1,\ldots,u_s)|^{2/s}}-2\mathbf 1_{\{s=2\}}.
$$

Choose maximizing real directions of unit $G_i$-norm, with contraction $L$. Round a common large multiple of all their coordinates to integers. The quotient is unchanged by simultaneous scaling, so continuity makes it tend to $sL^{-2/s}$. First take the upper limit in $Q$ for each fixed tuple, then take the infimum over tuples. No uniform estimate on the growth of their denominators is needed.

## Lower bound

The array $e_0^{\otimes s}$ is feasible. For each allowed denominator only finitely many numerators have bounded error. Thus minimizers exist. In any mode the matrix of $Y$ has the retained singular values and an orthogonal last singular value one. Consequently the unique best real approximation under that one mode bound is $T$, with squared error one. The construction, boundedness and closedness of the mode constraints imply that minimizers converge to $T$.

Write $A$ for the retained block of a minimizer. For large $Q$ all its mode flattenings still have full row rank. As in the [row argument](denominators.md#any-fixed-number-of-retained-directions), every added row is a linear combination of the retained rows with coefficients $v_i$. Hence the all-zero entry is $x=A(v_1,\ldots,v_s)$, and the single-zero blocks have squared norms $b_i^2=v_i^\top A_{(i)}A_{(i)}^\top v_i$. Uniform comparison of these quadratic forms with $G_i$ gives

$$
 |x|\le (L+o(1))\prod_i b_i.
$$

Indeed $A-T$ contributes at most $\|A-T\|_F\prod_i\|v_i\|_2$, and the smallest eigenvalues of the row Gram matrices are bounded away from zero. By the arithmetic–geometric mean inequality,

$$
 E(Q)-1\ \ge\ -2|x|+\sum_i b_i^2
 \ \ge\ \big(s(L+o(1))^{-2/s}-2|x|^{1-2/s}\big)|x|^{2/s}.
$$

The congruence gives $x\ne0$, so $|x|\ge1/Q$. Also $x\to0$. The coefficient tends to a positive number, including at $s=2$ by the strict gap. This proves the matching lower bound.

## A non-diagonal example with irrational maximizing directions

For $p=2$ take $T=2(e_{111}+e_{122}+e_{212}+2e_{221})$. The diagonals of $G_1,G_2,G_3$ are $(8,20),(8,20),(20,8)$, respectively. The rows in each mode have disjoint supports. Set $v_i=G_i^{-1/2}x_i$. After factoring out $1/(8\sqrt5)$ the transformed coefficients in the displayed order are $1,1,1,4/5$.

For fixed unit $x_3$ the bilinear form in the first two vectors is a real symmetric matrix. Its norm is attained with $x_1=x_2$ up to sign, by the spectral theorem. Put $t=(x_1)_2^2$. Maximizing over the last vector gives the squared value, without the prefactor,

$$
 (1-t/5)^2+4t(1-t)=1+\tfrac{18}{5}t-\tfrac{99}{25}t^2 .
$$

The maximum is $20/11$ at $t=5/11$. Thus $L=1/(4\sqrt{11})$ and the limit is **$3\sqrt[3]{176}$**. A maximizing tuple before normalization is $(\sqrt3,1),(\sqrt3,1),(1,\sqrt3)$. The integral choice $(2,1),(2,1),(1,2)$ gives $c=28$, three squared norms of $52$, and an upper bound of $156/28^{2/3}$. It illustrates the construction at finite $Q$. The limiting equality uses the sequence of better directions.

[Exact calculation of the numerator and error](../compute/retained_block.py) · [How to reproduce it](../compute/README.md#one-omitted-direction)

---

[All chapters](../README.md#reading-order) · [← D4 · Bounded denominators and mode ranks](denominators.md) · [D6 · Two omitted directions](two-directions.md) →
