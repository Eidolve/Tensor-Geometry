# Two errors on the same tensor

Can a tensor of small ordinary spectral value reproduce a large shared index if only its parity is prescribed? A real approximation can hide enormous integers. A congruence can hide an enormous error in real norm. [Arithmetic tensor geometry, Parts I and II](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L430-L443) treats both effects on the same entries. The key quantitative variable is how many denominator digits can destroy the divisibility of a correction.

## The inequality and its inputs

Put leg holders at a finite set $S\subset\mathbb R^k$. For a nonempty $P\subseteq S$, let $D_P(q)$ share a single $q$-valued symbol among the sites in $P$. At each site group all factors it holds. For independent symbols put

$$
Y=\bigotimes_\nu D_{P_\nu}(q_\nu),\qquad
w=\sum_\nu\Delta(P_\nu)\log_2 q_\nu,\qquad
\Delta(P)=\sqrt{2\pi}\,\mathbb E\max_{x\in P}g\cdot x,
$$

where $g$ is standard Gaussian. Each ordinary logarithmic functional on a full Euclidean $k$-flat gives $Y$ the same value $w$. Write $\mathcal P_k(A)=\sup_H H(A)$ over these systems over either $\mathbb R$ or $\mathbb C$. Two such systems may disagree on an approximant $A$. Compatibility applies on the entire flat, including sites outside $S$.

Fix an even integer $D\ge2$, integers $B\ge0$, $Q\ge1$, and an entrywise decomposition

$$
Y=Z+L+G,\qquad Z\in D^{-B}\mathbb Z,\qquad G\in D^Q\mathbb Z .
$$

Define

$$
\epsilon=\|L\|_F/\|Y\|_F,\quad
\alpha=\log_2(1+3\epsilon),\quad
\beta=\frac{B}{B+Q},\quad \theta=1-\alpha-\beta,\quad
K_A=\max(0,\mathcal P_k(A)-w),\quad K_0=0.
$$

For $\theta>0$ the [two-error theorem](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2064) gives

$$
\boxed{\theta(w-\mathcal P_k(Z))\le
\alpha K_L+\beta K_G+\Delta(S)\mathsf h(\theta,\alpha,\beta)} ,
$$

with $\mathsf h(p)=-\sum_i p_i\log_2 p_i$ and $0\log_2 0=0$. A common upper bound on either excess $K$ follows by sending all legs to one center, preparing the tensor there, and minimizing over the center. It is

$$
\min_o\sum_\nu\log_2 q_\nu\sum_{x\in P_\nu}\|x-o\|-w.
$$

Set $B=0,D=2,Q=1,L=0$. Every integer $Z$ congruent to $Y$ modulo two satisfies $\mathcal P_k(Z)\ge w$, regardless of its entry sizes. At the other extreme, when $G=0$, the theorem permits arbitrary real or complex $Z,L$ and takes $\beta=0$. The proof initially assumes a modular spectral flat of dimension $k$. The [dimension induction](modular-flats.md) then supplies it.

## The volume argument on one cut

Flatten across a partition of $S$. Every shared index crossing the partition must match across its sides. Deleting inconsistent rows and columns leaves disjoint copies of $I_r$ where $r$ is the product of the crossing alphabet sizes. At least one such block satisfies $\|L_0\|_F\le\epsilon\sqrt r$. Set $U=I_r-L_0=Z_0+G_0$ and $s=\operatorname{rank}U$. Since $L_0$ acts as the identity on $\ker U$, we have $s\ge(1-\epsilon^2)r$.

Here is the [minor calculation](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L433-L518) in radix $D$. Assume $\epsilon<1$. Choose a nonzero minor $m$ of order $s$. If the flattening of $Z$ has rank $R$, any term in the row expansion of this minor with more than $R$ rows from $Z_0$ vanishes. A surviving term with $j$ such rows is divisible in the fractional lattice by $D^{Q(s-j)-Bj}$. Every term lies in the same coarser lattice for $j=R$. On the other hand the minor matrix has Frobenius norm at most $\sqrt s+\epsilon\sqrt r$. Apply the arithmetic-geometric mean inequality to its squared singular values.

$$
D^{Qs-(B+Q)R}\le |m|\le (1+\epsilon\sqrt{r/s})^s.
$$

This yields, when the numerator below is positive,

$$
R\ge (1-\epsilon^2)r\,
\frac{Q-\log_D(1+\epsilon/\sqrt{1-\epsilon^2})}{B+Q}.
$$

The denominator contribution already has the form $B/(B+Q)$. The small error enters through a Euclidean volume estimate. The later many-site proof uses a different estimate, which explains its different dependence on $\epsilon$.

### Why integrating the cuts fails under addition

Project onto a line and integrate the log rank over threshold cuts. For $Y$, a symbol contributes over exactly the interval between its extreme projections. Averaging with the width normalization recovers $w$. The difficulty appears when different summands are expensive on different cuts.

[On three collinear sites](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L561-L581) at $0,1,2$, put a $d$-dimensional wire on the first interval and a second tensor consisting of such a wire on the last interval. Each integrated log rank is $\log_2 d$. Their global direct sum has integrated log rank $2\log_2(d+1)$. Its excess over the larger input value grows without bound. A functional on the whole flat assigns at most $\Delta(S)\log_2 2=2$ for the selector between these terms. Getting the maximum **outside** the integral is what allows the later bounds on sums of alternatives.

## First amplification, from many accurate digits to a modular comparison

The [modular preorder](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L925-L988) asks for local dyadic maps on sufficiently large powers with arbitrarily small selector rate and arbitrarily high fixed accuracy rate. Heights and denominator exponents must grow at most linearly in the power. The residual splits into an integer array divisible by a large power of two and an entrywise tiny array. For composition one fixes the height cost of the outer maps before choosing the inner accuracy.

At fixed terminals with at least two sites, an ordinary spectral point $f$ can give distances other than the prescribed ones. Its distortion is measured by

$$
t_f=\max_{P\subseteq S,\ |P|\ge2}
\frac{\log_2 f(D_P(2))}{\Delta(P)}.
$$

A terminal bound $c$ means $\log_2 f(A)\le t_fc$ for every ordinary $f$. In particular $t_f\ge1/\Delta(S)$ by the full selector. Let $Y_m$ have $O(m)$ label bits in total. The [high-precision reduction](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1455-L1512) states that if $A_m$ has terminal bound $c_m$ and

$$
Y_m=A_m+P_m+N_m,\quad
P_m\in D^{\lceil\lambda_m m\rceil}\mathbb Z,\quad
\|N_m\|_\infty\le D^{-\lambda_m m},\quad
D^{h_m}N_m\in\mathbb Z,\quad \lambda_m\to\infty,
$$

then $c_m+\Delta(S)\log_2(2+h_m)\ge w(Y_m)-o(m)$. With only a $2^{-\omega(m)}$ entrywise error one can drop both the denominator condition and its cost.

The denominator matters. For $J=2^m$, $a=D^{m^2}$, approximate $I_J$ by $A_{ij}=a^{i-j}$. This outer product is correct on the diagonal. Below it the entries are divisible by $D^{m^2}$, above it they are at most $D^{-m^2}$. The required clearing exponent is $h_m=m^2(J-1)$. Its logarithm has leading term $m$, enough to account for losing the full wire value at unit distance.

### Simultaneous comparison for ordinary functionals

Suppose the bound fails by a linear amount. Pass to a subsequence with label rates $\rho_P$ and denominator logarithm rate $\ell$. Choose $s>\limsup c_m/m$ and $\xi>0$ within the gap so that

$$
s+(\ell+\xi)\Delta(S)<\sum_P\rho_P\Delta(P).
$$

At large fixed block size $a$ round the target bit rates slightly down to a tensor $T$. Its $\lfloor m/a\rfloor$ powers can be cut out of $Y_m$. Take the source

$$
X=\bigoplus_{P\subseteq S,\ |P|\ge2}
D_P(2^{\lceil as/\Delta(P)\rceil}),\qquad
X'=X\otimes D_S(2^{\lceil a(\ell+\xi)\rceil}).
$$

For each $f$, the summand attaining $t_f$ suffices to give $\log_2 f(X)\ge as\,t_f$. The number of summands depends only on $S$. At a modular flat, even $X'$ has strictly smaller value than $T$. Thus [ordinary comparison](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1513-L1570) gives every approximation, and a modular comparison from $X'$ to $T$ would contradict that strict gap.

### How the logarithm controls the denominator

[The lifting argument](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1571-L1698) fixes a large block length $n$ and then takes $b$ copies. Write $T^{\otimes n}=P+Z_0$ with $Z_0=A+N$ integral. Fix a desired divisibility exponent $\lceil Mnb\rceil$ and a small fraction $\delta$ of blocks affordable by coordinate expansion. Ordinary strict comparison does not bound the size of the local maps. First freeze a sufficiently large finite batch of maps, repeat it, and handle a bounded remainder. This gives exponential size control. Digit expansion separates integer matrices of bounded entries from powers of $D$. The largest positive exponent is fixed before choosing how far to round toward negative exponents.

1. Expand $(P+Z_0)^{\otimes b}$ while $Z_0$ is integral. Discard terms whose $P$ digits already give the required divisibility. Each $P$ contributes at least $\lambda_n n$ digits, so fewer than $\delta b/2$ such positions survive for large $n,b$. Counting their exponent lists by weak compositions costs at most $\binom{\lceil Mnb\rceil+b}{b}$ choices per position set, independently of the size of $P$.
2. Split remaining positions into $A+N$, processing the $A$ groups. A resulting term has the form $D^dU\otimes N^{\otimes l}$, where $U$ is integral of size at most $D^{c'nb}$ for a fixed $c'$. If at most $\delta b$ positions in total are exceptional, supply them directly. Otherwise $l>\delta b/2$. For $d\le(M+2)nb$, the factor $D^{-\lambda_n nl}$ makes the term tiny.
3. For larger $d$ expand $N=Z_0-A$ again. Set $R=\lceil4+4h_n/n+4/\delta\rceil$ and $r=\lceil b/R\rceil$. Fewer than $r$ copies of $A$ consume at most $h_n(r-1)\le nb/4$ digits, so divisibility wins. In all other cases at least $r$ more positions can be processed. After at most $R+1$ generations there is nothing left to process.

Recording a new subset at every generation would cost order $Rb$ bits. Each position is processed only once. Store its first processing generation and the branch at that time. Unfinished positions have followed the unique surviving path up to that generation. Including partial histories costs at most

$$
b\log_2(2R+3)+b+O_n(\log b)
\le b\log_2(2+h_n)+O_\delta(b)+O_n(\log b).
$$

The additional full selector in $X'$ contributes the leading term. Choose $\delta$ small, then $n$ large, then $b$ large. Round only the retained maps to dyadics. Even $D$ ensures that the separately discarded multiples remain divisible by the required powers of two. Bounded remainders extend the comparison to all sufficiently large powers.

## Second amplification, from a fixed error to many accurate digits

This time the order of expansion reverses. A large divisible array can nearly cancel the entire approximant, so splitting it off before the norm estimate could make that estimate useless.

### Recovering the value from the boundary

Let a signed boundary tensor have $0,\pm1$ entries, with $O(N)$ bits in total. For almost every direction $g$ suppose a set of legs $I_g$ of widths $r_j$ gives a bijective projection of the support onto all assignments to those legs. Hence $\sum_{j\in I_g}r_j=a$ is the log support size. In the [boundary argument](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1700-L1998) the directional rule is constant on finitely many polyhedral chambers. Normalize the rotation-invariant measure $\sigma$ so that integrating the support function gives $\Delta$. Define

$$
\Phi=\int\sum_{j\in I_g}r_j\,x_j\cdot g\,d\sigma(g).
$$

An upper bound $M$ on the approximate tensor, valid at every nonexpansive image of these terminals, must be at least $\Phi-o(N)$ at high precision with $\log_2(2+h_N)=o(N)$.

To see the sign of $\Phi$, choose a polytope with vertices $v$ exposing the corresponding chambers, refining the chambers as needed. Replicate leg $j$ at $Hv+x_j$ for all $v$, with $H$ large. This placement is midway between two useful layouts. At $2Hv$ share an entire support address of $a$ bits. At $2x_j$ use the approximant and copy locally. The integer midpoint construction gives net cost $H\Delta(\{v\})a+M$ up to arbitrarily small linear losses, where $\{v\}$ denotes the full vertex set. The construction uses exterior multiplication and contraction, $D_jL_i+L_iD_j=\delta_{ij}I$. Each branch uses the approximant at most once. The resulting integer linear maps preserve divisibility and have only exponential amplification in $N$.

Now copy leg $j$ only to those outer points $(H+1)v$ requesting it. The extra width in a generic direction exposing $v$ tends to $\mathbf1_{j\in I_g}(v-x_j)\cdot g$ as $H$ grows. After integration the total contribution is $\Delta(\{v\})a-\Phi$ up to small losses. Each outer point can decode the support address. Correct the sign once, then remove the original indices. The resulting full address has high-precision lower bound $(H+1)\Delta(\{v\})a-o(N)$. Subtract the two contributions to obtain the stated flux bound.

### A network with the same support visible from every direction

[Auxiliary wires](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2066-L2139) extend the flat bound to nonexpansive images. A fixed distance loss on any tested pair can be multiplied until it dominates the possible increase in value. If no loss occurs on an increasingly dense family, compactness recovers an isometric copy of the full flat. The wire terms added to the ideal target and to the upper bound will cancel.

With $r$ augmented sites, put one tile at each $o\in[R]^r$. Map basis vectors by $\pi(e_x)=x$ and place port $(\nu,x)$ at $\pi(o+e_x)/R$. At lattice point $y$, impose a sum-zero check modulo $q_\nu$ on the symbols arriving from the neighbors $y-e_x$. Missing neighbors provide boundary legs. For generic $g$ choose the site $x_\nu$ maximizing $x\cdot g$ on $P_\nu$. The check recovers this symbol from the others. Its other neighbors have larger projected tile coordinates, so a decreasing sweep gives a unique extension. A shared symbol determines all its copies. Signed permutations on ports preserve this property.

Run $t=R^3$ replicas. Boundary scale $N=tR^{r-1}$ and volume $n=tR^r=RN$ now differ by an unbounded factor. In the [flux calculation](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2141-L2224), all terms linear in $g$ vanish on integration. Each symbol contributes its maximum projection times $\log_2 q_\nu/R$ per tile. Thus the boundary flux is $Nw_*$, with $w_*$ the augmented ideal value.

### The origin of the two thresholds and the entropy term

Choose $l>\alpha$, $u>\beta$ with $l+u<1$. First expand $Y=L+(Y-L)$. Random independent signed permutations diagonalize and average the local squared gain. For a tile matrix $V$ with input dimension $d_{\mathrm{in}}$ the expected Gram matrix becomes $\|V\|_F^2 I/d_{\mathrm{in}}$. In the sweep order the ideal and check gains are one. The root mean square gains for $L$ and $Y-L$ are at most $\epsilon$ and $1+\epsilon$. For $A=O(N)$ boundary input bits, the [root mean square norm of the discarded sum](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2226-L2287) is bounded by

$$
2^{A/2}\sum_{j>ln}\binom nj\epsilon^j(1+\epsilon)^{n-j}
\le 2^{A/2}\big[2^{-l}(1+3\epsilon)\big]^n.
$$

Insert $2^{j-ln}\ge1$ to obtain this particular constant three. Some deterministic choice attains the bound. The bracket is strictly below one, hence this error is $2^{-\omega(N)}$. Only now expand $Y-L=Z+G$. More than $un$ copies of $G$ give exponent at least $(uQ-(1-u)B)n$, positive by the choice of $u$. The norm error has clearing exponent at most $Bn$, whose logarithm is $o(N)$.

[Group by counts at each lattice site](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2289-L2373) before contracting. At proportions $p=(p_Z,p_L,p_G)$, one selector of at most $t\mathsf h(p)$ bits specifies the ordering of the replicas. Concavity of entropy controls the average using global proportions. If $d=w-\mathcal P_k(Z)>0$, the resulting value per tile before spatial scaling is bounded by

$$
w_*-p_Zd+p_LK_L+p_GK_G+\Delta(S)\mathsf h(p)+o_\delta(1)
$$

with the final slack made arbitrarily small by the wire tests. Divide the compensation terms by $p_Z=1-p_L-p_G$. Each ratio increases with either error fraction. For example,

$$
p_Z^2\partial_{p_L}(\mathsf h(p)/p_Z)
=-(1-p_G)\log_2p_L-p_G\log_2p_G\ge0.
$$

If the claimed theorem failed strictly, the fractions $l,u$ could be chosen close enough to the two thresholds to retain a fixed saving even at the worst proportions. After scaling, the saving is $\Omega(N)$. Snapping boundary terminals to a sufficiently fine fixed grid preserves a positive fraction of it. Summing over the count tables adds only $O(R^r\log(t+1))=o(N)$. This contradicts the flux bound. The use of a common logarithmic functional for a sum is exactly where integrated cut ranks would have failed.

---

[All chapters](../README.md#reading-order) · [← 09 · Fourier transforms and tapes](fourier.md) · [11 · Modular flats](modular-flats.md) →
