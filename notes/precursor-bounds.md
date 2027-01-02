# What follows from the earlier arithmetic bounds

Three questions recur in the arithmetic papers. Can a calculation at one prime determine a real leading coefficient? Can power savings for individual characters exclude a zero for a whole family? When does a bound on height control the number of exceptional intersections? The missing step in each case concerns **which quantities stay fixed when the input varies**.

The diagram records proof inputs for the Selmer and Siegel-curve results. Arrows run from the argument supplying a conclusion to the argument using it. The later papers appear in the text where their claims can be compared with the earlier ones. Their historical citations alone create no proof arrows.

```mermaid
flowchart TD
    G["006.1 · Density and converse at two"] --> S["002.2 · Any prime, small corank"]
    G --> M["006.2 · Mean rank"]
    T["Rank-weighted tail"] --> M
    S --> B["002.1 · Exact leading term"]
    D["002.3 · Valuation at two"] --> B
    O["Odd valuations"] --> B
    C["016.2 · CM products"] --> F["016.4 · Curves in A₂"]
    Q["016.3 · Quaternionic surfaces"] --> F
    E["Height and orbit bounds for squares"] --> F
```

## From one Selmer corank to all primes

For an elliptic curve $E/\mathbb Q$ write $s_p$ for the corank of its full $p$-power Selmer group with Kummer conditions at every place. Write $\mathcal X$ for the Tate–Shafarevich group. The [exact sequence in 002.2](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/01-introduction.tex#L3-L44) is

$$
0\to E(\mathbb Q)\otimes\mathbb Q_p/\mathbb Z_p
\to \mathrm{Sel}_{p^\infty}
\to \mathcal X[p^\infty]\to0.
$$

A measured corank could contain a divisible contribution from the group on the right. The theorem starts with $s_p\in\{0,1\}$ at a single prime and obtains equality with both the Mordell–Weil rank and the analytic order, together with finiteness of the whole group. Apply the same exact sequence again at an arbitrary prime $q$. Its rightmost term now has corank zero, so $s_q=s_p$. This second application supplies the input at two for the next paper even when the original prime was odd.

**How the auxiliary twists are selected.** [006.1](https://github.com/openai/math/blob/main/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/build/sections/00-introduction.tex#L14-L46) supplies the converse at two and the analytic densities $1/2,1/2$ for ranks zero and one among signed squarefree twist parameters ordered by absolute value. [002.2 imports both](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/02-reduction.tex#L38-L56). The [field construction](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/02-reduction.tex#L78-L128) only needs the higher ranks to have density zero. Choose an admissible negative discriminant $D$ in a positive-density congruence family. With $D$ fixed, discard from the admissible choices of $D'$ the exceptional twists for both $E$ and $E^D$. This finite union still has density zero. The surviving choice controls the three twists by $D,D',DD'$ simultaneously. One could not infer a half-density law inside each prescribed congruence class from the global theorem.

There is a useful comparison with [006.2](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/introduction.tex#L22-L69). A zero-density exclusion suffices to pick the two discriminants. Taking a mean rank requires controlling the weight of every exceptional twist. Write $a_d$ for the analytic rank of the twist by $d$. For a fixed large $R$, ranks $2$ through $R$ contribute $o_R(Y)$ up to height $Y$. The independent estimate

$$
\limsup_{Y\to\infty}\frac1Y
 \sum_{\substack{0<|d|\le Y,\ d\ {\mathrm{squarefree}}\\ a_d>R}} a_d
 \le C_E/R
$$

allows $R$ to go to infinity afterwards. Since the signed squarefree count grows linearly in $Y$, the rank-one density then gives mean $1/2$.

**Why three infinitesimal orders matter.** In the [arithmetic reduction of 002.2](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/02-reduction.tex#L134-L145), nontorsion of a conductor-one Heegner point suffices. Under the torsion alternative, an [extension construction](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/09-extension-extraction.tex#L527-L583) injects the dual of a specialized module $M$ into a Greenberg Selmer module. Local splitting at the conjugate $p$-places has to survive over the entire principal Artin ring $R_b$ with parameter $t$ and length $b$. A minor invertible modulo $t$ stays invertible over $R_b$. Solving the selected rows with the prescribed coordinate equal to one and varying the last row gives a common eigenline from the vanishing larger minors.

The [length calculation](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/09-extension-extraction.tex#L584-L609) explains why reducing everything modulo $t$ could lose the contradiction. For $M=\bigoplus_j R_b/(t^{a_j})$ with $1\le a_j\le b$, the zeroth Fitting ideal is $(t^{\sum a_j})$. Its vanishing forces $\sum a_j\ge b$. The dual of a summand is $(t^{b-a_j})$ of length $a_j$. Hence the injection forces length at least $b$. For the specially selected tame primes the [upper length calculation](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/03-tame-deformation.tex#L623-L643) gives zero outside the strict case and at most two in the [strict case](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/03-tame-deformation.tex#L60-L77), where the compact Selmer line has zero localization everywhere. Choosing $b=1$ and $b=3$ respectively yields both contradictions.

## The extra work needed for an exact leading term

Let $T=E(\mathbb Q)_{\mathrm{tors}}$ and $r=\operatorname{rank} E(\mathbb Q)$. In [002.1](https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/01-introduction.tex#L10-L69) form

$$
Q_E=\frac{L^{(r)}(E,1)\,(\#T)^2}
 {r!\,\Omega_E\,\mathrm{Reg}_E\prod_{\ell\ {\mathrm{finite}}} c_\ell(E)}.
$$

The real period integrates over every connected component. The height diagonal is $H(P)=\lim_{n\to\infty}4^{-n} h_x([2^n]P)$ and the pairing is $(H(P+Q)-H(P)-H(Q))/2$. The regulator uses a basis modulo torsion, with determinant one in rank zero. For a basis change $U$ of determinant $\pm d$ the pairing matrix becomes $U^\top B U$, changing the determinant by $d^2$. For example, in rank one a point twice a generator would divide the computed quotient by four if used without the index correction.

[002.3](https://github.com/openai/math/blob/main/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/build/sections/01-introduction.tex#L54-L71) gives $Q_E\in\mathbb Q_{>0}$ and its correct valuation at two when $s_2\le1$. The [two imported theorems](https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/02-classical.tex#L28-L55) now leave a specific problem. For each odd $p$ put

$$
X_p(E)=v_p(Q_E)-v_p(\#\mathcal X(E/\mathbb Q)).
$$

The [pair identity](https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/02-classical.tex#L261-L284) over an auxiliary imaginary quadratic field $K$ expresses $X_p(E)+X_p(E^D)$ using the full index of a Heegner point $P_K$. If its index modulo torsion has valuation $n_P$, the full index has valuation $n_P+v_p(\#E(K)_{\mathrm{tors}})$. Replacing it by $n_P$ loses twice the torsion valuation in the formula.

At the [central specialization](https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/10-center.tex#L97-L161) a unit comparison equates the valuations of an analytic series and a strict determinant. Their point logarithms cancel. The local Haar identities convert the resulting differences of local terms into Tamagawa valuations. Substitution in the full-index identity gives $X_p(E)+X_p(E^D)=0$. A pair sum alone allows arbitrary opposite errors. For non-CM curves the single-curve inequality applies to **both** complementary ranks, so both terms are nonnegative and both vanish. For CM curves a separate rank-zero input anchors the pair. [The final assembly](https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/10-center.tex#L231-L271) leaves a positive rational number $Q_E/\#\mathcal X$ with every valuation zero, hence one.

[386.1](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L273-L294) states rank equality for all elliptic curves over $\mathbb Q$ through the two directions relating independent points to vanishing coefficients. [386.2](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L176-L191) states finiteness over all number fields for abelian varieties via a bound on orders of classes. The [earlier scope recorded in 386.1](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L367-L377) clarifies the remaining distinction. These conclusions remove the low-rank restriction on rank equality and finiteness. Neither one evaluates a higher-rank leading coefficient. See also [arithmetic applications](arithmetic-applications.md).

There is a different metric argument in [386.2](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L392-L408). For a class $\xi$ of order $M$, any two of its first $n$ multiples differ by a class of order $M/\gcd(M,i-j)\ge M/n$. One can make both the number of multiples and the lower bound on separation in order grow. The paper uses 382.1 and 385.3 to represent these multiples by filtrations and study their packing. This locates the role of arithmetic tensor geometry in the later argument independently of the earlier Selmer calculation.

## A common strip for an entire family

[003.1](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L106-L128) states zero-freeness in the **open** half-plane $\Re s>7/8$ for finite-order Hecke characters over $F=\mathbb Q(\sqrt{-3})$ and all Dirichlet characters, allowing a principal pole at one. It explicitly separates the [023.1 first moment](https://github.com/openai/math/blob/main/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/paper.tex#L64-L72), whose main term for the sum of cubic Gauss coefficients over primary primes is $(6/5)c_* X^{5/6}/\log X$. That asymptotic supplies no step in the zero-free proof.

Take $\beta_*$ to be the supremum of $1/2$ and the real parts of zeros in $1/2\le\Re s\le1$ for the primitive Hecke family. Suppose $\beta_*>\sigma_0$. For affine $C(s)=s+c$, [the continuation argument](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L400-L456) asks for a normalized sum $J_\eta$ and a Mellin signal $f_\eta$ satisfying

$$
|J_\eta(Z)|\ll_\eta Z^{C(\sigma_0)+\omega},\qquad
|J_\eta(Z)-f_\eta(Z)|\ll_\eta Z^{C(\beta_*)-\sigma}.
$$

Here $0<\omega<\beta_*-\sigma_0$ and $\sigma>0$ must be common to all targets. By the triangle inequality the signal saves $\min(\beta_*-\sigma_0-\omega,\sigma)$ in the exponent relative to $C(\beta_*)$. A contour shift to the right controls the other end $Z\downarrow0$. [Mellin inversion](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L456-L503) identifies the transform with $e^{(s-5/6)^2}H_\eta(s)/L_F^{\mathcal S}(s,\eta)$. The bound $|H_\eta-1|\le1/2$ permits division. All reciprocals continue to a common distance left of $\beta_*$, contradicting the supremum even if no character attains it. Allow the saving to shrink with the character and this inference fails.

**Where the two estimates come from.** The [completed theta sum](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L191-L220) retains $cn^3$ with $c$ squarefree and possible common prime factors between $c$ and $n$. Reflection preserves zero values on nonunits. Poisson summation in the averaging variable organizes nonzero frequencies as $ua^6$ with $u$ sixth-power-free. The principal row $u=1$ produces the reciprocal through a local Euler calculation. Other rows introduce twists, explaining why even the zeta consequence needs a family.

The [balanced stage](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L222-L252) pairs two scales $Z^{1/2}$, a quadratic large sieve and a planar large sieve. It uses the inverse polynomial from the zero detector to count exceptional rows, with $C(s)=s-2/3$ and boundary $11/12$. In the [refined stage](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L253-L292) selected primes compensate an unwanted Euler contribution and the scales are unequal. Each exceptional intermediate row now provides both a Möbius-weighted polynomial and an unweighted polynomial with the same character and twist height. Separate moment bounds restrict how many such simultaneous witnesses can occur. The signal changes to $C(s)=s-11/16$.

An [endpoint calculation](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L15994-L16021) bounds one exponent by $-49/440640$ or less on the specified rectangle. The [order of choices](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L16355-L16463) reserves margins before fixing the target, then absorbs its height losses. Finally [quadratic transfer](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L6705-L6759) factors the norm pullback into the two Dirichlet factors for $\chi$ and $\chi\chi_{-3}$ away from excluded primes. At inert primes this is simply $(1-x^2)^{-1}=(1-x)^{-1}(1+x)^{-1}$ with $x=\chi(p)p^{-s}$.

[384.1](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L104-L128) states a critical-line result for Dedekind zeta functions over all number fields and a corollary for Hecke zeros and Artin divisors. Possible Artin poles on the line remain allowed. Its [tensor argument](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L492-L516) selects terms for simultaneous multiplicity at $p$ and rank gain from digits at $q$. The new comparison concerns the growth of a geometric analogue of log rank. The earlier large-sieve exponent calculation does not yield this comparison by changing $7/8$ to $1/2$.

## Height scales and atypical intersections

In [016.1](https://github.com/openai/math/blob/main/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/build/sections/01-introduction.tex#L27-L58) fix the smallest torsion coset $S$ containing irreducible $X$. For a torsion coset $T\subseteq S$, a component $Y$ of $X\cap T$ is atypical when $\dim Y>\dim X+\dim T-\dim S$. Enlarging the ambient space artificially lowers the threshold. The conclusion gives finitely many inclusion-maximal atypical subvarieties, without an effective count.

The [height decomposition](https://github.com/openai/math/blob/main/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/build/sections/02-sequences.tex#L188-L237) starts from a putatively dense sequence. At a diverging squared norm $H_i$ choose a quotient of maximal dimension where heights become $o(H_i)$ along a subsequence. Split off a complementary factor up to isogeny. If a fixed nonzero homomorphism shrank that factor to a smaller scale, adjoining it would increase the chosen quotient dimension. Repeat on the quotient. Dimension drops, yielding strictly separated scales and at most one bounded factor.

Two transformations preserve the information required by the [sequence theorem](https://github.com/openai/math/blob/main/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/build/sections/02-sequences.tex#L120-L178).

1. Rescale subgroup tangent spaces by the inverse square roots of the scales. Pass to a limit of orthogonal projectors of fixed rank. Torsion vanishes in the height space, so the moving complementary projector kills the normalized points exactly. Boundedness and operator convergence give vanishing in the limit.
2. [Retain slower coordinates](https://github.com/openai/math/blob/main/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/build/sections/02-sequences.tex#L258-L314) in each successive projection $Y_\ell$ of $X$. The generic fiber dimensions $m_\ell=\dim Y_\ell-\dim Y_{\ell-1}$ telescope to $\dim X$. Independent projections onto individual factors could instead count the same dimension repeatedly.

This would give a limiting image $V$ of codimension greater than $\sum m_\ell$ while the projection off $V$ tends to zero. For the positive-dimensional bounded factor, the [index argument](https://github.com/openai/math/blob/main/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/build/sections/07-index.tex#L29-L70) balances weights by $b_{i\ell}^2H_{i\ell}\asymp M_i^2$. The first nonzero Taylor coefficient introduces a differentiation term proportional to $\sum|\alpha_\ell|H_{i\ell}$ against a small-section gain of order $n_i M_i^2$. The product formula forces positive weighted index. The [product cut](https://github.com/openai/math/blob/main/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/build/sections/08-cut.tex#L286-L345) would then provide a bounded-degree hypersurface through a marked factor without containing its minimal auxiliary variety. This contradicts minimality. The zero-dimensional bounded factor reduces separately to the all-high case. [Non-density leads to finiteness](https://github.com/openai/math/blob/main/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/build/sections/09-finiteness.tex#L22-L101) via the reduction to optimal subvarieties and the inclusion of maximal atypical components among them.

## From local equations to Galois orbit growth

[016.4](https://github.com/openai/math/blob/main/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/build/sections/01-introduction.tex#L8-L76) treats a Hodge-generic curve over $\overline{\mathbb Q}$ in the Siegel threefold $\mathcal A_2$. First consider surfaces isogenous to $E^2$ with $E$ non-CM. The isogeny may ignore the principal polarization. On rational homology write $V\otimes W$ with $V=H_1(E,\mathbb Q)$ and $W=\mathbb Q^2$. Since $\operatorname{End}_{\mathrm{Hdg}}(V)=\mathbb Q$, the [actual polarization](https://github.com/openai/math/blob/main/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/build/sections/08-finiteness.tex#L112-L147) factors as $\psi_E\otimes b$. Alternation makes $b$ symmetric and positivity applied to $v\otimes w$ makes it positive definite. This reconciles the unpolarized description with the polarized counting problem.

For a selected lift $t$ set $d=\max(2,[K(t):K])$. In the hard case the [interpolation theorem](https://github.com/openai/math/blob/main/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/build/sections/02-interpolation.tex#L34-L92) receives the same equations $\sum_j a^j e_{\alpha,j}(U)=0$ at every selected embedding, with $a\ne0$. The proximity mass $\sum w_v\log |a|_v^{-1}$ is at least $h/(C_0d^{C_0})$ while the tail after order $\ell$ is bounded by $|a|_v^\ell\exp((\ell+1)b_v)$ with controlled weighted loss. An identity on a branch would void the intended cut there. For every irreducible variety through the target with nonconstant $a$, each normalized divisor over $a=0$ must admit some equation nonidentical on its general branch. The [application to lifts](https://github.com/openai/math/blob/main/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/build/sections/07-nonidentities.tex#L391-L439) checks this through dimension descent and yields $h(t)\le C_1d^u$.

Write $r_s=[K(s):K]$ for the original point. [Descent through a fixed cover](https://github.com/openai/math/blob/main/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/build/sections/08-finiteness.tex#L10-L80) of degree $N$ gives $d\le2Nr_s$. The discriminant $\Delta_s$ of the full endomorphism order satisfies

$$
\Delta_s\le C_2(dh(t))^v\le C_2 C_1^v(2Nr_s)^{(1+u)v}.
$$

Thus the orbit exponent can be taken as $1/((1+u)v)$. Letting the cover degree vary arbitrarily with the target would destroy the estimate. The [counting implication](https://github.com/openai/math/blob/main/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/build/sections/08-finiteness.tex#L231-L258) then yields finiteness for the square locus.

The other two loci have independent proofs. [016.2](https://github.com/openai/math/blob/main/preprints/The-E-times-CM-Component-of-Zilber-Pink-for-Curves-in-A2-September-24-2026/build/paper.tex#L81-L92) allows a product with at least one CM elliptic factor. [016.3](https://github.com/openai/math/blob/main/preprints/Quaternionic-Division-Points-on-Curves-in-the-Siegel-Threefold-September-24-2026/build/sections/00-introduction.tex#L11-L20) requires the full rational endomorphism algebra to be an indefinite quaternion division algebra. An embedding in a larger algebra would not suffice. The [classification and union](https://github.com/openai/math/blob/main/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/build/sections/08-finiteness.tex#L335-L389) restore special points and cover all three types including Hecke translates. In the smallest special closure of dimension two only special points remain relevant. In dimension one the indicated union is empty.

[383.3 compares both earlier settings](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L299-L311). Its [degree bound and listing theorem](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L230-L269) distinguish a recursive bound on total degree for fixed mixed Shimura ambient data from an actual list given a congruence-level presentation and algebraic input. The [new role of 382.1–382.3](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L496-L509) is to bound Hodge tensors with moving algebraic locus and nonconstant adjoint coefficients. Testing which tensors stay Hodge on a germ enters the computation of defects. The earlier orbit exponent alone provides neither that test nor a way to recognize Shimura structure from arbitrary equations.

---

[All chapters](../README.md#reading-order) · [← 23 · Packing and circuit bounds](compression.md) · [25 · What citations imply](context.md) →
