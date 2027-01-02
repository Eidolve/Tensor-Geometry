# Why a spectral flat is Euclidean, and how mean width determines its diagonals

Two independent wires can be decomposed into a sum of two tensors, each easy across a different cut. The tradeoff between the two ranks imposes a parallelogram identity on every normed plane that could support a spectral system. The direction of reasoning will eventually reverse. Once a Euclidean plane is known to exist, its evaluations give the sharp lower bound on those same ranks.

This chapter uses the [placement and sum laws](spectrum.md). It separates three conclusions of the [Euclidean geometry manuscript](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L39-L107).

- Every complete geodesic spectral space has nonpositive curvature in the CAT(0) sense.
- Every spectral system on a **whole Euclidean flat** assigns the same value to a given shared label among finitely many sites there.
- Given flats of unbounded dimension, one can choose a system of functionals invariant under all Hilbert-space isometries for every tensor. This is an existence assertion for general tensors. The preceding uniqueness statement applies to shared labels.

The [existence of the flats](flat-existence.md) requires a separate dimension argument.

## Two crossing estimates

Write $E_{ab}(d)$ for a wire of dimension $d$. The [shifted crossing theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L14-L46) takes $t,u>0$, $S=t^2+u^2$, and $-S<\delta<S$. For a sequence of dimensions satisfying $\log_2 d_X=nt+o(n)$ and $\log_2 d_Y=nu+o(n)$ it constructs

$$
E_{X_+X_-}(d_X)E_{Y_+Y_-}(d_Y)=T_+ + T_- .
$$

| Term | Left side of its cut | Right side | Upper bound on $\log_2$ rank |
|---|---|---|---|
| $T_+$ | $X_+,Y_+$ | $X_-,Y_-$ | $n\sqrt{S+\delta}+o(n)$ |
| $T_-$ | $X_+,Y_-$ | $X_-,Y_+$ | $n\sqrt{S-\delta}+o(n)$ |

Both factorizations can be made integral. Each summand has its own cut. Bounding the rank of their sum on one fixed cut would lose the content of the theorem. The manuscript credits the original crossing construction to Anthropic and the integral approach to Khoruzhii. The shift lets the two energy budgets change in opposite directions.

### How a coefficient extraction recovers the wires

The [operator construction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L1-L79) uses exterior basis states indexed by finite subsets $I$ of the nonnegative integers. Their energy is $h(I)=\sum_{i\in I}(i+1/2)$. Let $c_i$ wedge with mode $i$ and $a_i$ delete that mode with the exterior sign. Encode them in

$$
\psi(z)=\sum_{i\ge0}(c_i z^i+a_i z^{-i-1}),\qquad
\psi_j(z)=\partial_z^{(j)}\psi(z),
\qquad
\partial_z^{(j)}z^b=\binom bj z^{b-j}.
$$

Use the indicated divided derivative for all integer exponents to retain integral coefficients. In $Y_I(z)$ multiply the $\psi_i(z)$ in increasing order, moving creations before deletions with signs alone. The coefficient of $z^b$ shifts energy by $b+h(I)$.

Take $|I|=|J|=m\ge1$ and $L=h(I)+h(J)-1$. In either product order of $Y_I(z),Y_J(w)$, commuting one deletion past one creation gives a signed swap and a scalar contraction. Summing the scalar over all modes gives the appropriate expansion of

$$
\frac{(-1)^i\binom{i+j}{i}}{(z-w)^{i+j+1}}.
$$

The two product orders expand in opposite ratios. After incorporating the block sign $(-1)^{m^2}$, a partial matching without all pairs has total pole order at most $L$. Multiplication by $(z-w)^L$ makes its two expansions identical. A full matching has pole order $L+1$, and the two expansions of the remaining simple pole differ by $\sum_{s\in\mathbb Z} z^{-s-1}w^s$. Thus the coefficient $[z^{-s-1}w^s]$ of the multiplied graded commutator is $C_{IJ}$ times the identity on states, where

$$
C_{IJ}=(-1)^{\binom m2+\sum_{i\in I}i}
\det\left[\binom{i+j}{i}\right]_{i\in I,j\in J}.
$$

The determinant sums the signs of the full matching permutations. Truncating modes first justifies these formal manipulations. Fixed input, output and exponents bound the intermediate energy, leaving finitely many states. The remaining normal products use input and output modes, and specifying the other exponent also bounds modes in contractions. The coefficients therefore stabilize before passing to the limit.

### How one shift changes two ranks

[Bound both endpoint energies](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L80-L143) of $I,J$ by $H$ and of the input and output states $\beta,\alpha$ by $E$. Denote the number of states of energy at most $R$ by $D(R)$. In the multiplier term $z^{L-a}w^a$, the product acting first by $Y_J$ has intermediate energy at most $E+h(J)+s-a\le E+H+s$. In the opposite order it is at most $E-s-h(J)+a\le E+H-s$. The intermediate state and a polynomial number of choices of $m,h(I),h(J),a$ supply the two factorizations across $(I,\alpha)$ versus $(J,\beta)$ and $(I,\beta)$ versus $(J,\alpha)$.

The output is $C\otimes I_{D(E)}$. To replace $C$ with an identity over every field requires an inverse over the integers. Put $P_{ij}=\binom ij$. Vandermonde gives $(PP^\top)_{ij}=\binom{i+j}i$. Within each cardinality, Cauchy–Binet writes the block of $C$ up to row signs as the restricted minor matrix of $P$ times its transpose. A nonzero minor requires componentwise domination of the column set by the row set, so the energy cutoff removes no contributing terms. This minor matrix is unit lower triangular. Thus $C$ is unimodular and can be undone at the $I$ terminal alone. The two original wires have dimensions $D(H)-1$ and $D(E)$.

### Why the exponents have square roots

The [state count](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L144-L175) is the step where a sum of energies becomes a quadratic law in logarithmic widths. For $\lambda>0$ let

$$
\mathcal Z(\lambda)=\prod_{i\ge0}(1+e^{-\lambda(i+1/2)}),
\quad A=\int_0^\infty\ln(1+e^{-x})\,dx.
$$

Riemann summation gives $\ln\mathcal Z\sim A/\lambda$. Under the normalized weights $e^{-\lambda h(I)}$ the occupations are independent, with mean total energy asymptotic to $A/\lambda^2$ and variance $O(\lambda^{-3})$. For the upper bound use $D(H)\le e^{\lambda H}\mathcal Z(\lambda)$ at $\lambda=\sqrt{A/H}$. For the lower bound choose $\lambda$ to place the mean near $(1-\epsilon)H$. Chebyshev puts probability tending to one in $[(1-2\epsilon)H,H]$. Each state there has probability at most $e^{-\lambda(1-2\epsilon)H}/\mathcal Z(\lambda)$. Sending $\epsilon$ to zero gives $\log_2 D(H)\sim c\sqrt H$, with $c=2\sqrt A/\ln2$.

Take $H=(nt/c)^2$, $E=(nu/c)^2$ and $s=\lfloor\delta n^2/c^2\rfloor$. The logarithms of the intermediate dimensions grow as $n\sqrt{S\pm\delta}$. Polynomial factors contribute $o(n)$.

## Converting an algebraic identity into a metric identity

Suppose all finite subsets of an open patch in a real normed plane can be realized, up to a common scale for each configuration, as spectral wire distances over a fixed field. Translation and dilation then allow any finite configuration. For smooth unit vectors $x,y$ let $f,g$ be the derivatives of the norm there. Write $A_\pm=\|tf\pm ug\|_*$.

If $A_+^2+A_-^2>2S$, choose

$$
S-A_-^2<\delta<A_+^2-S .
$$

Both $A_\pm$ are positive in this case, and $A_\pm^2\le(t+u)^2\le 2S$. The interval gives a legal shift. Choose unit vectors $z_\pm$ maximizing $tf\pm ug$. Place the terminals at $x,-x,y,-y$. Each cut can use separate centers at $\pm\epsilon z_\pm$. All terminals and centers must be realized together, with the same scale $\sigma$.

Dividing the value of each summand by $2n\sigma$ gives the bound

$$
t\|x-\epsilon z_\pm\|+u\|\pm y-\epsilon z_\pm\|
+\epsilon\sqrt{S\pm\delta}+o(1).
$$

Its first variation at zero is $-A_\pm+\sqrt{S\pm\delta}<0$. Both summands gain linearly, while their ordinary sum incurs only a fixed logarithmic surcharge. Fix a small positive displacement before letting $n$ grow. The resulting bound is strictly below the target's $t+u$, a contradiction. Without the shift, a violation of the sum of squares might improve only one cut, which would fail to control the sum.

The closed convex hull of derivatives at smooth unit vectors fills the dual unit ball by equality of support functions. Convexity and continuity now give $\|a+b\|_*^2+\|a-b\|_*^2\le 2\|a\|_*^2+2\|b\|_*^2$ for arbitrary dual vectors. Substitute $a+b,a-b$ for $a,b$ to get the reverse inequality. Polarization gives an inner product in the dual and hence in the plane. See the [norm rigidity lemma](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L87-L168).

## What curvature guarantees outside a flat

Joint convexity from [geodesic extension](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L584-L607) ensures that for geodesics $a,b$ issuing from a common origin, $d(a(s),b(s))/s$ is nondecreasing. If constant, say $c$, interpolate between $a(u+v)$ and $b(u+v)$ at fraction $v/(u+v)$. Convexity bounds the distances from an interpolated point to these two rays by $cv$ and $cu$. Their sum is exactly the distance of the boundary pair. Uniqueness of the interpolant makes affine segments in the parameter triangle map to geodesics. Comparing nearby parallel segments by interpolation to a common third point shows that their speeds are independent of the base point. The pullback therefore comes from a seminorm, Euclidean by the preceding argument in rank two and automatically quadratic in smaller rank.

For $m$ the midpoint of $xy$, magnify three segments from $m$ toward $x,y,z$ by factors tending to infinity, using a pointed ultralimit. The ratio just considered becomes constant in the limit, so each pair spans a Euclidean sector. Let $A=d(m,x)=d(m,y)$, $B=d(m,z)$ and let $u,v$ be the two angle cosines with the $z$ direction. The triangle inequality at large opposite radii $TA$ through the third point gives

$$
2TA\le\sqrt{T^2A^2+B^2-2TABu}+\sqrt{T^2A^2+B^2-2TABv}.
$$

For $AB>0$ the constant term gives $u+v\le0$. Original distances dominate limiting distances at unit parameter, yielding $d(z,x)^2+d(z,y)^2\ge2B^2+2A^2$. Degenerate cases follow on a segment. Dyadic iteration gives the [CAT(0) inequality](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L170-L229)

$$
d(z,[x,y]_s)^2\le(1-s)d(z,x)^2+s d(z,y)^2-s(1-s)d(x,y)^2.
$$

Equality at the midpoint forces the two original distance ratios to be constant. This supplies genuine sectors in the original space. In particular the [rectangle filling argument](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L231-L241) propagates equality from four corners to opposite sides and then to every pair of interpolated points. For a cube, fill one coordinate at a time. This is the reason finitely many corner distances can control the dimension of a whole flat. The curvature bound alone permits branching, so it gives no global embedding of every spectral space into Hilbert space.

## Copying a label and recovering an independent one

Suppose $T$ carries a common $q$-valued basis label $h$ at every site in $I$, possibly accompanied by other indices correlated with $h$. Write $T'$ for the tensor also carrying that label at $z$. The [copying proposition](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L38-L119) yields

$$
0\le H(T')-H(T)\le[\delta(I\cup\{z\})-\delta(I)]\log_2 q .
$$

The subtraction comes from recovering a separate diagonal. For $I=\{1,\ldots,r\}$ with $r\ge2$, supply a common label of size $L=2r(q-1)+1$ at $I\cup\{z\}$. Introduce $v_j$ at each old site and $g$ at $z$, all in $[0,q-1]$. Impose

$$
g=h+\sum_{j=2}^r v_j-(r-1)v_1.
$$

Use monomial exponents $q-1-h+(r-1)v_1$ at the first site, $q-1-v_j$ at the others and $g$ at $z$. Extract the coefficient of degree $r(q-1)$ by interpolating a polynomial of degree at most $L-1$. The supplied common label selects the same evaluation at all sites. One may extend the field for this step by the field comparison theorem.

On the surviving support, $(g-h)^2$ is a sum of local integer weights. Replace $g$ only in the cross term $-2hg$ using the displayed identity. Every old site has access to $h$. Local Laurent scalings followed by specialization at zero thus select $g=h$. The new support implies $\sum_{j=2}^r v_j=(r-1)v_1$, so a second specialization uses

$$
\sum_{j=2}^r v_j^2-(r-1)v_1^2=\sum_{j=2}^r(v_j-v_1)^2 .
$$

This leaves a common independent $v$. Closure gives $H(T')+\delta(I)\log_2 q\le H(T)+\delta(I\cup\{z\})\log_2 L$. Use alphabet size $q^m$ on the $m$th tensor power and divide by $m$. The fixed factor in $L$ disappears. For a singleton $I$ the direct wire suffices. Applying the result successively to diagonals gives submodularity for intersecting sets.

## Why one Gaussian maximum determines the whole convex hull

Let $K$ be the convex hull of a finite collection of sites in a Euclidean flat. Write $s_K(g)=\max_{x\in K}\langle g,x\rangle$. The [flat law](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L140-L173) states

$$
\delta(K)=W(K)=\sqrt{2\pi}\,\mathbb E\,s_K(G),
\qquad G\sim N(0,I).
$$

The normalization follows from $\sqrt{2\pi}\mathbb E(G_1)_+=1$. Here are the steps that force this formula.

**Convexification and dilation.** Inserting another copy at a vertex costs zero. Convexity in the new position gives the same upper bound throughout the hull, and discarding a copy gives the reverse bound. A common translation along a line yields a convex function bounded above by the cost of sending all legs from one site, hence constant. For every nonzero tensor $H(T;tx)/t$ is nondecreasing in $t>0$ by convexity and vanishing at zero. The limits at zero and infinity give homogeneous systems after normalization and compactness. It suffices to identify the diagonal value at both endpoints. See [homogenization](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L12-L36) and the [return to the original scale](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L232-L245).

**Minkowski sums.** For each pair of vertices $x_i,y_j$ of $K,L$, place a leg first at $x_i$, then at $y_j$. Midpoint placement and homogeneity give subadditivity for $K+L$. Monotonicity and containment in translates enlarged by a small fixed cube now give Lipschitz dependence on Hausdorff distance. Add $m$ overlapping translates of the vertex set of $K$ in direction $v$. Submodularity gives

$$
m\|v\|\le \delta(K+[0,mv])\le
\delta(K)+m[\delta(K+[0,v])-\delta(K)].
$$

Let $m$ grow. Subadditivity gives the reverse estimate on the increment, proving [exact segment additivity](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L174-L201).

**Triangles.** Three $n$-dimensional edge wires supply a diagonal of size $n^{2-o(1)}$. Pick a large progression-free set $B\subseteq [\lfloor n/3\rfloor]$ and retain at the three sites only edge pairs with $j-i,k-j\in B$ and $k-i\in2B$. The differences must coincide. Each surviving triple is determined by any one pair, and there are at least $\lfloor n/3\rfloor |B|$ triples. The [triangle restriction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L120-L139) gives $\delta(T)\le\operatorname{per}(T)/2=W(T)$, the last equality by averaging projected lengths. For complementary triangles $T,-T$, their sum is a sum of the three oriented edge segments. Consequently

$$
\delta(K)+2W(T)=\delta(K+T+(-T))
\le\delta(K+T)+W(T)\le\delta(K)+2W(T).
$$

All inequalities are equalities. This proves [additivity along triangles](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L200-L231).

**All polytopes.** Triangle support functions span a uniformly dense subspace of continuous functions on the sphere. In the [density proof](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L251-L285), a signed measure annihilating triangles also annihilates the first variation of the support of $\operatorname{conv}(0,v,hw)$ at $h=0^+$. This variation is $(w\cdot u)_+$ on the closed hemisphere $v\cdot u\le0$ and zero elsewhere. The restricted measure hence annihilates $|w\cdot u|$. Average over $w=G+tz$. All even derivatives at zero of $\mathbb E|G_1+t|$ are nonzero, forcing every even moment of the restriction to vanish. The restriction is odd and supported on a hemisphere, hence vanishes in its interior. These interiors cover the sphere.

Write a uniform approximation of $s_K$ as $s_{P_+}-s_{P_-}$ by grouping positive and negative coefficients into Minkowski sums of scaled triangles. Then $K+P_-$ is close to $P_+$. Triangle additivity and continuity give $\delta(K)=W(K)$. Both endpoint systems therefore agree on diagonals, forcing the value at every intermediate dilation.

The additional contribution of copying a bit from $K$ to $z$ is bounded by $\sqrt{2\pi}\,\mathbb E(\langle G,z\rangle-s_K(G))_+$. On the hull this vanishes. For a diagonal it is the exact increase. On a planar polygon the projected length equals half the sum of absolute edge projections, giving half the perimeter.

## One invariant system and a sharp rank exponent

Assume now the [existence of arbitrarily large flats](flat-existence.md). For general tensors there is no reason that a chosen flat already has rotationally invariant functionals. The [Hilbert-space construction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L12-L104) enforces approximate equality simultaneously on any finite family of congruent placements. Map their common finite-dimensional span by $A=G/\sqrt N$ with independent standard Gaussian entries. Congruent placements have equal expected values by rotation invariance of $G$ and translation invariance of the values. The movement bound gives a Lipschitz constant at most $N^{-1/2}\sum_i(\log_2 q_i)\|x_i\|$. Each variance is $O(1/N)$ by rotating a Gaussian toward an independent copy and integrating the squared directional derivative. A single draw realizes all comparisons to the desired precision. Since $A^*A\to I$ in fixed input dimension, polar correction produces an isometry with vanishing change to those values.

Compactness over finite families and tolerances gives one limiting system. This avoids averaging logarithms directly, which can destroy the direct-sum law. For each fixed tensor the resulting placement function is a seminorm modulo common translation. Every linear contraction on a finite span is a convex combination of orthogonal transformations by singular value decomposition and random diagonal signs. Hence [bounded linear maps satisfy](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L117-L137) $H(T;Lx)\le\|L\| H(T;x)$.

Return to the crossing at zero shift. Place the terminals at $\pm e_1,\pm e_2$. If both ranks had exponent $\rho< a=\sqrt{t^2+u^2}$, place the centers for the two cuts in directions $(te_1\pm ue_2)/a$ at displacement $\epsilon$. Each normalized value would be at most $t+u-\epsilon(a-\rho)+O(\epsilon^2)+o(1)$. The resulting upper bound is smaller than the value of the original wires. The same obstruction holds in fixed-format Zariski closure at each $n$. Thus the [optimal common exponent](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L138-L183) for the constructed dimensions equals $\sqrt{t^2+u^2}$. The algebra that forced a Euclidean plane is optimal by the geometry it forced.

---

[All chapters](../README.md#reading-order) · [← 02 · Strassen comparison](spectrum.md) · [04 · Existence in every dimension](flat-existence.md) →
