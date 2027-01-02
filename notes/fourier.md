# The square root of a logarithm in two models of computation

The two papers have a common exponent and different units of cost. The first counts a field operation on two inputs. The second counts each step of finitely many tape heads, even when the step only moves a bit. The proof that one model is hard does not convert automatically to the other. Two constructions survive the change of model. A family of commuting operations can be predicted on most rows and repaired exactly. A network can be evaluated by placing the same information at two terminals.

## Linear circuits for finite Fourier transforms

[The logarithmic exponent of finite Fourier transforms](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/intro.tex#L11-L59) considers $J$ finite abelian groups, each of order $N\ge2$. The field $K$ must invert $N$ and contain a primitive root of unity of order $\exp(G)$ for each group. Choose forward or inverse independently for each block of $T$. One gate forms $au+bv$ with arbitrary field constants. Gates may mix the blocks. With $h=JN$, $m=\log_2 N$, and any fixed $\epsilon>0$, the theorem gives

$$
ch\sqrt m\le C_K(T)\le C_\epsilon h(1+m)^{1/2+\epsilon}.
$$

The lower constant is absolute. The upper bound at $\epsilon=0$ remains open. For formal convolution the same exponents apply over every field in division-free arithmetic circuits. Formal multiplication gates on the way to a **linear** target afford only a constant-factor saving, since the linear part of $uv$ is $u_0v_1+v_0u_1$ for constant and linear components indexed by $0,1$.

### What the rectangle measures

Place two copies of a row index at the left corners $A,A'$ of a rectangle and two copies of a column index at the right corners $B,B'$. Weight each term by $M_{xy}$. Denote the value of this tensor by $P_M(L,W)$ for height $L$ and width $W$. At zero height we read matrix rank, at zero width support size, each through the logarithm times the remaining distance. With both dimensions positive, share the row label at $A,A'$ and the center, and similarly for the column label. The two center copies can be evaluated against $M$ locally. The Euclidean triangle formula gives the [upper bound](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex#L144-L172)

$$
P_M(L,W)\le m(L+\sqrt{L^2+W^2}).
$$

A permutation costs $m(L+W)$, the value of a single common label. A character table $H$ saturates the upper bound. The gap at width one is

$$
m\frac{L^2}{1+\sqrt{1+L^2}} .
$$

This quadratic term can be of constant size even when $L$ is only of order $1/\sqrt m$. To understand why the gap is exact one needs the behavior of a supporting linear functional at an equality case.

### Forcing the internal wire directions

The diagonal phase $C_H$ multiplies $(x,y)$ by $H_{xy}$. Fourier basis changes on one register turn it into a controlled translation. [Compose two phases](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex#L178-L232) with local basis changes. At the level of labels this allows

$$
(x,y)\longmapsto(x,y+x)\longmapsto(-y,x+y)\longmapsto(y,x+y).
$$

Relative to a swap, the extra translation diagonalizes by single-register changes. The resulting weighted swap has nonzero weights. Put its wires along two diameters of a unit circle. The weights and their inverses can be applied at the intersection, so it costs exactly $4m$.

A supporting linear lower bound on a sublinear functional assigns a vector to each site. These vectors sum to zero by translation invariance. Normalize by $m$. Each leg of dimension $N$ bounds its vector length by one, and contracting two legs requires opposite internal vectors. For the swap, equality in the bound forces every external vector to point along its radius. [Pull this support back through the composition](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex#L246-L312). The two tuples are

$$
(p,r,-a,-b),\qquad (a,b,-r,-p),\qquad a+b=p+r,\qquad |p|=|r|=1 .
$$

Grouping the column legs in the first phase leaves a tensor of rank at most $N$, with one term per row. The semiperimeter support bound puts $0,p,p-a$ in a disk of diameter one. Its center must be $p/2$, so $a$ lies in the same disk. Grouping the row legs in the second phase puts $b$ there too. Their midpoint $(p+r)/2$ is on the boundary. Strict convexity now pins both vectors to that midpoint. This is where the two connected phases give more information than the rank of either grouping.

[Extending the input sites](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex#L356-L391) to $Rp,Rr$ and including copies cancels the leading term in $R$. In the limit,

$$
2P_H/m\ge |A-A'|+|B-B'|+p\cdot(A-B')+r\cdot(B-A').
$$

The last two directions can be optimized independently, giving two diagonals and closing the rectangle bound.

### From a tensor functional to the number of states

The [robust theorem](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/intro.tex#L64-L89) allows the Zariski closure over $\overline K$ of sums of three matrices. One is implemented by $s$ scalar feedback states, with fan-in at most two and a unique solution. A second has rank at most $\beta h$. A third has at most $\eta h2^{\sqrt m/8}$ nonzero entries in total. For sufficiently small absolute $\beta,\eta>0$ the theorem still requires $s=\Omega(h\sqrt m)$.

Two ingredients explain the extra factor in this bound.

1. [Projection and elimination](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/quotient.tex#L14-L115) keep the rectangle gap visible after a small loss of dimensions. The column list $U=[I\ H]$ can be paired with itself at the center. With a symmetric identification of the group and dual, $U^\top U$ has diagonal blocks $I,NP$ for the inversion permutation $P$, and both off-diagonal blocks are $H$. A simultaneous rank correction across a batch can be eliminated with a total dimension loss controlled by its rank. Assuming a separate small correction in each block would miss the force of the batched result.
2. [A time coordinate](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/quotient.tex#L185-L239) turns feedback into a sparse expansion with one rank contribution per state. Give each state $d$ copies and use $R=I+D$ for a nilpotent Jordan shift $D$. In the cyclic basis $e_1,Re_1,\ldots,R^{d-1}e_1$, send the final basis vector to zero instead. The new shift $R_0$ satisfies $R_0^d=0$, and $R-R_0$ has rank one.

Indeed, for the lifted state solutions with $Z_S=I_s\otimes S$, subtraction gives

$$
(I-Z_R C')(V_R-V_{R_0})=(Z_R-Z_{R_0})(C'V_{R_0}+A').
$$

The right side has rank at most $s$. The nilpotent solution truncates all walks passing through at least $d$ states. Binary branching leaves at most $d2^{d-1}$ entries per row. Opposite scalings of input and output times degenerate the original triangular solution to $d$ copies of the target. [Comparing the budgets](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/quotient.tex#L241-L281) at a small constant times $\sqrt m$ for $d$ makes the expansion sparse enough while charging $s$ only once against $dh$ dimensions.

## An exact transform from mostly correct multipliers

The square root in the construction has a different origin. Consider $k$ simultaneously diagonalized operators with multipliers $q_j=\zeta^{k_j(\nu)}$, where $\zeta$ has order $\ell$. At each frequency $\nu$ we want $z=\prod_jq_j$. Assign all shifts $\beta\in(\mathbb Z/\ell\mathbb Z)^k$ evenly across a batch. At that frequency the least residues $b_j=(k_j+\beta_j)\bmod\ell$ are independent uniform digits across rows. Except on a fraction at most $1/(2k^3)$ their ordinary integer sum $c$ falls in a window $[u,v]$ of width $D=O_\ell(\sqrt{k\log k})$.

The [integer-coefficient predictor](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/repair.tex#L48-L115) uses

$$
L_t=[T^t]\,(1+T)^{-u}\prod_j(1+T)^{b_j},\qquad
p_\beta=\zeta^{u-\sum_j\beta_j}\sum_{t=0}^D(\zeta-1)^t L_t .
$$

When $c$ is in the window the formal product reduces to a polynomial of degree $c-u\le D$, so evaluation is exact. The coefficient of degree $t$ involves at most $t$ nonconstant digit factors per term. The digit indicators themselves have character expansions. These two facts let one compute the predictor by low-degree operations. They leave a routing problem. The wrong rows depend on frequency.

### Hermite repair

Suppose $W$ independent rows have known error support contained in $J$ of size at most $s$ at each frequency. Use a Vandermonde check matrix $H$ with $s$ rows. The ring must invert $\ell$ and have $W$ nodes with pairwise unit differences. Thus $H_J$ admits a left inverse. Passing $HPX,HX$ into spectral coordinates gives

$$
He=H\widehat{PX}-zH\widehat X,\qquad e_i=(p_i-z)\widehat X_i.
$$

This recovers the errors on $J$. Returning a correction to ordinary coordinates is harder, because a fixed lift $H^\top$ affects good rows too. [Make the prediction error vanish twice](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/repair.tex#L188-L239) by replacing $P$ with $g(P)$, where

$$
g(y)=y-\ell^{-1}y(y^\ell-1),\qquad g(y)-z=(y-z)^2D_z(y).
$$

The factorization follows from $z^\ell=1$, $g(z)=z$ and $g'(z)=0$. Choose $a$ so that $\widehat Z=H^\top a$ equals $D_z(p_i)e_i$ on $J$, possible by the transposed inverse. Return $a,za$ from the spectral table so that ordinary-coordinate lifts give $Z,FZ$. The output $g(P)X-PZ+FZ$ now has row error

$$
(p_i-z)\big(D_z(p_i)e_i-\widehat Z_i\big).
$$

The first factor kills every good row, the second every bad row. Only $2s$ table rows cross each way. The method requires the support to be known at each frequency. Sparsity of an unknown error would give a different decoding problem.

The cost of evaluating a low-degree expression still matters. The [finite saving](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/kernel.tex#L253-L299) uses rectangles of sources and destinations to share short transforms. For any fixed $\theta>1/2$ it produces finite $A,W,\sigma$ such that $W$ independent $Af$-digit transforms cost $\sigma$ calls along $f$-digit axes, plus fixed linear passes, with $\sigma/W<A^\theta$. Expanding extension coefficients in a basis multiplies both $\sigma$ and $W$ by the same degree. Recursion uses the strict inequality. The [binary perturbation result](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/binary.tex#L1-L38) applies to the constructed normalized even-digit Walsh circuits under a specified per-gate error model.

## Full integer products on tapes

[The logarithmic exponent of integer multiplication on tapes](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/intro.tex#L10-L50) constructs a single deterministic multitape machine returning all $2n$ bits of the product of two $n$-bit nonnegative integers. Its worst-case time is $n(1+\log n)^{1/2+o(1)}$ and it visits $O(n)$ cells. Each head moves at most one cell per step. The converse $\Omega(n\sqrt{\log n})$ at every sufficiently large length assumes variable-count Weak ETH, which excludes deterministic 3-SAT time $2^{O(v^{1-\delta})}$ times a polynomial in input length for any fixed $0<\delta<1$ on $v$ variables.

### Moving addresses and borrowing occupied cells

[Address interchange](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/interchange.tex#L1-L37) maps $(i,x,g,y,t)$ to $(i,y,g,x,t)$ with two $u$-bit fields at cost $O_\alpha(Vu^\alpha)$ for volume $V$ and each fixed $\alpha>1/2$. Splitting the fields into pairs gives commuting involutions with eigenvalues $\pm1$. This permits shifted counts and exact repair. Grouping streams with shared sources or destinations allows a single rearrangement to serve multiple operations.

Another cost arises when convolution needs many short transforms on coprime axes. Padding every axis separately can multiply the space overhead at each axis. The [occupied workspace construction](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/integers.tex#L154-L262) realizes $U_a\oplus I$ even when adjacent cells already contain data.

Write $T$ for the first $a$ coordinates and $P$ for projection onto $T$. A truncated chirp convolution on the smallest power of two $r\ge2a-1$ has uniformly bounded multipliers $\lambda_\xi$. With $J=64$, $\phi=\pi/(4J+2)$, set $z=\lambda_\xi\sin\phi$. Complete each scaled multiplier to a unitary

$$
\begin{pmatrix}
z&\sqrt{1-|z|^2}\\
\sqrt{1-|z|^2}&-\bar z
\end{pmatrix}.
$$

In dimension $2r$ the resulting unitary $V$ compresses to $PV|_T=\sin\phi\, U_a$. For an orthonormal basis $v$ of $T$ the projections of $Vv$ onto $T$ are mutually orthogonal and so are their remainders. Two reflections rotate each resulting plane by $2\phi$, giving

$$
B=[(2VPV^*-I)(I-2P)]^J V=U_a\oplus B'
$$

since $(2J+1)\phi=\pi/2$. The neighboring data have undergone an unknown unitary $B'$. Factor $U_a=D_1CD_3$ into phase diagonals and a circulant. Then $D_2=U_a C U_a^*$ is diagonal and

$$
(D_1\oplus I)B^*(D_2\oplus I)B(D_3\oplus I)=U_a\oplus I .
$$

The unknown action cancels through $(B')^*B'$. This is an exact identity at the level of ideal transforms. The [tape implementation](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/intro.tex#L132-L171) separately budgets precision to recover integer coefficients by rounding. It schedules effectively generated fixed-exponent algorithms on chunks small enough to keep a single linear space bound.

### Why correlated successful inputs still require independent wires

The lower bound goes through transposition of an $N\times N$ binary matrix, $n=N^2$. Group time into $N$-step epochs and cells into blocks of size $N$. In each epoch a head can visit its initial block and its two neighbors. Fixing the starting blocks gives a network of $O(N+T/N)$ vertices in time $T$, with edge widths $O(N)$. The number of coarse traces is only $2^{O(1+T/N)}$. One trace therefore works on a substantial set of inputs if the computation is fast.

For a successful input $W$ each bit $W_j$ appears at two terminals $a_j,t_j$. A source at $o$ can transmit local table choices $C_v(W)$. For total wire value $S$, the [paired terminal inequality](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/lower.tex#L120-L202) is

$$
\sum_j H(W_j\mid W_{<j})d(x_{a_j},x_{t_j})
\le S+\sum_v H(C_v(W))d(o,x_v).
$$

How can terminals bound conditional entropy without access to the conditioning prefix? Use $r$ repetitions of fixed joint type. Each prescribed prefix of the correct type has $M_j=2^{rH(W_j\mid W_{<j})+o(r)}$ possible next columns. Randomly color columns using about $M_j/r^2$ colors when the entropy is positive. The chance that a given prefix misses a given color is at most $e^{-r^2}$. This beats the exponential count of prefixes and colors. One can therefore realize any sequence of colors, while each terminal reads its color from its own column alone. Independent equality wires emerge after passing to types and dividing the value by $r$.

[Weak ETH excludes the expansion alternative](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/graphs.tex#L40-L85) of the [circuit argument](circuits.md). The resulting [placement](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/lower.tex#L64-L112) separates typical terminal pairs by about one, with mean squared edge length $O(1/\log P)$ for padded vertex count $P$. CAT(0) convexity gives a barycenter $o$ satisfying $2\mathbb E d(x_U,o)^2\le\mathbb E d(x_U,x_V)^2=1$ for independent uniform vertices. Together with scalar concentration, this lets the central source supply all rows for $n/\sqrt2+o(n)$. If the trace succeeds on a fraction at least $2^{-\rho n}$, the entropy chain rule gives demand $(1-\rho)n-o(n)$. For $\rho<1-1/\sqrt2$ a positive fraction remains, forcing

$$
\Omega(n)\le S=O(NP/\sqrt{\log P}),\qquad P=\Omega(N\sqrt{\log N}).
$$

The [last reduction](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/intro.tex#L212-L220) uses a constant number of products at the specified operand length $m$ for a transpose of side $\lfloor\sqrt m\rfloor$. The additional $O(m(1+\log\log(2m)))$ steps are lower order. This explains the quantifier over every sufficiently large length without assuming that running time is monotone.

---

[All chapters](../README.md#reading-order) · [← 42 · Depth-five circuits](depth-five.md) · [10 · Two kinds of error](arithmetic.md) →
