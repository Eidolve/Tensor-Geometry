# What passes from one theorem to the next?

Five companion papers illustrate three different relationships between results. A density theorem supplies an input to a mean theorem. A Gaussian extremal inequality gives a sharp bound on shared-label prices by a calculation we can make here. Several hardness results compare closely related problems while proving their main claims independently.

| Paper | Quantity that must be preserved | Where another result enters |
|---|---|---|
| Mean analytic rank | Rank-weighted mass on a sparse family | Density is used after the tail bound |
| Gaussian propeller | Squared first moments with no division by cell probability | Unique Games enters the kernel-clustering application |
| Perfect completeness | Every constraint and every two-element fiber | Independent-set hardness is cited as a stronger graph consequence obtained separately |
| Independent sets | Coloring of every vertex in a yes instance | Exact-two projections are discussed in a comparison |
| Uniform sparsest cut | Relative cost even on arbitrarily small cuts | Unique Games supplies a premise for a different demand model |

## A density limit that needs a second theorem

Fix an elliptic curve over the rationals. Sample a nonzero signed squarefree integer $d$ uniformly up to absolute value $Y$. Let $A_d$ be the central order of vanishing of the quadratic twist. The [density input](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/introduction.tex#L10-L48) gives limiting probabilities $1/2$ each for $A_d=0$ and $A_d=1$.

Consider a distribution with masses $1/2$, $1/2-1/n$ and $1/n$ at $0,1,n$, for $n\ge2$. It has the same limiting law and a limiting mean of $3/2$. This example isolates the missing estimate. Even a deterministic upper bound of order $\log Y$ would leave room for an exceptional fraction of order $1/\log Y$ carrying one extra unit of mean.

### How far must the counting bound reach?

The proof passes to finitely many auxiliary families with bounded multiplicity. On a dyadic block at scale $X$, write $T_X(k)$ for the number of admissible parameters of rank greater than $k$. Two estimates have complementary ranges.

1. The [large-order count](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/tail.tex#L16-L48) is $T_X(k)\ll_E X/k^2$ from a fixed lower threshold through $K=\lfloor(\log X)^{3/5}\rfloor$. The weighted sum testing vanishing has a main term bounded below by a positive multiple of an Euler product. Outside the exceptional set, the remaining terms cost a multiple of the same product bounded by a geometric sum with ratio $2^{-3k/8}$. The [noncancellation argument](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/tail.tex#L78-L111) excludes a higher order for the matching functional-equation sign. Testing at $k-1$ handles the other sign.
2. [Jensen's formula](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/tail.tex#L115-L164) bounds each rank by $O_E(\log X)$. In the paper's shifted convention the central point is $1/2$. A disk about $2$ of radius $2$ contains that point. On the larger disk of radius $5/2$ the function is $O_E(X^3)$ and at the center its modulus is bounded below. The logarithm of the ratio controls the zero count with multiplicities.

For a fixed large integer $R<K$, count each rank above $R$ in horizontal layers. Its first $R$ units contribute to $RT_X(R)$. Above $K$ charge the full individual bound to each survivor. Thus

$$
\sum_{A_d>R} A_d
\le RT_X(R)+\sum_{k=R}^{K-1}T_X(k)+O_E(\log X)T_X(K)
\ll_E \frac XR + X(\log X)^{-1/5}.
$$

The exponents expose the margin in the argument. With a count $X/k^p$ through $(\log X)^a$ and the same individual bound, the two errors per unit of $X$ would be $O(R^{1-p})$ and $O((\log X)^{1-ap})$. This proof requires $p>1$ and $ap>1$. The actual $p=2$, $a=3/5$ clear both conditions. Stopping at $a=1/2$ would leave a bounded error that need not vanish.

[Summing the blocks](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/tail.tex#L166-L213) and taking $Y$ to infinity at fixed $R$ leaves at most $C_E/R$ after division by $Y$. Ranks from two to $R$ contribute $o_{E,R}(Y)$ by density. Let $R$ grow only now. The [squarefree count](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/tail.tex#L217-L246) is asymptotic to $2Y/\zeta(2)$, so only rank one contributes to the limiting mean of $1/2$. The [algebraic moment result](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/algebraic.tex#L1-L40) separately imports density-one equality of the two ranks and an exponential-moment estimate. An analytic first-moment argument alone would not justify that step.

## A sharp bound on price from the Gaussian propeller

For a partition into measurable cells $A_i$ of a standard Gaussian space let $z_i=\mathbb E[g\,\mathbf1_{A_i}]$. A cell of tiny probability contributes its full probability factor to $z_i$. The [propeller theorem](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/build/main.tex#L81-L115) gives

$$
\sum_i\|z_i\|^2\le\frac9{8\pi}.
$$

To see the constant, integrate over a planar sector symmetric about its axis, with half-angle $\alpha$. The transverse integral vanishes. The radial integral is $\sqrt{\pi/2}$ and the axial angular integral is $2\sin\alpha$. Including the Gaussian density factor gives a first moment of length $\sin\alpha/\sqrt{2\pi}$. Three sectors with $\alpha=\pi/3$ attain the bound. Independent orthogonal coordinates contribute zero.

### A consequence for arbitrary finite sites

Let $x_1,\ldots,x_k$ be sites in a Hilbert space, work in their finite-dimensional span and put $\bar x=k^{-1}\sum_i x_i$. Take the cell where site $i$ maximizes $\langle x_i,g\rangle$, breaking ties by index. Subtracting a common center leaves the winning index unchanged. By the [score duality calculation](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/build/sections/extremizers.tex#L28-L72) and the [normalization of width](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L25-L58),

$$
\begin{aligned}
W(S)&=\sqrt{2\pi}\sum_i\langle x_i-\bar x,z_i\rangle\\
&\le\frac32\left(\sum_i\|x_i-\bar x\|^2\right)^{1/2}
=\frac32\left(\frac1k\sum_{i<j}\|x_i-x_j\|^2\right)^{1/2}.
\end{aligned}
$$

The mean minimizes the quadratic expression over all common centers. Multiplying by $\log_2 q$ gives a dimension-independent price bound on a shared $q$-symbol label using only squared distances. It is sharp. For three sites on a unit equilateral triangle the centered sum is one and the width is $3/2$. Adding sites at the center changes neither side. A bound for a product of independent labels follows by applying the inequality on each support separately, then adding the prices. A separate center per support can give a strictly smaller bound than using a single global center.

This is a derived connection. The Gaussian theorem optimizes over partitions. The [flat law](rigidity.md) fixes the price of a given configuration. Orthogonal symmetry of the Gaussian law permits projection to a smaller span in both problems. Translation of all the scores adds a common centered random variable, preserving expected maximum. The quadratic normalization of the list still changes under translation, explaining why centering improves the estimate.

### What a projection buys inside the proof

The three sectors establish sharpness once the upper bound is known. To rule out a larger value $C$, the manuscript takes an extremizer with the fewest active cells. Merging two cells changes the objective by twice their moment inner product. Thus every pair has negative inner product. The [reduction to at least five cells](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/build/main.tex#L186-L208) uses the lower-dimensional theorem imported by the manuscript.

Project along the shortest moment. Write the normalized winning score as $tT$, with $T$ standard normal, and a competitor as $-a_jtT+Y_j$. The residual vector is independent of $T$. For two competitors, $D_{jk}$ is the square root of their residual covariance determinant. Rescale $U=Y_j/((1+a_j)t)$ and similarly $V$ for $k$. The [winning cone identities](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/build/sections/geometry.tex#L21-L98) give zero integrals of $U,V$ over that cone and impose $U,V\le T$, $T\ge0$. The joint density of $(U,V)$ is at most

$$
M=\frac{t^2(1+a_j)(1+a_k)}{2\pi D_{jk}}.
$$

Add both zero integrals to the integral of $T$, take the positive part, and enlarge the domain. At $T=s\ge0$ the planar integral of $(s+u+v)_+$ for $u,v\le s$ is $(3s)^3/6$. Consequently

$$
\frac{3t}{2\sqrt{2\pi}}<\sqrt C\,t
\le\frac{27M}{6}\mathbb E[T_+^3]
=\frac{9M}{\sqrt{2\pi}}.
$$

The resulting [determinant bound](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/build/sections/geometry.tex#L100-L134) is $D_{jk}\le3t(1+a_j)(1+a_k)/\pi$. This gives a constraint on pairs that complements the [individual probability estimates](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/build/main.tex#L198-L227). Independence here holds before conditioning on the winning cone. Assuming independence after selection would invalidate the density argument.

## Four different uses of a game

**Kernel clustering.** For a centered rational positive semidefinite matrix sum the entries over all ordered pairs assigned the same label, including the diagonal. There is no division by cluster size. For $k\ge3$ the [loss factor](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/build/sections/kernel-application.tex#L10-L61) is $(1-1/k)/(9/(8\pi))$. The expected guarantee at that endpoint uses ideal Gaussian rounding. Hardness for every fixed smaller deterministic factor calls the [Unique Games input](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/build/sections/kernel-application.tex#L155-L170). The geometric inequality above has no dependence on that reduction.

**Perfect completeness.** An [exact two-to-one game](https://github.com/openai/math/blob/main/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/build/00-introduction.tex#L3-L45) requires two preimages of every right answer on every edge. Repetition of a map $k$ times gives $2^k$ preimages. Approaching completeness one through different finite instances also leaves open whether any labeling ever succeeds everywhere.

One soundness argument uses a bilinear form on sampled rows. A form chosen after observing the rows can have low tested rank while its full rank is large. The [decoding argument](https://github.com/openai/math/blob/main/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/build/00-introduction.tex#L161-L169) first recovers a fixed form on an affine slice. When the first group gives independent functionals, a cross matrix on two groups of $m$ rows is uniform over binary $m$-by-$m$ matrices. The conditional probability of rank at most one is exactly

$$
\frac{1+(2^m-1)^2}{2^{m^2}} .
$$

The numerator counts zero and the unique nonzero outer products over the binary field. [Failure of independence](https://github.com/openai/math/blob/main/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/build/05-lower-decoding.tex#L285-L324) adds a separate probability term. To finish, [complete the fibers](https://github.com/openai/math/blob/main/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/build/07-parameters-output.tex#L164-L210) by assigning the $N$ unused left labels uniformly to open slots. Each right answer has at most two slots, so a fixed illegal choice succeeds with probability at most $2/N$. Every legal satisfying labeling survives each completion.

**Independent sets.** The [graph reduction](https://github.com/openai/math/blob/main/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/build/source/sections/introduction.tex#L12-L40) distinguishes three-colorability from independence ratio below any fixed $\delta\in(0,1/3)$. Taking $\delta<1/c$ rules out $c$ colors. The converse fails because adding isolated vertices can drive the independence ratio to one without changing a large chromatic number. The [perfect-completeness paper](https://github.com/openai/math/blob/main/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/build/00-introduction.tex#L248-L254) cites this stronger soundness conclusion. The [reverse reference](https://github.com/openai/math/blob/main/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/build/source/sections/introduction.tex#L74-L99) compares premises. The independent-set construction starts with ordinary projection Label Cover. In its [phase representation](https://github.com/openai/math/blob/main/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/build/source/sections/construction.tex#L172-L201), a satisfying labeling respects every zero-length identification. Adjacent vertices are within $1/8$ of a half-turn apart. Their phases therefore differ by at least $3/8>1/3$, so thirds of the circle give a proper coloring.

**Uniform sparsest cut.** The [Unique Games citation](https://github.com/openai/math/blob/main/preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/build/source/sections/00-introduction.tex#L85-L99) concerns selected demand pairs. The [main theorem](https://github.com/openai/math/blob/main/preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/build/source/sections/00-introduction.tex#L3-L37) uses unit demands on every pair and a direct reduction for every fixed factor above one. A side of mass $z$ separates $N^2 z(1-z)$ pairs. An additive error harmless at $z=1/2$ can overwhelm a singleton.

The [variance transfer](https://github.com/openai/math/blob/main/preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/build/source/sections/07-finite-graph.tex#L252-L300) illustrates the repair. Replace auxiliary keys with retained ones. A replacement changes color with probability $L$. The new law is dominated by six times the original demand law, hence its independent pair law by a factor of 36. For original demand variance $\nu$, comparing disagreement probabilities gives $z(1-z)\le36\nu+L$. Tether edges cost $2\kappa L$ within total capacity $T$. A putative cheap cut satisfies

$$
T\le\kappa z(1-z)\le36\kappa\nu+T/2,
$$

so $T\le72\kappa\nu$. This controls the relevant ratio down to arbitrarily small positive masses. The role of the extra edges is to make the error payable from the same cut.

---

[All chapters](../README.md#reading-order)  ·  [← 24 · Earlier arithmetic bounds](precursor-bounds.md)  ·  [26 · Two pairings and a missing third →](pairings.md)
