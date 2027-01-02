# From tensor restrictions to geodesics

How much can a family of legal local transformations tell us about distance? Start with a finite set of laboratories. Give each a vector space over a field $k$ and allow it to perform any linear map on all the indices it owns. A binary wire lets the laboratories at its ends share one bit. The logarithmic value of this wire defines a distance. Recovering a point halfway between two laboratories will require preserving the values of **every old tensor**, including tensors with arbitrarily many indices at the original laboratories.

These notes follow [OpenAI's Euclidean geometry manuscript](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L1-L58). Logs in this chapter are base two. The first half develops an algebraic converse. The second uses that converse to insert sites and move indices jointly. The [next chapter](rigidity.md) obtains the much stronger squared-distance law.

## What a restriction preserves

Write $X\le Y$ when $X=(\bigotimes_{j\in J} A_j)Y$ for local linear maps. Use a common finite party set $J$ of size at least two, inserting trivial factors as needed. Products group the old and new indices by party. A direct sum puts both tensors into separate blocks **at every party**. The integer $r$ in this semiring is the full diagonal $\Delta_J(r)=\sum_{a=1}^r\bigotimes_{j\in J} e_a$. This lets ranks be inequalities. The smallest $r$ with $T\le r$ is the tensor rank, and the largest $r$ with $r\le T$ is the subrank.

A [spectral point](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L8-L35) $F$ preserves zero, one, sums and products, is monotone under restriction and takes nonnegative real values. In particular $F(r)=r$. Every nonzero tensor yields one by selecting a nonzero coordinate, so $1\le F(T)\le R(T)$. The equations and inequalities defining the spectrum cut out a closed subset of a product of compact intervals. This compactness will supply uniform slack even when a comparison is initially only pointwise. A matrix flattening rank for any fixed nontrivial partition of $J$ gives one example.

Set $H=\log F$, with $H(0)=-\infty$. Putting a tensor in separate blocks before adding them shows why ordinary addition, which can involve cancellation, only gives an upper bound. For tensors of matching format,

$$
H(X\otimes Y)=H(X)+H(Y),\qquad
2^{H(X+Y)}\le 2^{H(X\oplus Y)}=2^{H(X)}+2^{H(Y)}.
$$

The same tensor can be **placed** differently by reassigning its indices to sites. The coefficient array remains fixed. Invertible local basis changes preserve the value since both directions are restrictions. A global change of coordinates that mixes distinct sites need not be local.

## Wires and the scale of a subset

For nonempty $S\subseteq J$ let $\Delta_S(q)$ share a single $q$-valued label among $S$, with trivial spaces elsewhere. Define $\delta(S)=H(\Delta_S(2))$ and $d(a,b)=\delta(\{a,b\})$. Tensor powers and truncation of alphabets give

$$
2^{\lfloor n\log q\rfloor}\le q^n<2^{\lfloor n\log q\rfloor+1}
\quad\Longrightarrow\quad
H(\Delta_S(q))=\delta(S)\log q .
$$

A wire $E_{ab}(q)=\Delta_{\{a,b\}}(q)$ moves an index by contraction. Joining two wires proves the triangle inequality. Local maps can discard all but two copies of a label. Conversely, equating all incident labels at each vertex of a connecting tree produces the shared label. Hence

$$
\operatorname{diam}(S)\le \delta(S)\le\sum_{ab\text{ in a connecting tree}}d(a,b).
$$

Auxiliary vertices are allowed. Two placements $x,y$ of the same nonzero tensor with index dimensions $q_i$ satisfy the [movement bound](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L36-L85)

$$
|H(T;x)-H(T;y)|\le \sum_i d(x_i,y_i)\log q_i.
$$

Moving both ways proves the absolute value bound. It permits identification of zero-distance sites and continuity under changes of placement at fixed format. There is no continuity assertion here for arbitrary perturbations of the coefficient array.

The restriction $G$ of $F$ to tensors on $S$ may fail additivity for the direct sum on $S$. The sites outside $S$ cannot see the branch. The fix is exact. If $e=\delta(S)>0$, the map $G^{1/e}$ is a spectral point on $S$. To see this, group the $n$ copies of $U\oplus_S V$ by the number $j$ of copies of $U$. Each group has value

$$
b_j=G(U)^jG(V)^{n-j}\binom nj^e.
$$

A projection retains any one group. Ordinary addition recovers the full power. Its value lies between $\max_j b_j$ and $(n+1)\max_j b_j$. The sum of $b_j^{1/e}$ is the binomial expansion of $(G(U)^{1/e}+G(V)^{1/e})^n$. Taking roots makes both polynomial factors disappear and yields additivity. If $e=0$, the rank bound forces $G=1$ on nonzero tensors.

This [subset normalization](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L87-L132) explains an important rule for lower bounds. Suppose $m$ networks have the same external legs on $S$ but use different auxiliary sites. Contract each network first. Then

$$
H\left(\sum_{i=1}^m T_i\right)\le
e\log\sum_{i=1}^m 2^{H(T_i)/e}
\le \max_i H(T_i)+e\log m .
$$

The sum contributes a term involving only the **output** width. The same spectral system must value every term. Different cut ranks, chosen separately to make each term look small, do not justify such a bound.

## The converse for strict inequalities

The [strict comparison lemma](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L167-L236) supplies a fixed integer $K$ with $X^m\le K Y^m$ for every $m\ge1$ whenever $X,Y$ are nonzero and $F(X)<F(Y)$ for all $F$. Powers below denote tensor powers. Two features of the proof recur in later constructions.

### How positivity turns into multiplicativity

Take the additive group completion of the tensor semiring and invert all nonzero tensors. Integers become invertible, yielding a rational algebra. Let $P$ consist of sums of fractions $(a-b)/s$ with $a\ge b$ and nonzero $s$. Tensor fractions preserve this cone by multiplication. Each element is bounded between integers in its order since $1\le s$ and $0\le t/s\le t$. A flattening rank confirms $-1\notin P$.

If $z\notin P$, then $P-\mathbb Q_{\ge0}z$ still excludes $-1$. Extending the identity on rational scalars, one direction at a time between the available lower and upper bounds, gives a linear functional nonnegative on that larger cone. In particular it is nonpositive at $z$. The set of normalized positive functionals on $P$ is compact and convex by the integer bounds. Minimize evaluation at $z$, then minimize successive coordinates on the nested minimizing faces to obtain an extreme state $\ell$.

For any nonzero tensor $s$ put $u=s/(1+s)$ and $v=1/(1+s)$. Both evaluations are positive since $1\le s\le R(s)$. From $u+v=1$,

$$
\ell=\ell(u)\,\frac{\ell(u\,\cdot)}{\ell(u)}
     +\ell(v)\,\frac{\ell(v\,\cdot)}{\ell(v)}.
$$

Both normalized terms are states, so extremality makes them equal to $\ell$. Since $vs=u$, one obtains $\ell(sh)=\ell(s)\ell(h)$. Thus every element outside $P$ has a spectral witness taking a nonpositive value there.

### Why an auxiliary tensor survives every power

Choose an integer $b$ by compactness so $bF(Y)>(b+1)F(X)$ uniformly. Then $bY-(b+1)X\in P$. Clearing denominators and undoing group completion yields $cbY+w\ge c(b+1)X+w$ with nonzero $c$. One cannot cancel $w$ from a semiring inequality. Choose $q$ with $qcY\ge w$ and reuse the same $w$ through $q$ trades to get

$$
q(b+1)cY\ge qbcY+w\ge q(b+1)cX+w\ge q(b+1)cX .
$$

Now $c'=q(b+1)c$ is returned intact after each conversion, so $c'Y^m\ge c'X^m$. Taking $K=R(c')$ finishes.

**A rate consequence.** A weak comparison $F(X)\le F(Y)$ at all points allows a direct-sum overhead of $2^{o(n)}$ for $n$ copies. Fix a block length $h$ and apply strict comparison to $X^h$ and $2Y^h$. For $m$ whole blocks the overhead is at most $K_h2^m$, plus a bounded multiplicative cost for the tail. First let $m$ grow, then let $h$ grow. Conversely any such overhead disappears after taking $n$th roots. This distinction matters when a construction has to run inside a fixed budget. One point can rule out a proposed simulation, while this existence proof needs all points.

## Two changes of model that keep the bound

[Field extension](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L238-L271) preserves the possible joint spectral values on any collection of tensors defined over the smaller field. If a tuple of values were lost, compactness would detect the loss in finitely many coordinates. A rational polynomial can separate the missed tuple from the compact image, for instance by approximating squared distance minus a small constant. After clearing denominators the positive and negative parts are evaluations of tensors $Y,X$ formed by sums and products. Add one to both if needed.

Strict comparison upstairs gives $X^m\le C Y^m$. Fix $m$ and specialize the finitely generated algebra of map coefficients to a finite extension $L/k$ by quotienting by a maximal ideal. The $n$th power of this restriction still uses just one linear map per party over $L$. Expand each map in a $k$-basis and apply a linear functional $L\to k$ fixing the unit. Over $k$ one gets

$$
F(X)^{mn}\le [L:k]^{|J|}C^n F(Y)^{mn}.
$$

Take $n\to\infty$ before $m\to\infty$ since $[L:k]$ may depend on $m$. This contradicts separation. Changing characteristic requires additional work.

[Zariski closure](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L133-L150) preserves a uniform upper bound on the functional at fixed placement and format. If the ambient dimension is $D$, the image of $T\mapsto T^n$ spans at most $\binom{n+D-1}{D-1}$ dimensions by counting monomials. Linear relations on these powers extend to the closure. Any power of a point in the closure is therefore an ordinary sum of at most this many scaled powers of points in the original set. Divide the logarithmic cost by $n$. The error vanishes for fixed $D$. A growing format needs its own estimate.

## Where a new site can go

The [exact extension theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L281-L317) answers two questions. Given a spectral point on $J$, one can insert $p$ between $a,b$ at any prescribed split of their distance. Given nonnegative integer widths $w_i$, one can instead choose $p$ so that

$$
\sup_{h\ge1,\ 0\ne T\in\bigotimes_i k^{2^{hw_i}}}
\frac{\log F(T)}{h}
=
\min_{F'\,\mathrm{extending}\,F}
\sum_i w_i\,d_{F'}(p,i).
$$

The minimizing extension can depend on $w$. In either problem, all old evaluations are fixed.

A covector at the center of a product of star wires can prepare every array of the prescribed format. This gives the upper bound on the supremum. Conversely assign targets $f$ to the old tensors and the candidate star, with star target two to the power of that supremum. Targets multiply on formal monomials. Contracting the new leg of each monomial gives an old value bounded by its target. Taking many copies of a nearly optimal tensor and padding the unused dimensions by a simple tensor approaches that target in exponential rate. For split wires with multiplicities $u,v$, contraction gives a matrix of rank at most $2^{\min(u,v)}$. Equal multiplicities permit equality by joining the wires.

The [simultaneous attainment argument](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L322-L406) is worth isolating. If no extension fits, some finite list $G_1,\ldots,G_s$ already fails by a factor $1+\eta$ in at least one ratio or reciprocal at each spectral point. Put $M=\prod_i G_i^e$ and form $2s$ variants $M_j$ changing one exponent to $0$ or $2e$. Take $(1+\eta)^e>8s$. Choose integer weights so that each ratio $c_j f(M_j)/(L f(M))$ lies between $1/(8s)$ and $1/(4s)$. Every spectral point now values some $c_j M_j$ above $LM$, though the sum of their targets is below half the target of $LM$. Strict comparison simulates powers of the latter by powers of the former direct sum at fixed overhead. Contract the new slot using a nearly optimal covector on the left. Pulled back to the right, this covector on each branch gives at most the monomial target, even when it couples all factors. The exponential rates contradict the factor of two.

## Moving several legs together

For one marked index of size $q$, let $T_A,T_B,T_C$ differ only in where this index sits. Put $d(A,B)=d>0$, $d(A,C)=td$, $d(C,B)=(1-t)d$. On $\bigwedge k^Q$ let $L_i$ wedge with $e_i$ and $D_j$ contract with its dual. The integral identity

$$
D_jL_i+L_iD_j=\delta_{ij}I
$$

survives in characteristic two. With $Q=q^n$, $R=\binom Qb$, $R_\pm=\binom Q{b\pm1}$, run the two operator orders on level $b$ and add. The new index $i$ sits at $C$. In one order the old index is at $B$, in the other at $A$. The sum recovers $T_C^n E_{AB}(R)$. Cancelling its auxiliary wire term gives the [one-index estimate](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L407-L493)

$$
F(T_C)^n\le F(T_B)^n(R_+/R)^{(1-t)d}
+ F(T_A)^n(R_-/R)^{td}.
$$

Choose $s=d^{-1}\log_q(F(T_A)/F(T_B))\in[-1,1]$. For $s>0$ take $b=\lfloor Q^{1-s}\rfloor$, for $s<0$ the complementary level for $-s$, and for $s=0$ a middle level. The two ratios are $Q^{\pm s+o(1)}$. Both terms have the same limiting $n$th root. This proves $H(T_C)\le(1-t)H(T_A)+tH(T_B)$.

For many marks, separate convexity gives only the average under independent endpoint choices. Take the two ends of a wire moving together along the same segment. At equal time its actual cost is zero. The independent bound is $2t(1-t)d$, strictly positive in the interior. The [joint-placement proposition](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L494-L579) allows **any coupling** of endpoint choices with the prescribed marginal probabilities.

Here is the mechanism. Tabulate normalized logarithmic upper bounds at all corners of the endpoint cube. For one coordinate call the two slices $N_0,N_1$. Choosing the exterior level again lets the two children have the following bounds after subtracting their auxiliary wires,

$$
(\min(N_0,N_1+c),N_1),\qquad
(N_0,\min(N_1,N_0-c)).
$$

The difference $N_0-N_1$ is clipped from above or below at $c$. Choose $c$ midway between its extremes. Each child halves the range of that difference without increasing the variation bounds on other coordinates. Iterate until each leaf table has coordinate differences varying by at most $\epsilon$. By telescoping, each leaf table is within $r\epsilon$ of a constant plus $r$ one-coordinate functions. All couplings with the prescribed marginals have the same expectation for such functions. Apply independent relocation on the leaves and add $2r\epsilon$ for comparison with the desired coupling. For fixed $\epsilon$ the depth is fixed, so the logarithmic overhead of adding branches disappears per copy as $n$ grows. Now send $\epsilon$ to zero.

Choosing a common endpoint coin gives

$$
d([a,b]_t,[c,e]_t)\le(1-t)d(a,c)+td(b,e).
$$

In particular the interval point between given endpoints is unique. Repeated midpoint extensions, followed by completion using the movement bound, give a [complete geodesic extension](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L584-L607). This is where the algebra starts constraining the possible geometry of a space containing the laboratories. The squared-distance law requires a different construction.

---

[All chapters](../README.md#reading-order) · [← 01 · One common bit](one-bit.md) · [03 · Euclidean rigidity](rigidity.md) →
