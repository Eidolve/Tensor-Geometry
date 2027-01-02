# Five arithmetic applications of tensor geometry

A distance times a logarithmic dimension gives the value of a complete independent wire. In each of the following arguments that number alone misses a decisive distinction. The label may already be partially known, two readings may share a register, or an exceptional subspace may carry all the error. This chapter works out a proof step for each paper and identifies the larger theorems used to connect that step to its arithmetic conclusion. The chapter numbers in the links refer to the original manuscripts.

| Question | Mathematical object to track | Decisive comparison |
| --- | --- | --- |
| Zeros of Dedekind zeta functions | Increment for a read relative to its zero-input cost | Bound a carry at a small scale, then extrapolate |
| Symmetric powers of an elliptic curve | Entropy along a ray of metric states | Cancel the quadratic terms in the displacement of a shear |
| Finiteness of a locally trivial cohomology group | Pair laws of flags in a modular lattice | Compare endpoints without a joint probability space |
| Rank and vanishing at the center | Laws subject to a prime-power recurrence | Recover a joint law from dense directions or cancel the missing correlation |
| Divisor classes in positive characteristic | Two-register exchange with a relative-rank error | Shrink a rectangle as the labels grow |

## 1. A read with an independent carry

[The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L85-L111) asserts that every zero of $\zeta_K$ in $0<\Re s<1$ has real part $1/2$, for every number field $K$. The arithmetic and geometric estimates compare the *same* family of tensors under the *same* two functionals. Changing functionals to optimize the individual estimates would break the argument.

### Where the comparison could lose its gain

Fix the regular data of the [excess construction](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L2680-L2740), including a completely split rational prime $q$ with principal prime $(\alpha)$ above it. Write $H$ for the characteristic-zero geometric functional and $J$ for its associated residue-field functional over $\mathbb F_q$. The low signals $x_i$ are already available on polytopes $K_i$. Add copies of their residues at $V_i$ to obtain $T_{\mathrm{low}}$. Adding $n$ final copies gives $T^+$. In those final legs even congruent values are assigned distinct basis vectors if they differ in the ring of integers. Only tensor coefficients are read in the residue field.

With $W$ denoting width, set

$$
\mathcal B_{\mathrm{low}}=(\log q)\sum_i[W(K_i\cup\{V_i\})-W(K_i)],
\qquad ne(T)=J(T^+)-H(T)-\mathcal B_{\mathrm{low}}.
$$

Let $D=J(T^+)-J(T_{\mathrm{low}})$. Rearranging gives

$$
ne(T)=D-\big[\mathcal B_{\mathrm{low}}-J(T_{\mathrm{low}})+J(T)\big]-[H(T)-J(T)] .
$$

Both brackets are nonnegative by the read upper bound and reduction. Even a large $D$ can be consumed by unused width allowance or a loss on reduction. The construction must recover both costs.

### Support functions determine a finite read

A [finite read](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3200-L3269) has profile $F=\min_i h_{K_i}$, where the $h_{K_i}$ are support functions of polytopes containing the origin. For a label $x$ in a finite abelian group sum over all tuples with $\sum_i u_i=x$. Keep the tuple at the origin and copy each share $u_i$ onto $K_i$. The normalized increment subtracts the cost of doing this to a fixed zero.

For two shares at zero the second is the negative of the first, so the baseline is a single common label on the union. A fresh unrestricted input at the origin allows two independent shares instead. The gain per log unit is therefore $W(K_1)+W(K_2)-W(K_1\cup K_2)$. Two opposite unit segments give zero. Perpendicular unit segments give $1-1/\sqrt2$, since the triangle they span has semiperimeter $1+1/\sqrt2$. The intersection is the same singleton in both cases. It is the integral of the minimum of the supports that distinguishes them.

### Removing side information at a smaller scale

Let $o,u$ be $n$-vectors of residues from two independent centered tensors. The new digit $o$ is perturbed by the earlier carry $u$. Write $I_F=\int F\,d\mu$. Suppose the normalized increment of reading $o$ at $\tau F$ in its own context is at least $n(\tau\Delta\log q-\varepsilon)$ for $0<\tau\le1$.

First supply an auxiliary read of $u$ at $\tau F$. Let $D(t)$ be the increment for $u-o$ at $tF$ in this enlarged context. At scale $\tau$, knowing either $o$ or $u-o$ and the auxiliary read makes reading the other free by the [knowledge rules](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3510-L3547). Compute the joint increment in both orders. Independence keeps the increment for $o$ unchanged. Convexity and $D(0)=0$ now give

$$
D(1)\ge D(\tau)/\tau\ge n(\Delta\log q-\varepsilon/\tau).
$$

Let $a_0,a_1$ be the costs of the auxiliary read before and after the full read, respectively. The full read by itself costs $D(1)+a_0-a_1$. Since $a_0\ge0$ and $a_1\le n\tau I_F\log q$, its [lower bound](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7249-L7312) is

$$
n\left(\Delta\log q-\frac{\varepsilon}{\tau}-\tau I_F\log q\right).
$$

If the same error bound holds at every scale and $0<\varepsilon\le b=I_F\log q$, minimizing the loss at $\tau=\sqrt{\varepsilon/b}$ gives $2\sqrt{\varepsilon b}$. This optimization needs uniformity in $\tau$. The independence assumption has an immediate failure case. If $u=o$ the perturbed digit is constant.

The [two global estimates](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L2977-L3024) require further inputs. An off-line zero supplies regular data satisfying a prime excess inequality with $q$ sufficiently large. The arithmetic estimate then imposes $e(T)\le o(1)$ on every admissible family. The geometric construction supplies an admissible family with $e(T)\ge(\Delta\log q/100)A-o(A)$ for $A=\lfloor\sqrt{\log m}\rfloor$ and

$$
\Delta=\tfrac12\int_2^3(1+t^2)^{-3/2}\,dt
=\tfrac12(3/\sqrt{10}-2/\sqrt5)>0.
$$

The contradiction uses the unbounded growth of $A$. The carry lemma controls one loss in assembling these digits. The prime excess, simultaneous label constraints and geometric construction enter separately.

## 2. A shear that fixes a state

[The Riemann hypothesis for elliptic curves over the rationals and their symmetric powers](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L310-L335) uses the arithmetic line $\Re s=(m+1)/2$ for the zeros of $\Lambda_m(s-m/2)$, $m\ge1$. For complex multiplication and $4\mid m$ the stated completion has simple poles at $m/2$ and $m/2+1$. Elsewhere in these cases the completion is holomorphic.

The [Euclidean product formula](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L10568-L10597) gives more than a distance on each leg. On a finite-dimensional Euclidean space one obtains a trivial-valuation functional $H$ and, for each $\lambda>0$ and rational prime $p$, a probability law of local functionals $P$. For a nonzero tensor $T$ with algebraic integer entries,

$$
P(T)\le H(T),\qquad \sum_p\mathbb E[H(T)-P(T)]\le\lambda h_\infty(T).
$$

Here $h_\infty$ averages the log Frobenius norm over complex embeddings. On a number field each place over $p$ has probability its local degree over the global degree. This couples local deficits to one global height. The paper also develops a geometry of states in which proximity can be certified by an entropy difference.

### The sign of entropy

For labels $Q\times K$ let $r_Q(t)=c_t\otimes0$ read the first factor at speed $\sqrt{n_Q}$, where $n_Q=\log|Q|$. The [entropy of a reading](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L5047-L5094) is a scaled Busemann function

$$
H_x(Q)=\lim_{t\to\infty}\frac{d(x,r_Q(t))^2-t^2 n_Q}{2t}.
$$

At a split state $x=y\otimes z$ the squared distance is $\|y\|^2-2t\ell(y)+t^2n_Q+\|z\|^2$, giving $H_x(Q)=-\ell(y)$. It can be negative. The subscripted $H_x$ and the tensor functional $H$ play different roles.

Let $a\in L$, $b\in M$, with $M$ abelian, and $G_f(a,b)=(a,b+f(a))$. For $Z=x\otimes y$ put

$$
\rho_f=d(Z,G_fZ),\qquad e_f=H_Z(b+f(a))-H_Z(b).
$$

The shear preserves the first coordinate and the joint reading. Subadditivity of the two marginal entropies compared with the joint entropy is equality before the shear, since the factors split. Thus $e_f\ge0$. Subadditivity here follows from the CAT(0) squared-distance inequality at the joint reading, the midpoint of the two single readings at twice the time.

### Why the bound is quadratic in displacement

Assume $P=x\otimes(y-s)$ is fixed by $G_f$ for $s\ge0$. Following the reading ray of $b$ for time $s$ takes $P$ to $Z$. For $Z'=G_f Z$, apply the squared-distance inequality along the ray and send the far endpoint to infinity. The [defect lemma](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L5317-L5433) gives the intermediate inequality

$$
d(Z,Z')^2\le d(P,Z')^2+s^2n_b+2s[H_{Z'}(b)-H_P(b)].
$$

The fixed point and isometry imply $d(P,Z')^2=s^2n_b$. Translation along the ray gives $H_P(b)=H_Z(b)+s n_b$. Pushing forward the labels gives $H_{Z'}(b)=H_Z(b+f(a))$. The two positive quadratic terms cancel the one inside the brackets, leaving

$$
\rho_f^2\le 2s\,e_f.
$$

An emitter is a capped state whose identity shear fixes its product with itself. For emitters on the same abelian group write $x\ge y$ if the identity shear fixes $x\otimes y$. When $x\ge y\ge x-s$, the forward defect vanishes, and the reverse defect equals $\ell(x)-\ell(y)$ because both directions read the same sum. A signed swap factors as

$$
(a,b)\mapsto(a,b+a)\mapsto(-b,b+a)\mapsto(-b,a).
$$

The outer shears fix the original product. The middle one has the reverse displacement, and emitters are invariant under negation. The square of the swap displacement is $2d(x,y)^2$, so $d(x,y)^2\le s[\ell(x)-\ell(y)]$. Two anchors separated in temperature by $s$ attain equality. Without the order hypotheses the length difference alone cannot certify this distance.

### Returning to zeros

The intervening arithmetic work includes [simultaneous approximation](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L27034-L27056), [realization of lattices](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L31606-L31633) and intersection estimates. Its [analytic endpoint](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L47304-L47343) is particularly short once uniform bounds are available. Remove the invariant lines of dimension $e_m$ from the symmetric power. Summing correlations of real and imaginary matrix entries of the remaining unitary representation gives the real trace by $\operatorname{tr}(U(\gamma)^*U(\gamma\alpha))=\operatorname{tr}U(\alpha)$. This converts the interval estimates to a uniformly bounded sum $B_m(d)$ of weighted triangular pulses centered at $j\log p$ with coefficients involving $b_m(p^j)-e_m$.

Choose $2h<\log 2$ so each pulse of half-width $h$ is supported in $d>0$. Its centered Laplace transform factors as

$$
\int_{-h}^h e^{-zt}(h-|t|)\,dt
=\left(\int_0^h e^{-zx}\,dx\right)\left(\int_0^h e^{zy}\,dy\right)
=\left(\frac{2\sinh(hz/2)}{z}\right)^2.
$$

The transform of $B_m$ is holomorphic for $\Re z>0$ by boundedness. Where the Euler product converges absolutely it equals the negative of this factor times the logarithmic derivative of $L_m/\zeta^{e_m}$ at $1/2+z$. The factor never vanishes for $\Re z>0$. Continuation therefore excludes a zero or pole of the quotient there. Reflection and the scalar result for the restored invariant factors finish the argument in unitary normalization. This last calculation depends on the uniform interval estimate, which the shear lemma alone does not supply.

## 3. Packing flags that have no common probability space

[Finiteness of Tate–Shafarevich groups of abelian varieties over number fields](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L163-L191) treats the kernel of $H^1(k,A)\to\prod_v H^1(k_v,A)$ for every abelian variety over a number field. Finite descent already gives finiteness for each fixed torsion level. A bound $M$ on all element orders would put the whole group inside the torsion of level $\operatorname{lcm}(1,\ldots,M)$. The paper studies the multiples of one class to rule out unbounded orders.

For subspaces, normalized dimension acts like probability. A flag consists of nested subspaces with real scores. Two flags admit a common adapted basis. A uniform basis vector gives their pair law, with distance the root mean square score difference. Three such laws need not admit any common probability space.

Take distinct rational lines $L_0,\ldots,L_N$ in a plane, with two-level flags $D_i=2\mathbf1_{L_i}-1$ scoring $+1$ on the line and $-1$ on the quotient. Any two distinct lines are complementary, so the corresponding scores are opposite with probability one. A joint law for three would force $D_1=-D_0=D_2$ while also requiring $D_1=-D_2$.

### Sharpness of the packing constant

The [sharp packing theorem](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L4610-L4652) uses identically distributed pair laws in repeated registers, centering, exponential moments and specified independence across registers. In a finite block one may choose at most two flags from the closed sublattice its cuts generate. In each of finitely many other registers one may choose at most two listed flags. These choices admit a joint law with each of the other register blocks independent of the rest.

For nonnegative finitely supported weights $w_j$ put $B=\sum_jw_j^2$, $R^*=\sum_jw_jR^j$, $F_i^*=\sum_jw_jF_i^j$ and $J=\bigvee_i F_i^*$, the lattice join. If all endpoints have distance one to the root and for every weight vector

$$
\log\mathbb E e^{J-R^*}\le B/2+H,
$$

some two distinct endpoint indices have distance at most $2H/\log N$ in every register. To see why two cannot be reduced, take $0\le H\le\log N$, $x=H/\log N$, $R=(1-x)D_0$, $F_i=xD_i$. The pair laws give $d(R,F_i)=1$ and $d(F_i,F_{i'})=2x$ for $i\ne i'$.

For the [repeated example](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L4653-L4703) place each register in a separate tensor factor, embedding the finite lattices by $U\mapsto U\otimes V$ and completing the isometric union. Choosing separate adapted bases on the allowed blocks gives the required independence. Put $D_i^*=\sum_jw_jD_i^j$, $J_D=\bigvee_{i=1}^N D_i^*$. Then

$$
\mathbb E e^{\pm D_i^*}=\prod_j\cosh w_j\le e^{B/2}.
$$

Adjoining one flag at a time uses only pair laws. At each step $e^{\max(a,b)}\le e^a+e^b$, hence $\mathbb E e^{J_D}\le Ne^{B/2}$. Hölder in the pair law of $J_D,D_0^*$ gives

$$
\mathbb E e^{J-R^*}
\le(\mathbb E e^{J_D})^x(\mathbb E e^{-D_0^*})^{1-x}
\le e^{B/2+x\log N}.
$$

The endpoints achieve the theorem's bound. The proof of sharpness never needed a law of all endpoints.

### What a stronger assumption would change

If root and endpoints were [jointly Gaussian in a common law](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L4755-L4804), keep distinct endpoints and write $a_i=e^{s(F_i-R)}$. Pointwise,

$$
\max_i a_i\ge\sum_i a_i-\sum_{i<j}\sqrt{a_i a_j},
$$

because pairs involving one maximizer already bound all remaining terms. Take expectations and divide by $e^{s^2/2}$. Each singleton contributes one. Each pair contributes $\exp(-s^2d(F_i,F_j)^2/8)$ by the variance of the average of unit displacements. The left side is at most $e^H$. Sending $s$ to infinity bounds the number of distinct endpoints by $e^H$. For $0<H<\log N$ the flag example has $N>e^H$ such endpoints. The extra assumption would exclude a sharp configuration.

The example establishes sharpness only. The [general finite-scale theorem](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L4709-L4754) and [translation comparisons](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L49591-L49629) are separate inputs. In the [final arithmetic comparison](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L50498-L50528), classes of unbounded order would yield $P=\log p\to\infty$. One model for the entire family of differences gives a nonzero difference $e$ with $|\delta_e|\le P^{-4}$. The lower estimate applies to every nonzero difference in that very model with the same local weights, giving $c_{X,F}/P\le\delta_e$. The fixed positive $c_{X,F}$ would have to be at most $P^{-3}$, which is impossible.

The [December 25 correction](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md#correction-december-25-2026) in the proof of Proposition 18.3 separates the two list sizes. Only the station list is moderate at $S$. The generator count is at most a fixed power of $e_{18}$. Its logarithm is therefore $O((\log d)^{18})$, within the Mid budget. The [unfolding estimate](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L40447-L40455) bounds the number of inputs per added operation at High. The finiteness statement is unchanged.

## 4. How a recurrence can determine the missing joint law

[On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over the rationals](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L270-L294) states the rank equality

$$
\operatorname{rank}E(\mathbb Q)=\operatorname{ord}_{s=1}L(E,s).
$$

[Chapter 29](leading-term.md) picks up the December 25 result at this point. The order determines the power of $s-1$. The new calculation also determines the factor left after division by that power, for abelian varieties over number fields.

The directions are proved separately. The following correlation calculation is in the direction from independent points to vanishing, with algebraic rank $r_{\mathrm{alg}}\le r_{\mathrm{an}}$.

For a good prime $p\ge5$ outside the specified exceptional set let $\ell_p=\log p$, $a_p=2\sqrt p\cos\theta_p$. On almost every coset of $\ell_p\mathbb Z$ the [velocity laws](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L1453-L1468) give $U_n=U_p(x+n\ell_p)$ with marginals $\mathcal N(0,2)$ satisfying

$$
U_{n+2}=2\cos\theta_p\,U_{n+1}-U_n.
$$

Joint normality on a coset and coupling between primes are left unspecified.

### Nonzero trace

If $a_p\ne0$, then $\theta_p/\pi$ is irrational. Otherwise $2\cos\theta_p$ is a sum of a root of unity and its inverse. Its square $a_p^2/p$ would be a rational algebraic integer and hence an integer. This would imply $p\mid a_p$, conflicting with $0<|a_p|\le2\sqrt p<p$.

Write $A=U_0$ and $D=(U_1-A\cos\theta_p)/\sin\theta_p$. Then $U_n=A\cos(n\theta_p)+D\sin(n\theta_p)$. For $\xi=t(\cos n\theta_p,\sin n\theta_p)$ the [characteristic function](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L1682-L1724) satisfies

$$
\varphi_{A,D}(\xi)=\mathbb E e^{itU_n}=e^{-t^2}=e^{-\|\xi\|^2}.
$$

The directions are dense. Continuity extends the equality to the entire plane, proving that $A,D$ are independent centered Gaussians of variance two. The recurrence supplies infinitely many projection directions missing in a bare marginal statement.

### Zero trace

At $a_p=0$ the recurrence cycles through $A,D,-A,-D$. Choosing $D=A$ preserves every marginal while adjacent product expectations alternate between $2$ and $-2$. For the same odd function $\psi$ on both ends, shifting the origin by one step changes the adjacent product from $\psi(A)\psi(D)$ to $-\psi(D)\psi(A)$. Every odd lag cancels in this average. Even lags are determined by a single marginal. With different functions the expression $\psi(A)\phi(D)-\psi(D)\phi(A)$ can survive.

A [single random origin](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L1748-L1786) works simultaneously for the finite set of zero-trace primes in the relevant lag window. Put $b_0=\sum_p\epsilon_p\ell_p$ for independent uniform bits. Condition on all bits except $\epsilon_p$ to obtain precisely the two origins one step apart for prime $p$. A further averaging over interval subdivisions supplies the same mixture of truncations at both ends.

The untruncated correlation is $2\cos(j\theta_p)$ after the required averaging. The [score calculation](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L1931-L2004) also uses long-interval estimates, a scalar cancellation and summed truncation errors. For auxiliary prime $P$ it obtains

$$
\mathbb E_{\mathrm{layout}}\mathcal Q=
r_{\mathrm{an}}(1+P^{-1})^2(1+\eta^2/3)
+O_{E,S}((1+B^2)/L+e^{-R^2/8}).
$$

With $R=L^{1/200}$, $B=10^4R$, $\eta\to0$ and $\log P>20L$, the first error is $O(L^{-99/100})$. The separately proved [uniform lower bound](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L1625-L1650) uses the same laws for every layout. Consequently $r_{\mathrm{alg}}\le\liminf\inf_{\mathrm{layouts}}\mathcal Q\le\liminf\mathbb E_{\mathrm{layout}}\mathcal Q=r_{\mathrm{an}}$.

### The reverse direction needs a point construction

The [jet packet construction](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L61427-L61480) illustrates the extra algebraic work. At level $K$, a line bundle of degree $wK$ supplies sections. To isolate jets of orders below $rK$ at a point, choose $r<c<(w+r)/2$. Take two sections with common divisor exactly $rK[P]$ and residual pencil of degree $(c-r)K$ without common zeros. The pencil sequence for sections vanishing at those jets has kernel line of degree $(w-2c+r)K>0$. Its first cohomology vanishes on a genus-one curve. The two multiplication maps therefore span the sections vanishing at the jets. Dualizing gives the desired jet packet as the common kernel of two dual maps. This expression survives the paper's transfer of finite diagrams.

[The extraction of rational points](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L61942-L61963) further requires simultaneous translations in orthogonal directions $\mu_i=c_i\mathbf e_i$, common return parameters, positive rank fractions and bounds on the errors. With $\min_i c_i^2/R\to\infty$, the diagonal Gram matrix satisfies the independent-point theorem's lower bound. This supplies $r_{\mathrm{an}}$ points independent modulo torsion. The Gaussian calculation by itself gives no such extraction.

## 5. Exchange with small blocks and an unrestricted second register

[The Tate conjecture for divisors in positive characteristic](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L165-L207) states surjectivity of the rational $\ell$-adic divisor cycle map onto Galois invariants for smooth proper varieties over finitely generated fields of characteristic $p>0$, $\ell\ne p$. Over finite fields the statement includes integral coefficients. Its key intermediate linear-algebra obstruction uses the same second-order Euclidean effect as the [Fourier rectangle](fourier.md). Here a low relative rank error is allowed, and one register can be arbitrarily large.

### Scope of the exchange lemma

Over $k=\overline{\mathbb F}_p$ let $A,B$ have dimensions $a,b$ and a distinguished tensor factor $k^N$ each. The target exchanges these factors and fixes all others. Write $m=\log_2N\to\infty$. Assume $\log_2a=O(m)$ with no corresponding upper bound on $\log_2 b$.

A [block operator](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L870-L914) decomposes $A$ into copies of spaces $V_i$. On every copy of type $i$, together with $B$, apply the same linear operator $U_i$. Both the number of types and the maximum dimension of a type are $2^{o(m)}$. A product $P$ has boundedly many block and local operators. Each factor may change the decomposition. Add a perturbation $\mathcal R$ of rank $o(ab)$ and take Zariski closure after fixing the bounds at each size. The lemma excludes exchange from this family. Relative rank measures the size of an exceptional subspace. Multiplying a full-rank error by a tiny nonzero scalar leaves relative rank one.

### Reducing all blocks to a single traveling factor

Take $S_0=2^{o(m)}$ bounding the sum of the dimensions of all distinct listed types in any layer. Put

$$
J=\lceil mS_0\rceil,\qquad r=\lfloor a/J\rfloor,\qquad w=\lceil a/r+S_0\rceil .
$$

For dimensions $d_i$ and multiplicities $u_i$, create $r$ identical rows containing $\lceil u_i/r\rceil$ copies of type $i$ each. The required row width satisfies

$$
\sum_i d_i\lceil u_i/r\rceil\le a/r+\sum_i d_i\le w.
$$

Pad to width $w$. Embed $A$ as whole copies in $k^r\otimes k^w$, keeping the row index local and sending the $w$-dimensional factor to interact with $B$. Project back to the original copies. The embedding and projection can vary by layer and introduce no error. Since $a\ge2^m$, eventually $a/(2J)\le r\le a/J$. Thus $\log_2w=o(m)$ and $1\le rw/a\le1+(S_0+1)/J=1+o(1)$.

### Bounding the detour

Use the [finite-set Euclidean spectral theorem](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L1272-L1292) once on all points in the comparison. Its binary wire value is distance. Comparing tensor powers of a wire of dimension $d$ with binary powers of sizes $\lfloor n\log_2d\rfloor$ and $\lceil n\log_2d\rceil$ gives a value equal to the distance times $\log_2 d$. All logarithms below are binary.

Put $v=(1,0)$, $h=(0,\epsilon)$, $\epsilon^2=4/m+4/m^2$. Place the ends of $B$ at $0,v$ and of $A$ at $h,v+h$. Set

$$
\Delta_v(z)=\|v+z\|+\|v-z\|-2,\qquad C_0=\log a+\log b.
$$

Since $\sqrt{1+\epsilon^2}=1+2/m$, we have $\Delta_v(h)=4/m$ and $\Delta_v(ch)\le c^2\epsilon^2=O_c(1/m)$ for fixed $c$. Two message wires cross diagonally in the target, the others travel straight. Hence $H(\mathrm{exchange})=C_0+m\Delta_v(h)=C_0+4$.

[Split unit time](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L1342-L1434) into a fixed number of intervals of length $u$. Inside each, the $w$-dimensional factor meets $B$ at the midpoint and returns. All other factors move straight. The excess over $u C_0$ is

$$
u\log(rw/a)+\frac u2\Delta_v(2h/u)\log w=o(1).
$$

The first term is padding, the second is $O_u(1/m)o(m)$. With a bounded number of intervals $H(P)\le C_0+o(1)$.

For a perturbation of rank at most $R=o(ab)$ with $R\ge1$, gather both input registers at $v/3$, pass a rank index of dimension $R$ through the middle third, and split the outputs. This gives

$$
H(\mathcal R)\le C_0+\tfrac13\Delta_v(3h)\log a-\tfrac13\log(ab/R).
$$

The positive term is bounded because $\log a=O(m)$. The negative one tends to minus infinity. Hence the value of the error is eventually at most $C_0$, irrespective of $b$.

### Why closure does not remove the gap

Two horizontal edges and one vertical edge give a tree of length $2+\epsilon$ along which a binary choice can be shared. Thus $Y=P+\mathcal R$ has value at most $C_0+2+\epsilon+o(1)$. To pass to limits the [sums and closure argument](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L1294-L1341) avoids assuming continuity of the functional.

At fixed $m$, if $X$ lies in the Zariski closure of the allowed $Y$, then $X^{\otimes n}$ belongs to the span of their $n$th powers. The power map is polynomial and the span is closed. In $D$ external coordinates, collecting monomials bounds this span's dimension by $\binom{n+D-1}{D-1}$ even in positive characteristic. Sum a basis of such powers with coefficients to obtain

$$
H(X)\le\sup_Y H(Y)+\frac{2+\epsilon}{n}\log_2\binom{n+D-1}{D-1}.
$$

Let $n\to\infty$ first, with $D$ fixed, then $m\to\infty$. Exchange would force $4\le2+\epsilon+o(1)$, a contradiction. If depth grew with $m$, the constant in the small-detour estimate would depend on that growth.

### From divisor classes back to exchange

In the [arithmetic reduction](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L332-L368), a Frobenius invariant outside the divisor span produces a nonzero Brauer class at some level via the Kummer sequence. For a compatible sequence $\ell b_{t+1}=b_t$ with first nonzero term $b_i$, one has $\ell^{t-i}b_t=b_i\ne0$ and $\ell^{t-i+1}b_t=0$. These give orders increasing as $\ell^{t-i+1}$.

The [rank tests and simultaneous approximation theorem](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L724-L869) requires a family of matrices with small-template approximations whose errors have a large **common** kernel. It also requires a uniform rank distinction on particular tests. The paper's construction of [transition matrices](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L1723-L1759) and [tests](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex#L2076-L2112) links the surface to these hypotheses. The intervening finite-plane comparisons turn their coexistence into forbidden block approximation. A small rank bound on each error separately would not guarantee a large common kernel. The exchange proof begins only after the arithmetic and simultaneous approximation work has supplied the joint structure.

---

[All chapters](../README.md#reading-order) · [← 17 · Heights and integral points](heights.md) · [19 · Correlation with shared labels](correlation.md) →
