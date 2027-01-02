# Six routes to a faster algorithm

The central asymmetry in this group of papers is logical. An **extraction** starts with a tensor with a known small rank bound and makes many independent computations inside it. A **spectral upper bound** constrains every character that could witness a large asymptotic rank. A **proof by contradiction** assumes that no finite algorithm saves even one call. It derives a functional from this assumption, then evaluates one operator in two inconsistent ways.

| Input to the argument | Quantity actually controlled | Where the conclusion lives |
|---|---|---|
| Labels shared between candidate products | Surviving product volume per auxiliary rank | Complex and characteristic-zero arithmetic |
| Several stages of tensor extraction | Joint output capacity after exact recovery | Arithmetic over each fixed field |
| Characters of polynomial multiplication tensors | Uniform bound on their diagonal growth | Complex matrix multiplication exponent |
| Hypothetical absence of a finite saving | Incompatible evaluations of one orthogonal reflection | Nonuniform exact linear circuits on a sequence of lengths |
| Networks with changing local coordinate frames | Number of directions counted recursively | Uniform exact Fourier transforms at every length |
| Block exchanges and synchronized butterflies | Largest power in the sum of layout and arithmetic costs | Exact binary products on a fixed multitape machine |

## Let the device that separates products do work

In [Complex Matrix Multiplication Below 2.258 and Rectangular Bounds](https://github.com/openai/math/blob/main/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/introduction.tex#L65-L88), suppose $U=\sum_{s=1}^K U_s$ has disjoint sectors on $X,Y$ but reuses variables on $Z$. Computing the $K$ products independently requires making $s$ visible at $Z$. The construction simultaneously leaves a length-$K$ dot product at the other two sites.

[Label separation](https://github.com/openai/math/blob/main/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/tex/algebra.tex#L124-L243) uses equal-length integer vectors $t_s$ in a box of side $Q$. For each $s$, take $K$ points $u$ on one slice $t_s\cdot u=h_s$. Squared length and each fixed dot product take at most $dQ^2+1$ values in dimension $d$. Pigeonholing twice, with $d$ of order $\sqrt{\log K}$, allows an auxiliary addition tensor on $G=(\mathbb Z/4Q\mathbb Z)^d$ with $\log |G|=\log K+O(\sqrt{\log K})$. Its complex rank is $|G|$ by the character decomposition and a flattening.

Restrict the auxiliary equation $a+b=c$ to $a=u$, $b=t_s-u'$, with $u,u'$ on the same slice, and restrict $c$ to the set of label vectors. No wraparound is possible. Hence

$$
0=\|c\|^2-\|t_s\|^2
=2t_s\cdot(u-u')+\|u-u'\|^2
=\|u-u'\|^2.
$$

Thus $c=t_s$ identifies the sector, while $u=u'$ is an independent index available inside it. The equal-length condition rules out collisions. The slice condition removes the cross term. Neither condition alone gives this argument.

For the [square bound](https://github.com/openai/math/blob/main/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/tex/conclusion.tex#L1-L46), start with the six-term tensor $\sum_{i+j+k=2}x_i y_j z_k$ of border rank three. Suppose $n$ copies and auxiliary border rank $R$ yield $L$ products of volume $v=abc>1$. The asymptotic sum inequality gives $Lv^{\omega/3}\le3^nR$. To prove $\omega<\beta$ it suffices to obtain

$$
\log L-\log R+(\beta/3)\log v>n\log3.
$$

The proof controls the attainable left side by [a differential inequality for lower touching functions](https://github.com/openai/math/blob/main/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/tex/ap.tex#L28-L80). The second derivative is traced against the covariance of the level vectors. [Finite windows with progression-free centers](https://github.com/openai/math/blob/main/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/tex/ap.tex#L354-L409) make the three local decisions agree. In the [rectangular argument](https://github.com/openai/math/blob/main/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/introduction.tex#L232-L269), conditioning on parent labels gives separate conditional entropies for the three edge dimensions. Multiplying the counts of allowed child sequences over the tree cancels the leading auxiliary cost.

The paper obtains $\omega<2.258$, $\alpha>0.465$, $\omega(1,0.709,1)<2.092$ in characteristic zero. The first and third inequalities transfer outside a finite set of positive characteristics via two fixed rank schemes. There is no analogous positive-characteristic transfer of the dual exponent in this argument.

## Pool bottlenecks before taking their minimum

[Staggered extraction](https://github.com/openai/math/blob/main/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/build/sections/introduction.tex#L57-L111) works over each fixed field. It starts with length-eight powers of the Coppersmith–Winograd tensor at parameter five, then splits into lengths four, two and one. Its [integer Laurent identity](https://github.com/openai/math/blob/main/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/build/sections/foundations.tex#L171-L228) gives

$$
R(\mathrm{CW}_q^{\otimes m})\le(q+2)^m\binom{3m+2}{2}.
$$

Negative powers cancel in the starting identity. After tensoring, the constant term is exact. Counting triples of local exponents with sum zero replaces interpolation at many distinct field elements, which might be unavailable over a small field.

Write $v_{r,W}$ for the log output capacity allowed by side $W$ at level $r$. Independent extraction at each depth gives $\sum_r\min_W v_{r,W}$. Pooling could reach $\min_W\sum_r v_{r,W}$. This improves the bound only if different levels have different limiting sides. The construction keeps the priority order of the **physical sides** fixed across the populations it combines. Staggering the starting times puts populations at different depths into the same extraction step.

[Balancing the last level](https://github.com/openai/math/blob/main/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/build/sections/staggering.tex#L154-L223) uses its two equal contributions and one exceptional binary entropy contribution. Assign the exception to position $i$ in proportion $\lambda_i$. The change in last-level capacity then varies linearly with $\lambda_i$. Solving for equal totals leaves nonnegative proportions summing to one for the stated parameters.

A separate issue is exactness after removing collisions. [Recovery](https://github.com/openai/math/blob/main/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/build/sections/recovery.tex#L138-L202) starts when at most $C/N$ of each orbit is missing on each side. With at most $e^{bN}$ monomials, $L$ independent symmetry translates have failure probability at most $e^{bN}(3C/N)^L$. Taking $L=O(N/\log N)$ large enough covers all monomials. Classify each variable by the subset of translates in which it survives. On each nonempty product of three such classes choose one common translate. Every coefficient is counted once, at cost at most $2^{3L}=\exp(o(N))$ copies. No division by a multiplicity is needed. Taking the population size to infinity before the number of batches removes end effects and yields [the exact-field bound](https://github.com/openai/math/blob/main/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/build/sections/introduction.tex#L133-L160) $\omega_F<2.371054886006746$.

## Bound all witnesses by studying polynomial multiplication

[An Upper Bound of 9/4 for the Matrix Multiplication Exponent](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L142-L234) takes another route. For a three-party spectral character $\lambda$, let $B_X(m)=x\sum_i y_i z_i$. Monotonicity between powers of two and multiplicativity imply $\lambda(B_X(m))=m^{p_X}$ for $0\le p_X\le1$. With cyclic variants and matrix multiplication tensor $T_m$,

$$
\lambda(T_m)=\lambda(B_X(m)B_Y(m)B_Z(m))=m^{3t},
\qquad t=(p_X+p_Y+p_Z)/3.
$$

### Charging a shared leg

[Finite separation](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L270-L391) starts with $M$ sectors matched at $Y,Z$ and a common $X$ leg. Take $5M$ direct copies. Fourier averaging enforces $u-v+2(g-h)=0$ where $h$ is the sector, $g$ a tentative label at $X$, and $u,v$ extra indices at $Y,Z$. The left side has magnitude less than $5M$, so modular equality suffices. Give the three legs weights $g^2,hu-h^2,-hv$. On surviving terms their sum is $(g-h)^2$. Keeping the lowest degree forces $g=h$ and leaves $u=v$ free.

In the $N$th tensor power retain words of frequencies $q_i$. There are $M=N!/\prod_i(Nq_i)!$ such sectors. If $T_i$ are the original matched blocks, the separation yields

$$
5M\lambda(T)^N\ge M M^{p_X}\prod_i\lambda(T_i)^{Nq_i}.
$$

Cancel $M$ and take $N$th roots. In the limit the factor of five disappears, while the internal dot product gives $2^{p_XH_2(q)}$. This is the precise entropy available from a sector label missing at one party.

### Why the exponent is a rational number

For the multiplication tensor $C(a,b)=\sum_{i<a,j<b}x_i y_j z_{i+j}$ with nonnegative indices, evaluation and interpolation give rank at most $a+b-1$. Flattening at the output gives equality. Form the profile

$$
P(a,b)=\left(\prod_{\pi\in S_3}\lambda_\pi(C(a,b))\right)^{1/(6t)}.
$$

The product over leg permutations gives symmetry in $a,b$, $P(1,b)=b$, and $P(a,b)\le(a+b-1)^{1/t}$. Two inequalities force growth on the diagonal.

1. [Filter by a determinant](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L442-L523). In degree $e$ binary forms tensored with a linear form in a second pair of variables, diagonal substitution has kernel $(uw-vs)V_{e-1}$ and quotient $V_{e+1}$. Multiplication preserves the kernel for every slice. A weight degeneration drops the off-diagonal block, leaving the products at $b-1,b+1$ with a common first leg. Apply the entropy inequality to all six characters with the same probability pair, then maximize over that pair. This gives $2P(a,b)\ge P(a,b+1)+P(a,b-1)$.
2. [Split the convolution into three sectors](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L524-L604). Offset the input and output partitions to account for the interval of width $a$ swept out by the first index. The middle sector interchanges legs, which leaves the symmetrized value invariant. The result is $P(a,3h+a-1)\ge3P(a,h)$.

Write $D_a=P(a,a)$ and $H_a=2D_a/(3a-1)$. From $b=a$ to $4a-1$ the increase is at least $2D_a$. Concavity puts the first increment above its average $H_a$. Taking the two steps between neighboring diagonal points gives $D_a-D_{a-1}\ge H_{a-1}+H_a$. Rearrange to obtain

$$
H_a\ge \left(1+\frac{1}{3(a-1)}\right)H_{a-1},\quad H_1=1.
$$

Cubing each factor bounds it below by $1+1/(a-1)$, so $H_a^3\ge a$. Now $a^{4/3}\le D_a\le(2a-1)^{1/t}$ forces $t\le3/4$. This is uniform in the character.

For the exact rank exponent $\nu$, the [detecting-character lemma](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L700-L770) supplies a character, possibly depending on $d$, with $\lambda(T_d)\ge\lceil d^\nu\rceil-1$. Consequently $d^\nu\le d^{9/4}+1$. Finally [fix a rank scheme with arbitrarily small exponent slack and recurse on blocks](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L605-L690). This gives the complex arithmetic upper bound. The [matching obstruction](matrix.md) requires different machinery.

## Two evaluations of the same reflection

[Finite tensor savings and exact Fourier circuits](https://github.com/openai/math/blob/main/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/01-introduction.tex#L17-L69) considers nonuniform complex linear circuits. Additions, subtractions and constant multiplications each cost one gate. Constants depend on length. A finite saving means implementing $A^{\otimes b}$ on exactly $q^b$ coordinates with fewer than $bq^{b-1}$ calls to a width-$q$ invertible nonmonomial $A$, allowing free monomial maps within this auxiliary problem.

If no such saving exists, [the induced functional](https://github.com/openai/math/blob/main/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/04-packing-prices.tex#L11-L45) satisfies

$$
p(A\oplus B)=p(A)+p(B),\qquad
p(A\otimes B)=|B|p(A)+|A|p(B),\qquad
p(AB)\le p(A)+p(B).
$$

Here $|A|$ denotes width. The normalized value $p(A)/|A|$ averages under direct sum. This differs from the logarithm of an additive spectral character.

[Signed single-bit moves](https://github.com/openai/math/blob/main/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/08-reflection.tex#L97-L240) give a matrix $D_d$ with square zero. A bit cannot rise twice, and two orders of distinct rises cancel. Set

$$
\Gamma=\begin{pmatrix}D_d&I\\I&-D_d\end{pmatrix},
\qquad N=2^{d+1},\quad w=N^2 .
$$

Then $\Gamma^2=I$ and the triangular recursion gives $p(\Gamma)=dN/2$. The positive eigenspace of $M=\Gamma\otimes\Gamma$ is the kernel of $\Gamma\otimes I-I\otimes\Gamma$. A signed permutation on the left makes the difference symmetric, preserving its kernel. Evaluate the orthogonal reflection $R$ in that space two ways.

- [Sparse description](https://github.com/openai/math/blob/main/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/08-reflection.tex#L342-L398). At most $(d/2+1)w$ supported off-diagonal pairs and two algebraic specializations give $p(R)\le(3d/4+7/2)w$. Diagonalizing to identify the rational matrix does not allow an arbitrary orthogonal map for free.
- [Graph description](https://github.com/openai/math/blob/main/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/08-reflection.tex#L400-L542). Pivoting and passing to sum and difference coordinates exposes two blocks $B,-B^{-\mathsf T}$. The value of $M$ can be recovered at a loss of at most $4w$, giving $dw\le p(R)+4w$.

Together these imply $d\le30$, although $d$ was arbitrary. A finite saving must exist. [Exact-width transfer](https://github.com/openai/math/blob/main/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/03-fourier-transfer.tex#L254-L380) applies it to products of distinct prime lengths and yields $\liminf L(n)/(n\log_2 n)=0$. A lower limit says nothing about an arbitrary prescribed length.

## Uniform Fourier transforms

[An explicit power saving](https://github.com/openai/math/blob/main/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/introduction.tex#L62-L104) includes scalar preparation, scheduling and logarithmic-bit addressing in its model, assuming exact complex arithmetic and a specified root. The algorithm assigns a frame

$$
\Phi_U=J_m\,\operatorname{diag}_x(i^{\operatorname{wt}(P_Ux)})\,J_m
$$

to a nondegenerate binary subspace $U$. Here $J_m$ is the normalized Walsh matrix and $P_U$ the orthogonal projection. Pointwise linear operations at a vertex commute with a common frame. On an edge between nested subspaces differing by an orthonormal summand, Hamming weights add modulo four because orthogonal binary vectors overlap in an even number of positions. A new basis vector $z$ costs one operation of the form $C_z=aI+bR_z$, where $R_z$ translates by $z$. The identity $C_z^2=R_z$ handles inverses. The Walsh matrices explain the identity without entering the recursive cost.

The [finite frame network](https://github.com/openai/math/blob/main/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/network.tex#L103-L174) and [exact batching](https://github.com/openai/math/blob/main/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/network.tex#L466-L541) count $S=mW_*-\Delta$ directions across $W_*$ positions, where $m=10^6$ and $\Delta>0$. Thus the per-coordinate recurrence is

$$
t(k)\le A+(m-\Delta/W_*)t(\lfloor k/m\rfloor),\quad
\theta=\log_m(m-\Delta/W_*)<1.
$$

To reach all lengths, a [Newton factorization](https://github.com/openai/math/blob/main/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/local.tex#L53-L103) writes a local Fourier matrix as $N\operatorname{diag}(N_{ii})^{-1}N^\mathsf T$, where stripping row and column factors from $N$ leaves a triangular Toeplitz matrix. [Synchronized layers](https://github.com/openai/math/blob/main/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/synchronization.tex#L20-L84) group pairs and singletons over the axes. A part with $k$ pairs executes a $k$-fold tensor power. Coprime axes and chirp convolution then give $O(n(\log n)^\theta(\log\log n)^{4-\theta})$ for all $n$. Stability in floating point is outside the model.

## Moving data on tapes

[Integer multiplication below n log n](https://github.com/openai/math/blob/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026/build/sections/00-introduction.tex#L1-L37) has a second bottleneck. An exact machine scanning $\Theta(n)$ bits per round still loses its arithmetic saving if it makes $\Theta(\log n)$ full scans. Two [finite networks](https://github.com/openai/math/blob/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026/build/sections/03-motifs.tex#L89-L146) on triples $S,T$ resolve the two costs separately. In the binary network the central contribution is $|S\cap T|\bmod2$ and side paths cancel intersection size one. In the complex network the central contribution is $(|S\cap T|-1)/2$ and side paths cancel sizes zero and two. Both leave the diagonal.

[Rational projections](https://github.com/openai/math/blob/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026/build/sections/03-motifs.tex#L492-L526) measure address changes by rank differences. Binary subspaces measure complex phases. Both [recurrences](https://github.com/openai/math/blob/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026/build/sections/03-motifs.tex#L671-L700) have strict slack. [Resampling and chirps](https://github.com/openai/math/blob/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026/build/sections/00-introduction.tex#L145-L176) put an axis into the quotient by $y^r+1$ so monomial shifts become signed moves. Transform layers use exact Gaussian dyadics internally. Rounding is justified only after the coefficient error drops below one half.

The [end-to-end cost calculation](https://github.com/openai/math/blob/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026/build/sections/08-assembly.tex#L820-L876) is instructive. The butterfly margin in the logarithmic exponent is $2^{-129}$. Layout costs have smaller margin $\epsilon c(1-\tau)=2^{-75}2^{-56}2^{-50}=2^{-181}$. Absorbing remaining logarithms consumes half of this latter margin, giving $O(n(\log n)^{1-2^{-182}})$ on a fixed multitape machine. The limiting resource is block exchange. The [later transform and tape results](fourier.md) address this coupling at a different scale.

---

[All chapters](../README.md#reading-order) · [← 04 · Existence in every dimension](flat-existence.md) · [06 · The matrix exponent](matrix.md) →
