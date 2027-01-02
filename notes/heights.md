# A prime can meet a divisor many times. Why count it once?

For coprime positive integers $A+B=C$ write $H=\log C$ and $R=\log\operatorname{rad}(ABC)$. The difference between a height and a truncated count lies in what happens when $p^e$ divides one term. A valuation sees $e\log p$. A radical sees $\log p$. A proof that turns the former into the latter must recover $(e-1)\log p$ somewhere else.

Six OpenAI manuscripts isolate different ways to do this. The two December 11 arguments for $abc$ use Witt-coordinate vanishing and logarithmic tangent vectors. The December 14 manuscripts develop simultaneous comparison, spectral heights and explicit estimates for particular multiplicities. The later formalism helps explain earlier design choices. The earlier proofs have their own comparison steps.

| Question | Source and decisive calculation |
|---|---|
| Can different primes and scales use compatible measurements? | [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L123-L245) constructs a law on local functionals. |
| What does the measurement cost on a marked line? | [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L663-L859) subtracts contacts between frequencies on a common input. |
| How can we use a different integral matrix at each place? | [The abc conjecture](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L3658-L3716) bounds the loss due to this choice independently of the number of alternatives. |
| How can we bound one prescribed point? | [Vojta's conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1345-L1409) simulates a difference of probes at many auxiliary primes. |
| Which exponents prevent a uniform estimate for full numbers? | [Beal's conjecture and primes of order three](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L113-L166) measures the same triple on two covers. |
| How can a first derivative enter a truncated count? | [The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L1357-L1416) reads a value and the first coefficient of a local lift. |

The theorem statements and bounds below refer to these manuscripts. Logs are natural. The notation for primes occurring exactly once is kept separate from the notation for primes occurring exactly three times.

## One random local choice must work for many measurements

Let a tensor carry a point of the plane on each leg. At one point the legs can be grouped, so contracting two of them is an allowed local operation. At distinct points, separate maps to scalars have rank-one coefficient arrays and cannot perform that contraction in dimension greater than one.

For an additive valuation $\mathrm{val}$ the [rules for a local functional $\Pi$](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L123-L189) give $\Pi(c)=-\mathrm{val}(c)$ on scalars, additivity on products and monotonicity under integral maps at each point. Direct sums on the full site set $S$ have value

$$
W\log\sum_i\exp(\Pi_i/W),\qquad
W=\tfrac12\operatorname{perim}\operatorname{conv}S.
$$

At $W=0$ use the maximum. The direct sum keeps distinct blocks at every site. On two sites distance $d$ apart, two blocks of equal value add $d\log2$ to that value.

The [simultaneous theorem](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L245) fixes a homogeneous geometric functional $H_{\mathrm{geom}}$ for the trivial valuation on $\overline{\mathbb Q}$. For each prime $p$ there is a probability law on pairs $(v,P_1)$. On every number field $K$ the induced place above $p$ has probabilities $n_v=[K_v:\mathbb Q_p]/[K:\mathbb Q]$. On one draw use

$$
P_\lambda(T;\mathbf x)=\lambda P_1(T;\mathbf x/\lambda),
\qquad \mathrm{val}_\lambda(c)=-\lambda\log|c|_v .
$$

For every nonzero integral placed tensor and every positive scale, with $\mathcal L_\lambda(T)=H_{\mathrm{geom}}(T)-P_\lambda(T)$, the result is

$$
\mathcal L_\lambda(T)\ge0,\qquad
\sum_p\mathbb E_p\mathcal L_\lambda(T)
\le \frac{\lambda}{[K:\mathbb Q]}\sum_{\sigma:K\hookrightarrow\mathbb C}
\log\|\sigma T\|_F.
$$

The first inequality holds on the entire support. The sum in the second takes expectations. This permits subtraction of successive readings on the *same* local realization before averaging. The [compactness argument](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L698-L817) passes down finite field restrictions and closed constraints on supports. For the sum, first pass to the limit on a finite prime set, then enlarge this set using nonnegativity.

For a nonzero algebraic integer, the product formula gives equality. A more informative example has $T=\operatorname{diag}(1,p^m)$ on two sites distance one apart. At $p$ the loss is $\log(2/(1+p^{-m\lambda}))$. Its entries have gcd one, yet the loss is positive. Relative attenuation of one summand survives normalization by the common divisor.

### A query resolved into angles and frequencies

[Encode $x$](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5259-L5330) by $c_i=(ux)^i$ in the valuation ring with $\mathrm{val}(u)=s>0$. The identity $c_{i+j}=c_i c_j$ allows duplication by linear reindexing. The diagonal of the array of two queries reads their product at the sum of their scores. The complete weighted diagonal at distance $d>0$ has value

$$
b_d(s)=d\log\sum_{i\ge0}e^{-is/d}=-d\log(1-e^{-s/d}).
$$

Here $i$ is an integer index. The [Bose law](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5808-L5831) resolves this total. For a query at $B$, baseline $A$ and sector $I$ its capacity in a local limit system is

$$
\int_{\arg\xi\in I}\big(\xi\cdot(B-A)-s\big)_+\,d\nu(\xi).
$$

Why does knowing the total over all directions suffice? Arc capacities $F_I(v)$ add under subdivision and are monotone when every projection in the arc increases. Take the radial Mellin transform $\int_0^\infty t^{-\alpha}F_I(tv)\,dt/t$ for nonintegral $\alpha>1$. Exponential decay at zero and $O(t\log(2t))$ growth at infinity give convergence. Homogeneity of the transform and projection monotonicity on shrinking arcs produce the angular kernel $(\cos\theta)_+^\alpha$. Its Fourier coefficients obey

$$
c_j=\int_{-\pi/2}^{\pi/2}\cos^\alpha\theta\cos(j\theta)\,d\theta,\qquad
(\alpha+j+2)c_{j+2}=(\alpha-j)c_j .
$$

Integrate the derivative of $\cos^{\alpha+1}\theta\sin((j+1)\theta)$ to get the recurrence. Both starting coefficients are positive. Nonintegral $\alpha$ prevents termination. Thus rotation invariance of the total forces a uniform angular measure after transformation. [Mellin uniqueness](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5823-L6028) recovers the individual capacities. For a common baseline the [profile calculus](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L6132-L6215) evaluates the increment of reading $g$ after $f$ as $\int(g-f)_+\,d\mu$. Summing the two orders gives $\int|g-f|\,d\mu$.

### A harmonic mean in multiplication

For independent fresh variables uniform on the whole ring at every finite index, tapped at zero, let their sector masses be $\omega_i>0$. Choose $m_i>0$ summing to one and $m_1I_1+m_2I_2\subseteq J$ in the paper's sector coordinates. For a height-$T$ window on $J\times(A,B)$ with $0<A<B$, [the product reading gains at least](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8613-L8644)

$$
\frac{T\log(B/A)}{m_1/\omega_1+m_2/\omega_2}.
$$

Two calculations explain the denominator. With $r=r_1+r_2$, completing the square gives

$$
\frac{r_1^2}{m_1}+\frac{r_2^2}{m_2}-r^2
=\frac{(r_1-m_1r)^2}{m_1m_2}.
$$

Piecewise linear approximations to the quadratic profiles isolate the difficult region near $r_i=m_i r$. Within a radial cell the [monomial count](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9058-L9105) uses independent geometric degrees $G_i$ starting at zero with means $A_i$. For positive integer exponents $a_i$ the number of whole monomials that fit has mean

$$
\mathbb E\min_i\lfloor G_i/a_i\rfloor
=\sum_{k\ge1}\prod_i\left(\frac{A_i}{1+A_i}\right)^{ka_i}
=\frac1{\prod_i(1+1/A_i)^{a_i}-1}.
$$

For two first powers this is $A_1A_2/(1+A_1+A_2)$. In a cell $(l,h)$ put $\Delta=1/l-1/h$ and let $A_i/b\to\omega_i\Delta/m_i$. Divide the count by $b$ to get $\Delta/(\sum_i m_i/\omega_i)$. Equivalently substitute $R_i=m_i r$ in [the continuous bound](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8691-L8722)

$$
\int \frac{rT(r)}{\sum_i R_i(r)^2/(\omega_i R_i'(r))}\,dr .
$$

That gives $dr/r$ and the stated constant. The independence requirement enters the product of tails above. With correlated inputs even this finite calculation changes.

## The projective line as a calculation with pivots

Fix a finite Galois extension $E/\mathbb Q$ of degree $e$, $L\in\mathrm{SL}_2(\mathbb R)$ and $\nu_v=-\log|\cdot|_v$. For a nonzero row $x$ the [height](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L678-L723) is

$$
h([x])=e^{-1}\sum_\tau\log\|\tau(x)L\|_2-\sum_v n_v\min_i\nu_v(x_i).
$$

Scaling a row cancels by the product formula. Each finite place has a basis $\alpha_v,\beta_v$ of rows in $\mathrm{GL}_2(\mathbb Z)$ and a nonnegative weight $w_v$ on the first line, nonzero at finitely many places. A compactly supported nonnegative integer step function $a(u)$ prescribes orders at positive frequencies. A step function $P(u)$ marks lines where $a>0$. Set $dB=du/u$, $dR=du/u^2$. Place $n_vw_v$ on the flag line and distribute $a(u)dR$ evenly over conjugate marks. Stability requires every line to carry at most half the combined mass.

### The cost of measuring two frequencies on the same input

At $v\mid p$ write each frequency uniquely as $z=p^su$ with $1\le u<p$. The [Witt ring construction](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L724-L805) uses maps $\theta_s=\theta\varphi^s$ with kernels $\xi_s A$ and Teichmüller shifts $T_x$ with $\nu(\theta_s T_x)=p^s x$. For a fixed $u$ the common input column $y$ obeys

$$
\alpha_v y\in T_{uw_v/2}A,\qquad
\beta_v y\in T_{-uw_v/2}A.
$$

A single isolated reading with mark $[\alpha_v+t\beta_v]$, $\nu_v(t)\ge0$, has minimum valuation $\min(zw_v/2,\nu_v(t)-zw_v/2)$. For finite $\nu_v(t)$ the best balance is $zw_v=\nu_v(t)$. Larger weight starts to amplify the second direction too much.

For higher order, lift a primitive mark row to $\lambda_s$ in the appropriate quotient. Impose all earlier readings as kernel conditions. At order $j$ take the minimal nonzero output valuation $m_{s,j}$ of $\theta_s(\lambda_s y/\xi_s^j)$. The lower orders make division well defined. The total gain subtracts repeated contact on a single scalar.

$$
G_v=\int_{[1,p)}\sum_s p^{-s}\sum_{0\le j<a(p^su)}m_{s,j}(u)\,dR(u)
-\frac{\log p}{2}\sum_{k\ge1}\int a(z)a(z/p^k)\,dR(z).
$$

The factor $p^{-s}$ follows from the measure change. For $a=\mathbf1_{[1,T)}$, overlap exists only for $p^k<T$, giving $p^{-k}-T^{-1}$ for that integral. Counting the positions separately misses exactly this correction.

The [absolute spectral height inequality](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L806-L859) reads

$$
\sum_v n_v(G_v-w_v h(\alpha_v))
\le\int a(u)h(P(u))\,dR(u)+\tfrac12(C_P(a)+D_P(a)).
$$

The two archimedean terms have different symmetries. For each constant interval let $[l,h]$ be its reciprocal interval, $F(x)=x\log x$ with $F(0)=0$, and $K_I=F(h)-F(l)-F(h-l)-(h-l)(\gamma+\log(2\pi))$. Then

$$
\begin{aligned}
C_P&=\tfrac12\sum_I a_I^2K_I-\tfrac12\sum_{\{I,J\}}\epsilon_{IJ}a_Ia_J
\int_{I\times J}\frac{dB\,dB'}{|u-u'|},\\
D_P&=\tfrac14\iint\eta(u,u')\frac{a(u)a(u')}{u+u'}\,dB\,dB'.
\end{aligned}
$$

Count each unordered pair once in $C_P$ with sign $+1$ for equal marks and $-1$ otherwise. Integrate over the entire square in $D_P$ with sign $-1$ precisely when every complex conjugation sends the first mark to the second. Split an interval into adjacent reciprocal lengths $b,c$. Its self-term before the factor $a_I^2/2$ increases by $F(b+c)-F(b)-F(c)$. Since $F''(x)=1/x$, this equals the integral of $1/(x+y)$ over $[0,b]\times[0,c]$. The new equal-mark cross term cancels it. Thus inserting an arbitrary subdivision cannot change the answer.

### Why half the mass is the threshold

In the [optimal metric theorem](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1316-L1410) take a conjugation-invariant list of rows $z_i$ with masses $m_i$, total $M>0$, $p_i=m_i/M$ and $d_{ij}=|\det(z_i,z_j)|$. Assign probabilities $q_{ij}$ to unordered nonparallel pairs with incidences $\sum_jq_{ij}=2p_i$. A line of mass greater than $M/2$ cannot have all its incidence matched. Otherwise put arcs of lengths $p_i$ around a circle, keeping equal lines consecutive. A random antipodal pair almost surely meets different lines and gives the required marginals.

$$
\inf_{L\in\mathrm{SL}_2(\mathbb R)}\sum_i m_i\log\|z_iL\|
=\tfrac M4\max_q\sum_{i<j}q_{ij}\log\frac{4p_ip_jd_{ij}^2}{q_{ij}} .
$$

Omit zero summands. Put $b_i=z_iL/\|z_iL\|$, $S=\sum_i2p_i b_i^*b_i$ and $r_{ij}=4p_ip_j|\det(b_i,b_j)|^2$. The determinant expansion gives $\sum_{i<j}r_{ij}=\det S\le1$ since $\operatorname{tr}S=2$. Jensen applied to $\sum q_{ij}\log(r_{ij}/q_{ij})$ yields the lower bound. Conversely append $(\det S)^{1/4}S^{-1/2}$ along a minimizing sequence. Jensen bounds the objective change above by $(M/4)\log\det S$, forcing $\det S\to1$ and $S\to I$. Now $\sum_jr_{ij}=4p_i(1-b_i S b_i^*/2)\to2p_i$. Taking a subsequential limit gives an admissible $q$ and the reverse bound. This argument still works when the infimum is approached only by degenerating metrics.


## Two ways to prove an abc bound

The [direct argument](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L116-L157) forbids many widely separated triples with small radical. The [single-target argument](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L7888-L7911) applies to one prescribed triple. It borrows a Witt dimension estimate from the first paper. The first paper cites this second construction for its explicit threshold. The relevant dependencies are between particular lemmas.

### From repeated factors to integral probes

Suppose $1\le A\le B$ and $R\le(1-\eta)H$. In the three directions $X_1,X_2,X_1+X_2$, aim to gain roughly $(e-1)/2$ orders at a prime of multiplicity $e$. After weighting by $\log p$ and summing, the ideal local gain less the archimedean cost becomes

$$
\frac{\log A+\log B+\log C-R}{2}-\frac{H+\log A}{2}
=\frac{\log B-R}{2}\ge\frac{H-R-\log2}{2}.
$$

Retaining $\log A$ in both terms makes the argument work even when $A$ is tiny. The strict margin accommodates the losses in the [integer matrix construction](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1435-L1583).

For Witt vectors of length $s$, give slots weights $1,p,\ldots,p^{s-1}$. Put $P=p^{s-1}$, $D=TP$. Under the [simultaneous vanishing lemma's hypotheses](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L981-L1018), a bounded list of coordinate systems and points with distinct base ratios allows a bounded exceptional set of targets. At every remaining target one can choose a nonvanishing polynomial of degree at most $D$ with directional degree at least $(1/2-\epsilon)D$ in every monomial in each chosen system. On substituting $X=G^eZ'+\Delta$, every coefficient through weight $\rho D$ in $\Delta$, with $\rho=\epsilon/(400s)$, is divisible by $G_0$ to order at least

$$
\left(\frac{e-1}{2}-2\epsilon e\right)D .
$$

The substitution multiplies directional degree by $e$. The positive slots can absorb only part of that degree after exceptional monomials are removed using the [dimension estimate](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1019-L1210). The remaining weight must go into $G_0$. A translation can leak from high slots straight to low increment weights. For instance the addition polynomial for slot two contains $-z_0^{p-1}\Delta_0$. Thus knowing divisibility at the center alone gives insufficient control.

Group integer factors by multiplicity up to a cutoff $E$, splitting larger exponents into groups. This costs at most $\sum_\ell \log A_\ell/E$ in the logarithmic count. Writing the grouped factors in radix $\lceil e^{H/k}\rceil$, and treating both the digits and radix as variables, produces small coordinates and polynomial factors $g_{\ell e}$. Put $J_0=\lfloor\rho T\rfloor$. The retained divisor has the form

$$
h_\ell=\prod_e g_{\ell e}^{\max(0,\lfloor T((e-1)/2-2\epsilon e)_+\rfloor-2J_0)} .
$$

The $2J_0$ deduction accounts for the move to ordinary Taylor variables. Reading coefficients can still cost another $J_0$ orders.

The [finite obstruction](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L769-L817) concerns sufficiently many inputs $z_i$ with separated heights $H_{i+1}\ge\Lambda H_i$. For large allowed $T$ they have integral full-column-rank probes $S_{i,\ell}$ supported on disjoint row blocks, with polynomial row count in $T$ for the fixed list, bounded aspect ratio, bounded archimedean size and a strict negative sum of placewise minimum log norms. For arbitrarily large suitable primes the same polynomial matrix $G$ must satisfy, through Witt weight $\rho TP$,

$$
G(S_{i,1}-S_{i,\ell})\equiv0\ \text{at every }z_i,\qquad
GS_{i_*,1}\equiv I\ \text{at }z_{i_*}.
$$

It may depend on the target $i_*$. At one label the disjoint blocks permit separate left inverses. Simultaneous vanishing at all the other labels removes that freedom. [Polarization](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1863-L1925), [decoding](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2312-L2379), [transport](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2638-L2689) and [assembly](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L3090-L3155) are the intermediate steps that turn these polynomial conditions into a tensor comparison.

### Why minimizing over matrices separately at each place works

Take $X=E_v+Y_v$ at each place from a finite list, $X,E_v\ne0$. In the [placewise choice proposition](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L3592-L3716) the local norms $F_v$ satisfy

$$
\sum_v n_v\log F_v(E_v)\le-\sigma h,\qquad
\max_{A=E,Y}\sum_v n_v\log^+F_v(A_v)\le10h,\qquad h>2\log2/\sigma .
$$

Set $\alpha=\sigma/[2(\sigma+20)]$. In $(E_v+Y_v)^{\otimes m}$ collect the terms with at most $\alpha m$ copies of $Y_v$. Their summed weighted log norm per copy is at most $-(1-\alpha)\sigma h+20\alpha h+\log2=-\sigma h/2+\log2<0$. Only archimedean places contribute the factor $2^m$ for summing.

Write $\mathcal H$ for the geometric logarithmic functional, $w>0$ for width and $u=\exp((\max_v\mathcal H(Y_v)-\mathcal H(X))/w)$. The sum rule applied to $E_v=X-Y_v$ bounds the normalized exponential value of $E_v$ by $1+u$. For the remaining terms $Z_v$,

$$
e^{(\mathcal H(Z_v)-m\mathcal H(X))/w}
\le \sum_{j>\alpha m}\binom mj(1+u)^{m-j}u^j
\le [(1+3u)/2^\alpha]^m.
$$

The final bound multiplies each term by $2^{j-\alpha m}\ge1$. A base strictly below one would give a geometric deficit alongside a negative norm sum, excluded by the paper's height lemma. Therefore

$$
\mathcal H(X)\le\max_v\mathcal H(Y_v)+w\log\frac{3}{2^\alpha-1}.
$$

The loss is independent of the number of choices. That precise feature matters in the next step.

### Four sites create a strict gap

Place $A=(-1,0),L=(0,t),M=(\ell,t),T=(\ell+G,0)$, reusing $A$ here as a site. Stack transported probe differences with the term label visible only at $M$. The [stack bound and averaging](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4279-L4405) give a step from $U$ to $U'$ with $\mathcal H(U')-\mathcal H(U)\le1/m_*$. Write $H_0=\mathcal H(U)$ and $C$ for the new first probe with transport. For $1\le m\le m_*$ form

$$
X_m=\sum_{k=1}^m e_k^{(M)}\otimes U^{\otimes(k-1)}\otimes C\otimes U^{\otimes(m-k)} .
$$

Replace $C$ at each place by an alternative minimizing the functional. The difference $Y_v$ is a projection of $(U')^{\otimes m}$ at $M$ selecting words with exactly one new difference. Hence $\mathcal H(Y_v)\le mH_0+1$. The proposition bounds $\mathcal H(X_m)$ by $mH_0+L_c$ uniformly in $m$. Summing $m$ separate bounds would consume the very $\log m$ gain the argument needs.

Now [compare a fixed finite list in residue characteristic](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L3727-L3748). Share a test position $j$ at $A,T$ for $s_A\log m$ with $s_A=|AT|$. The ideal operation removes old differences for $j\ne k$ and gives an identity when $j=k$. The same label is present at $A,M,T$. Copy it to $L$ and take a direct sum on all four sites for a gain $w\log m$, with $w$ the half-perimeter. The [geometric excess](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4159-L4212) per log label is

$$
e=w-s_A=\tfrac12\big[(\sqrt{1+t^2}-1)+(\sqrt{G^2+t^2}-G)\big]>0.
$$

Copying costs at most $(|AL|+\ell-|AM|)\log m$. Its coefficient equals $\int_1^{1+\ell}(1-u/\sqrt{u^2+t^2})\,du\le\ell t^2/2$. At $\ell=1/100$ and small $t$ this is at most $e/10$. On the line $t=0$ the strict gain disappears.

The [error grouping](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4820-L4904) is just as important as the geometry. For each $j$ factor all mismatches together. The two groups at that $j$ are

$$
U^{\otimes(m-1)}\otimes(\operatorname{Act}(C)-C_{\mathrm{id}}),\qquad
X_{m-1}\otimes\operatorname{Act}(U).
$$

There are $2m$ groups. With $m=\lceil\exp(100nB)\rceil$, the [decoding deficit](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4540-L4553) of $c_0nB$ absorbs $e\log m$ up to rounding since $100e\le c_0$. The ideal gains at least $0.9e\log m-5enB\ge85enB$. Cancel the common contribution $(m-1)H_0+P_{\mathrm{id}}+s_A\log m$, divide by $n\ge1$ and take the residue prime to infinity. The result is

$$
85eB\le L_c+|MT|+s_A\log C_{\mathrm{dim}}+(2w+e)\log2 .
$$

All quantities on the right were fixed before choosing $B$. This is the contradiction. Treating every ordered mismatch separately would add a further width times $\log m$ to the error estimate.

### A bound on how many heights is different from a bound on the last height

Index exceptional triples by $2^{2^j}\le C<2^{2^{j+1}}$. For $2^{L-1}\ge\Lambda$, successive occupied intervals in one residue class modulo $L$ give sufficiently separated heights. Excluding a list of length $N$ gives at most $N-1$ large occupied intervals per class. [This count](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4906-L4959) cannot locate even one isolated interval.

The [single-target construction](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1345-L1409) has a prescribed $z_*$ and $D_*=S_1-S_2$. At auxiliary primes $\ell$ small points and matrices satisfy

$$
z_i\equiv z_*\pmod{\ell^s},\qquad
D_*\equiv\sum_{i\in I_\ell}D_i\pmod{\ell^{b_{\mathrm{sim}}}} .
$$

The primes used for Witt polynomials play a separate role. The polynomial must recover the identity at the target and kill the auxiliary differences. Each simulation prime permits recovery of the augmented stack to high precision from the small blocks. The aggregate precision forces the small increment in the value previously obtained by averaging over actual triples. The [integer specialization](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8176-L8228) lifts factors one by one while maintaining coprimality, then corrects the relations by Bézout identities.

With $\operatorname{tow}_0(x)=x$ and $\operatorname{tow}_{i+1}(x)=2^{\operatorname{tow}_i(x)}$, the [explicit conclusion](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L7898-L7908) is

$$
C\le\max\left\{\operatorname{tow}_6(10^{15}(1+\lceil1/\eta\rceil)),
\operatorname{rad}(ABC)^{1+\eta}\right\},\quad\eta>0 .
$$

This makes the least multiplier computable for rational $\eta>0$ by a finite search, at a scale far beyond the enumeration below.

## From three marks to a logarithmic determinant

For a squarefree binary form $F$ of degree $r\ge3$, bounded field degree $d$ and a point off the divisor, the [moving-form result](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L163-L209) gives

$$
(r-2-\eta)h(P)\le N_K(F,P)+O_{d,r,\eta}(1+h(F)+\delta_K).
$$

Make coefficients and point coordinates primitive separately at each finite place. Count a prime ideal once if the reduced form vanishes there. The coefficient $r-2$ is the degree of the logarithmic canonical bundle on the projective line.

In [Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L253-L286), $X$ is smooth, proper and integral over a number field $K$, $D$ reduced with geometric normal crossings, $A$ a big line bundle. For fixed model, exclusions, height presentations, degree bound and rational $\epsilon>0$, the paper gives a computable proper closed set containing $D$ and a constant $C$ such that outside it, for $F=K(x)$ of allowed degree,

$$
h_{K_X+D}(x)\le \log|\operatorname{Disc}F|/[F:\mathbb Q]
+N_S^{(1)}(D,x)+\epsilon h_A(x)+C.
$$

The reason for truncation appears in [short logarithmic tangent vectors](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5316-L5340). At a good prime $p$ each basis vector satisfies $pv_i\in T_w^0$ and $pv_i\equiv c_{i,p}\theta_w\bmod pT_w^0$ for all $w\mid p$. All possible polar parts lie along one direction. In a wedge product two polar parts disappear. At full rank the cotangent determinant gives $K_X+D$. More precisely the [local length bound](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5952-L6046) gives $q_w=e_w$ on contact and otherwise at most the different exponent $a_w$. Since $a_w\ge e_w-1$,

$$
q_w\le a_w+\mathbf1_{\{x\bmod w\in D\}} .
$$

Sum with weights $\log Nw/[F:\mathbb Q]$. The two terms give the discriminant and truncated count. On the line with marks $0,1,\infty$, take $x=A/C$. The three contacts detect factors of $A,B,C$. Thus the count over $\mathbb Q$ is $R$ and the logarithmic canonical degree is one. Move $\epsilon h_A$ to the left with $\epsilon=\eta/(1+\eta)$ to recover exponent $1+\eta$.

A further [geometric statement](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6753-L6810) gives a uniform positive coefficient on resolutions of subvarieties meeting a common open of a projective log-general-type pair. Applying the height bound again to each discarded subvariety meeting that open decreases dimension. [Theorems B and C](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L404-L452) distinguish this common geometric open from the exceptional set for an individual height inequality. The latter theorem gives finiteness there for rational points with empty boundary, and for the specified integral points with boundary, over the indicated finitely generated extensions in characteristic zero.


## Beal's problem and the change of sign at order four

Call an integer $r$-full if every prime divisor appears at least $r$ times. For a primitive sum of three nonzero pairwise coprime $3$-full integers $T_1+T_2+T_3=0$, put $M=\max |T_i|$ and $P_3(T)=\prod_{p\ge5,\ v_p(T)=3}p$. The [order-three bounds](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L132-L164) are

$$
M<2^{65}P_3(T_iT_j)^{37500/5027}\quad(i\ne j),\qquad
M<2^{42}P_3(T_1T_2T_3)^{17550000/4362877}.
$$

If two terms have every prime other than $3$ occurring to order at least four, the paper obtains $M<2^{57}$.

### Measure different terms on different covers

Write $A=B+C$. Contacts of $-B/C$ with $0,\infty,1$ detect $B,C,A$. The [two covers](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L711-L817) use the same six targets $U^6=1$.

$$
\begin{aligned}
D&:\quad r^2=-B/C,\quad U^3=(1+r)/(1-r),\\
X&:\quad t^4=-B/C,\quad U^3=i(1+t)/(1-t).
\end{aligned}
$$

On the six sheets of $D$ two triples of marks detect $B,C$ with contact order $m/2$ due to square ramification. On $X$ the marks occur over $A=0$ with order $m$ but occupy only half of twelve sheets. [Averaging the heights](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1097-L1160) costs leading terms $(\log M)/6$ and $(\log M)/12$ respectively.

For primes above three in size, the [lower coefficients](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1815-L1857) on $D$ sum to $0.09989+0.04202=0.14191<1/6$ at order three and $0.12199+0.05112=0.17311>1/6$ at order four. This sign change explains why measuring two large terms works at order four. Correct the fourth-order estimate by subtracting $0.02210\,\sigma(B)+0.00910\,\sigma(C)$ where $\sigma(T)=3\log P_3(T)$. On $X$ both single-term coefficients $0.10009,0.10729$ exceed $1/12$. When the remaining term is small use $D$ on the large pair. Otherwise measure the remaining term with $X$. [Combining the bounds](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2735-L2830) keeps the order-three losses on the specified pair. [Primes two and three](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2132-L2177) have their own local estimates.

### Two distinct endings

If at most one exponent is three, at least two powered values lie in $S=\{b^e<2^{57}: b\ge1,e\ge4\}$. Put $T=S\cup\{b^3<2^{57}:b\ge1\}$. For $u\le v$ in $S$ test $u+v$ and $v-u$ for membership in $T$, then check $\gcd(u,v)=1$. This includes the case where the cube is a summand. The [finite computation](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L350-L408) can be repeated from the repository root with [beal_pairs.cpp](../examples/beal_pairs.cpp).

~~~sh
c++ -std=c++17 -O3 examples/beal_pairs.cpp -o /tmp/beal_pairs
/tmp/beal_pairs
~~~

There are 23,299 values in $S$, 546,773 in $T$ and 271,433,350 unordered pairs with repetition. The sum test gives 167 hits and the difference test gives 258. Both have zero primitive hits. The counts record successful membership tests, so identities can contribute repeatedly.

With two cubes, write a signed relation $x^3+y^3=z^k$. For a primitive cube root $\zeta$, put $S=x+y$, $\beta=\zeta x+\zeta^2 y$, $Q=\beta\bar\beta=x^2-xy+y^2$. Now $SQ=z^k$ and $S+\beta+\bar\beta=0$. Dividing the possible common factor $\rho^j$ with $\rho^2=-3$, $j=\mathbf1_{3\mid S}$, gives a primitive Eisenstein sum for the [order calculation](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L412-L477). For $k\ge4$ the [Eisenstein height bound](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2705-L2738) gives

$$
7^k\le Q/3^j\le M_{\mathrm{Eis}}^2<e^{75.08},\qquad k\le38 .
$$

For a prime $\ell$ in $Q/3^j>1$, the class of $-x/y$ has order three, forcing $\ell\ge7$, and its multiplicity in $Q$ is at least $k$. [The remaining exponent reductions](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L650-L710) require separate algebraic arguments. The program above covers only the first ending.

## Powerful progressions and a first-order coefficient

A powerful number is $2$-full, including $1$. Let $P_1(N)=\prod_{p\parallel N}p$. For $n>d>0$ with $n-d,n,n+d$ powerful, the [progression theorem](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L231-L279) gives $d\ge3$ and $d>n^{1-3/\sqrt{10}}/52$. For every $N\ge2$ with $\chi=5/3-\sqrt{5/2}$ it also gives

$$
P_1(N-1)P_1(N)P_1(N+1)>N^\chi/1173,\qquad
P_1(N)P_1(N^2-1)>N^\chi/2345.
$$

The neighbors can share the prime two. For example $P_1(10)P_1(12)=30$ while $P_1(120)=15$.

### A local matrix has three limiting constraints

Under multiplication by $s$, the value and first coefficient of a local lift transform by

$$
\begin{pmatrix}s&0\\ \theta b_s&s\end{pmatrix}.
$$

Let $c_v$ bound diagonal valuations from below, $d_v$ bound the lower left, and $w_v$ cap each layer. The [two-layer spectral contribution](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L1357-L1416) is

$$
\Psi_v=\int_I\big[\min(2w_v,2c_v/u,w_v+d_v/u)-w_v\big]\frac{du}{u}.
$$

The three bounds come from the sum of caps, the determinant and the cross-layer entry. For $d_v\le c_v$ expand $\min(w_v,d_v/u)+\min(w_v,(2c_v-d_v)/u)$ as four terms. One is dominated by $w_v+d_v/u$, leaving the displayed minimum. Even at $w_v=0$ a negative $d_v$ costs a negative contribution. The paper derives its own spectral inequality for rank-two data. Its [rectangular product formula](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L3704-L3747) combines losses and its [overlap measurement](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L6023-L6075) removes a common prefix before measuring the two layers.

Write $n/d=N/D$ in lowest terms and put $x=N/D$. The [degree-twelve cover](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L13065-L13120) uses $z^6-z^{-6}=2ix$, $z^6=ix+\eta$, $\eta^2=1-x^2$. For $p>3$ and $p^m\parallel N$, $z$ is a unit and

$$
\prod_{t^{12}=1}(z-t)=2ixz^6 .
$$

All roots remain distinct on reduction, so one factor receives the entire order $m$. This gives $c_v=m\log p$, $d_v=(m-1)\log p$. At a neighbor the square root introduces a half order when $p\parallel N^2-D^2$. Higher multiplicity can remove this loss.

### From an exponent to a finite computation

Take $I=[3/(8b),b]$, $R=8b/3-1/b$, $Y=2-2/b$, $A=Y-R/6$ and $A_0=A|_{b=\sqrt3}$. The [combined inequality](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L12982-L13059) uses

$$
W_*(N)=N\left(\prod_{p^3\mid N}p\right)^{3.09}
\left(\prod_{p^m\parallel N,\ m\ge4}p^{m-3}\right)^{1.801}.
$$

For either $b=\sqrt3$ or $b=1+\sqrt{5/8}$,

$$
A\log N+A_0\log\frac{W_*(N)}N<C_2(N,D)+Y\log P_1(N)+
\tfrac R2\log P_1(N^2-D^2)+\tfrac{5R}6\log D .
$$

The source tabulates $C_2$ by two-adic case. The second $b$ gives $6A/(5R)=1-3/\sqrt{10}$, explaining the gap exponent. The first combines the left side into $A_0\log W_*(N)$. This preserves an extra penalty that makes the finite ranges useful.

Write $n=r^2s^3$ with squarefree $s$. The bounds are $ns^3\le W_*(n)<2^{112.15}$ for step one with $4\mid n$, and $ns^3<2^{127.35}$ for step two with $n$ odd. Let $b=s$ now and write $n=bh^2$, so $b\mid h$ and $b^6\le nb^3$. Fix $b$, put $\omega=\sqrt{-db}$ and $\alpha=d+h\omega$. Its norm is $d(n+d)$. The [lattice construction](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L14318-L14422) reduces the adjacent powerful number to an ideal identity $d\alpha O=X^2Y^3$. Principalize the two ideals together using $J\bar J=aO$. The exchanged exponents give

$$
(XJ^3)^2(Y\bar J^2)^3=a^6d\alpha O .
$$

The extra factor is a scalar. This leads to a pair of lattice vectors, permitting enumeration of the shorter vector and cone subdivision for the other. In slightly enlarged ranges the [source reports](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L14263-L14295) 46 and 15 candidate pairs respectively. In every pair the missing neighbor has a prime of exponent one. These counts belong to the manuscript's lattice search, distinct from the power enumeration in this repository.

## What transfers between the six proofs?

A local multiplicity loss can have very different representations. In the Witt substitution the positive slots cannot absorb all the increased directional degree. In a logarithmic determinant polar parts share a line. In a two-layer jet the diagonal and cross entry differ by one order. Each construction extracts information that an ordinary valuation alone would count repeatedly.

The next choice is global. A negative leading margin at order three forces a different cover in the Beal argument. A positive margin with a small extra term makes a lattice computation feasible for powerful progressions. An average over many possible targets gives no control on the last target in the direct $abc$ proof. There the additional construction has to replace the other targets themselves. These distinctions determine which step of a proof can be reused when the arithmetic question changes.

---

[All chapters](../README.md#reading-order) · [← 15 · Periods and monodromy](periods.md) · [18 · Zeros, ranks and cycles](arithmetic-applications.md) →
