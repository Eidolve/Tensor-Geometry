# From local functionals to periods and transcendence

A single algebraic relation can constrain an entire family of evaluations. The difficult step is producing the family. An algebraic conjugation acts on matrix entries defined over a number field. It gives no rule for transporting a chosen branch of a complex logarithm. These eight manuscripts get around this obstacle by first representing relations as linear conditions on objects with arithmetic definitions. The information recovered after transport depends on which operations survive the representation.

This chapter follows the December 11 manuscripts. The theorem statements below are those of the indicated sources. Two running prerequisites are [the value of a shared label](rigidity.md) and [arithmetic tensor comparison](arithmetic.md). The arrows name the particular mathematical input carried forward.

```mermaid
flowchart TD
  A["Arithmetic tensor geometry"] --> B["Adelic comparison and Hodge transport"]
  B --> C["Monodromy and period relations"]
  C -->|"Row images and jets"| D["Complex Schanuel"]
  C -->|"Orbit span"| E["Mumford–Tate"]
  C -->|"Period orbit"| F["Odd zeta values"]
  A -->|"Repeated blocks"| G["Algebraic logarithms and regulators"]
  G -->|"Algebraic endpoints"| H["Full p-adic Schanuel"]
  B -->|"Local distances"| H
  C -->|"Transverse flags"| I["Effective Zilber–Pink"]
```

The diagram selects proof dependencies. A shared argument can have different endpoints. For instance, large average orders of vanishing force a subgroup germ in the complex exponential problem and force full differential rank in the mixed Shimura problem.

## Adelic comparison for tensors and Hodge filtrations

### One height bounds the sum of local discrepancies

Use the [number field and norm conventions](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L325-L369) of the manuscript. Let $K$ be totally imaginary, $n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$, and use natural logarithms. Coefficient norm $F_v$ is Euclidean at infinity and the maximum norm at a finite place. Legs at the same planar site may be manipulated together. For a nonzero tensor $T$, the [adelic comparison theorem](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L445) supplies a geometric functional $H$ and, at fixed $\lambda>0$, probability distributions of local functionals $P_v$ such that

$$
G_v(T)=H(T)+\lambda\log F_v(T)-P_v(T)\ge0,
\qquad
\sum_v n_v\mathbb E G_v(T)\le\lambda h(T).
$$

Indeed $h(T)=\sum_v n_v\log F_v(T)$ and the comparison supplies a nonnegative sum of $\mathbb E P_v(T)-H(T)$ with the same weights. A scalar contributes exactly $\lambda\log |c|_v$ to $P_v$ and zero to $H$. The scalar case is the product formula.

The coefficient contribution is visible on a shared label of size $q$. The $q$ nonzero coordinates are orthogonal at infinity, giving Euclidean norm $\sqrt q$, and have maximum norm one at finite places. The direct sum parameter is therefore $W(S)+\lambda/2$ at infinity and $W(S)$ elsewhere. Moving a $q$-dimensional leg costs at most its displacement times $\log q$ under either functional. Dilating a placement rescales $H$. A nonunit scalar already shows why that homogeneity cannot be imposed on $P_v$.

One can sum the gap bounds of several measurements under the *same* local distribution. A separate optimizer at each test could select mutually inconsistent local frames. Later applications need a single embedding that works on a whole list of rows.

### Which displacements add in squares?

In the [lattice interpolation calculation](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2491-L2530) a coordinate in simultaneous bases of the two endpoints has relative height $\xi$. Intersecting shifted lattices and joining over the shifts gives at fraction $u$

$$
\sup_{(1-u)s+ut=0}\min(s,\xi+t)=u\xi.
$$

A convex combination bounds the minimum by $u\xi$. Equality takes $s=u\xi$, $t=-(1-u)\xi$. This identifies the constant-speed interpolation. A third lattice need not share the basis. The manuscript instead uses lattice joins, meets and submodularity in its comparison with a third point.

What happens when two tensor factors move at once? Opposite shifts can cancel. In the [tensor product metric theorem](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2890-L2992) the interaction for oriented displacements $\alpha=(A,A')$ and $\gamma=(C,C')$ is

$$
2b(\alpha,\gamma)=d(A\otimes C,A'\otimes C')^2-d(A,A')^2-d(C,C')^2.
$$

On a box of geodesic segments, joint convexity makes the speed in any fixed direction independent of the base point. The midpoint inequality and its use on the diagonals then make the induced seminorm Euclidean. Two further facts turn the interactions on individual boxes into one Hilbert space.

1. **Concatenation.** A four-point mixed difference for segments of lengths $a,b$ is bounded by $a^2+b^2$. Subdivide into $p,q$ pieces. Summing the telescoping differences gives $qa^2/p+pb^2/q$, whose infimum is $2ab$. Now repeat the other displacement $n$ times. A failure of additivity along a broken first path would grow as $n$, whereas the bound on the mixed difference stays fixed.
2. **Positivity.** Take $n|m_i|$ copies of each oriented pair, reversing orientation when $m_i<0$. Divide the squared distance of the product by $n^2$. The separate squares vanish in the limit and the paired terms give $\sum_{ij}m_i m_j b(\alpha_i,\alpha_j)\ge0$. Rational scaling and continuity give the real inequality.

The center map takes a point to its displacement from the origin in this Hilbert space of increments, modulo null vectors. It is affine, additive under products and 1-Lipschitz. **Centered** movements have additive squared distances. This distinction matters when encoding multiple measurement registers.

### How a Hodge filtration acquires a measurable cost

For an integral polarized variation of pure Hodge structure on the specified hyperbolic curve, assign the grid state $W_{ij}$ to each vector of Hodge type $(i,j)$ in an adapted orthonormal frame. In the [energy estimate](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L13471-L13540), the unitary part of $\nabla=D_H+\theta+\theta^*$ contributes no orbit speed. Averaging phases cancels mixed terms between different lowering entries. A single pair of coupled components reduces to an off-diagonal Hermitian block with entries $a\zeta,\overline{a\zeta}$. The resulting bound in the manuscript's units is $J(y)\le o(r/k)\operatorname{area}(C)$.

The [arithmetic transport theorem](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L13949-L13977) selects embeddings from two prescribed collections, together with phases, grids and auxiliary data. Subject to the height and format assumptions, every requested displacement has equal limits on the two sides. Reading high digits $E$ of uniformly distributed labels on the reference block gives the lower bound

$$
\lim d(y,gy)^2\ge 2\lim H_{\mathrm{Shannon}}(gE\mid E)/r.
$$

This is where a count of finite labels constrains geometric motion. The [order of selection](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16326-L16365) solves a dependency problem. The number of replicas needed for calibration depends on fields constructed after the local data are chosen. Selecting the data at an unbounded set of successful replica counts allows a sufficiently large one to be chosen later.

The [swap inequality](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14497-L14556) shows why a first moment alone is delicate. Write $b=(b_m,b_e)$, $P=(y,x)$, $E_0=(b_m,x)$, $a=d(x,b_e)$ and $D=d(y,b_m)$. An action $U$ fixes $P$ in first absolute moment. Squared-distance comparisons involve a second moment. Subtract $d(P,b)^2$ from $d(P,UE_0)^2$ **before** integrating the tails. The residual beyond $L$ is controlled by $O(\epsilon)$ and $\epsilon^{-1}\int_{\epsilon L}^\infty F_{b,UE_0}(u)\,du$. Take $L$ to infinity at fixed $\epsilon$, then $\epsilon$ to zero. Under the stated tail assumptions this gives $d(P,UE_0)=D$ in the limit. The four sides of $b,E_0,P,UE_0$ have lengths $a,D,D,a$. The diagonal squares are $a^2+D^2$ and at least $2a^2$. CAT(0) gives

$$
a^2+D^2+2a^2\le2a^2+2D^2,
$$

so $D\ge a$, with a square in the equality case.

## Monodromy and algebraic relations among periods

For a compatibly presented system at a number-field point, write $c_U$ for comparison from Betti to de Rham coordinates. The entries of the inverse are periods. The [period orbit theorem](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3210-L3247) descends the connected algebraic closure of the dyadic Galois image to a rational group $G$ in the Betti marking. It states

$$
P(c_U^{-1})=0\ \Longrightarrow\ P(gc_U^{-1})=0
\quad(g\in G(\mathbb C)),\qquad
\operatorname{trdeg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(c_U)\ge\dim G
$$

for polynomials with algebraic coefficients. The lower bound follows because multiplication by an invertible matrix preserves dimension. The hard tasks are defining the complex orbit and transferring the equation.

### Recovering rational directions from finite precision

The [transverse filtration theorem](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2633-L2660) compares bounded lists of measurements with the same wire instructions across embeddings. To see why even the central value of an analytic disk takes work, expand $J(z)v(z)$ in coefficients. Output $i$ equals $J_0v_i+\sum_{j<i}J_{i-j}v_j$. In [Fourier windows](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L8369-L8415) the frequencies are cyclic and a single coefficient has vanishing relative dimension. A positive fraction of frequencies must recover the central action with controlled contamination. The [comparison across places](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L8923-L8961) and [joint specialization](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L9679-L9730) feed those recovered measurements into the finite filtration calculus.

Let $S_2=\langle\Gamma e\rangle_{\mathbb Q_2}$ have codimension $c$. The [orbit estimate](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2730-L2750) controls both the rational form and the index of the integral orbit in its saturation. With nonzero elementary divisors $2^{l_i}$, its annihilator modulo $2^m$ obeys

$$
\log_2|\Delta_*|=mc+\sum_i\min(m,l_i).
$$

Each free coordinate contributes $m$ bits and the equation $2^{l_i}x_i=0$ retains $\min(m,l_i)$. Choose a minimal low-height rational space $D$ accommodating $2^j\Delta_*$ with $j=o(m)$. The density argument forces stability, so $D$ annihilates the entire orbit. The [count following stability](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2790-L2827) gives

$$
mc+\sum_i\min(m,l_i)\le o(m)+m\dim D\le o(m)+mc.
$$

Integrality forces $\dim D=c$ eventually, and then $\sum l_i=o(m)$. At $m\asymp\log k$ the index is $k^{o(1)}$. Reducing too early would lose exactly the digits needed to distinguish a large finite index from a missing direction.

### What if one line survived the quotient?

Suppose $e(c_U^{-1}v)=0$ for a Betti row and an algebraic de Rham column. Set $K=\bigcap_g\ker(eg)$ and $Q=U_B/K$ of dimension $q$. The [row transport](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3046-L3098) aligns basis rows at different embeddings before reduction. The [quotient argument](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3248-L3331) uses row images, avoiding a requirement that $K$ be a Hodge substructure.

If the line generated by $c_U^{-1}v$ survives in $Q$, retain its active weight $n$ in an auxiliary filtration with a single dormant index $-a$ and pure weight $a$. This allows an adapted quotient frame. Denote sizes after pushforward by $Y_Q,X_Q$. Comparison and the vanishing of the original row give

$$
2Rq-3aq+2\eta_0n\le Y_Q\le X_Q\le 2Rq+3aq.
$$

Choosing $n>3aq/\eta_0$ forces the line into $K$. Thus the translated rows annihilate the same column. Direct sums of dual tensor powers encode all monomials through a fixed degree as one linear evaluation. Applying orbit descent degree by degree supplies rational group equations and upgrades the linear conclusion to polynomials.

## Schanuel's conjecture over the complex numbers

The [differential formulation](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L384-L424) uses absolute field differentials

$$
w(z)=dz-d(e^z)/e^z .
$$

The analytic chain rule would make this expression zero. An arbitrary field derivation has no such continuity requirement. The exponential addition law makes $w$ rational-linear. Independence of the forms for $s$ rationally independent inputs forces transcendence degree at least $s$ for the field of inputs and outputs, because all the forms come from its differential space.

Adjoin $\theta=2\pi i$ in a minimal dependence and write $y_i=e^{z_i}$. When all endpoints are algebraic, [Kummer density and the fixed-line test](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L1002-L1030) apply to degree-bounded polynomials. Otherwise take $y_1$ transcendental. In the algebraic locus $W$ of $(\theta,z,y)$ write $t$ for the moving coordinate corresponding to $\theta$. The [affine group calculation](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L601-L663) uses the local map

$$
\Phi=(t/\theta,(z-\log y)/\theta),\qquad
\omega=\Phi^{-1}d\Phi=(dt/t,(dz-dy/y)/t).
$$

The fixed denominator disappears in the left logarithmic differential, which is algebraic. Minimality makes $A_x=\omega_x(T_xW)$ proper and excludes every nonzero rational translation. Indeed, quotient out a proposed direction $m$ by independent integral rows killing $m$. The shorter exponential tuple satisfies full differential rank. A proper space containing the eliminated direction could not project onto the whole quotient.

**Obtaining a subgroup germ.** For a candidate arithmetic subgroup of dimension $h$, the polynomial space in the argument has dimension $q=\binom{d+h}{h}$. Failure of germ containment limits the number of conditions at step $j$ to $Cj^{h-1}$. Each vector of truncated order $j$ contributes to $j$ positive steps. At truncation $n=Ld$ this gives the left side below, and the [translated evaluation estimate](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L1436-L1472) gives the right side.

$$
Ld-C h!L^h\le h(F')/q\le (3-\eta_0)d/\eta_0 .
$$

Choose $L$ first, then $d$, then increase the arithmetic scale. The subgroups can vary between sheets. [Constructibility](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L1728-L1765) transfers existence of a subgroup and a tangent moving $y_1$ to the original generic point.

**Producing a forbidden translation.** Take the algebraic closure of the graph over the inverse image of the subgroup germ. For group coordinates $(a,b)$ put $F=(z-\log y)/\theta-b$. Along the analytic graph $F$ vanishes. On the full tangent spaces of its algebraic closure, $dF$ is algebraic and has constant image $D$ on its maximal-rank open by density. On a projective model some prime divisor $E$ sees nonzero order of $y_1$. The [residue argument](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L664-L727) reads

$$
\operatorname{Res}_E(-\theta\,dF)
=(\operatorname{ord}_E y_1,\ldots,\operatorname{ord}_E y_s)\ne0.
$$

Exact meromorphic derivatives have zero residue. A constant row killing $D$ kills this residue too. The resulting integer vector in $D$ transports to $A_x$ because affine conjugation scales translations by a scalar. This contradicts minimality. The arithmetic argument supplies the germ, while the integer coordinates come from orders of zeros and poles.

## The Mumford–Tate conjecture for abelian varieties

For $W=H_1(A(\mathbb C),\mathbb Q)$ of an abelian variety over a number field and $M=\mathrm{MT}(A)$, the [main theorem](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L109-L165) identifies connected algebraic monodromy $G_\ell$ with $M_{\mathbb Q_\ell}$ for every prime. The manuscript points out why equality of commutants leaves room for failure. The symmetric cube representation places $\mathrm{SL}_2$ properly inside $\mathrm{Sp}_4$ and both commutants consist of scalars.

The [rational recovery of $D=G_2$](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L290-L380) applies orbit descent to **all matrix units simultaneously**. The columns together recover $c_g(u)=gug^{-1}$, so the rational span $S$ after descent is a unital algebra by $c_gc_h=c_{gh}$. Put $R=\{g\in M:c_g\in S\}^{\circ}$. The operators in $S_{\mathbb Q_2}$ preserve $\mathfrak d'=\mathrm{Lie}(D^{\mathrm{der}})$. Thus a tangent to $R$ induces a derivation of this semisimple Lie algebra. Subtract its inner generator. The remainder commutes with $\mathfrak d'$ and the common connected center, so equality of commutants puts it in the center Lie algebra. This recovers $R_{\mathbb Q_2}=D$.

The [normalizer proposition](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L381-L410) transfers normalization of a rational almost-simple factor from $G_\ell$ to $M$. The contradiction uses one determinant at several places. Failure of normalization lets the infinitesimal Hodge circle distinguish $m$ Hecke points. [Curve interpolation](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L614-L647) localizes in the image of the function recording that action. Disjoint shrinking balls on the original variety would lose the uniform constant in

$$
\deg_{L_n} C'\ge c_2\sum_{y\in S}\mathrm{mult}_y C'.
$$

Blowing up the centers and interpolating Taylor coefficients gives a nonzero determinant. At a positive fraction of complex embeddings, many conjugate rows share a chart. A [low-rank approximation](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L1190-L1243) to $q d_D$ of those rows has rank at most $q d_D/2$. Thus every nonzero determinant term must use at least half error rows, each with an exponential saving. First let degree $D$ grow with $m$ fixed. The product formula yields

$$
0\le C(k+1+n)-c\,m^{1/N}/(k+1)^C.
$$

The level and isogeny parameters $k,n$ grow at most polylogarithmically in $m$, giving the contradiction. Normality rules out a complementary semisimple ideal by the commutant argument. The [passage to every prime](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L367-L380) invokes Larsen and Pink. The [consequences and extension](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L150-L166) include the passage to 1-motives. The orbit theorem alone would have stopped at the rational group.

## Algebraic independence of odd zeta values

The [numerical claims](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L116-L170) concern independence of $\pi,\zeta(3),\zeta(5),\ldots$ over the algebraic numbers and the Hoffman basis indexed by words in $2,3$. The central problem is to prove that evaluating formal periods adds no relations.

To place truncated paths inside the orbit theorem, [resolve the relative cohomology](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L805-L855) of a base with faces $f_i=0$ by adjoining $u_iv_i=f_i$. When both variables vanish, the corresponding base differential supplies the Jacobian row. The retractions $e_i$ setting the pair to $(1,f_i)$ commute, so $\epsilon=\prod_i(1-e_i^*)$ is idempotent. On a vanishing face the two axes retract through the origin to $(1,0)$, so the corresponding factor kills that face. Where all $u_i\ne0$, the torus factors survive in degree one only. Relative cohomology thereby appears, after a degree shift and Tate twist, in an ordinary smooth affine presentation.

A second input is [dyadic density](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1060-L1116). If the arithmetic image misses a direction in the abelianized unipotent radical, a torus-equivariant functional annihilating it gives a nontrivial Tate extension that splits on the image. Higher Kummer theory rules this out. Lifts of a spanning set of the abelianization generate the nilpotent Lie algebra by iterated brackets. The cyclotomic character covers the torus.

For a function vanishing at comparison point $P_N$ on its torsor $T_N$, multiply $f(A^{-1})$ by a sufficient determinant power to get a polynomial. The [period orbit implication](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1118-L1171) gives $f(P_Nh^{-1})=0$ on the entire torsor, hence $f=0$. Now [shuffle multiplication](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1196-L1239) finishes the argument. A monomial with multiplicities $b_i$ in odd letters yields every word with these multiplicities with coefficient $\prod b_i!$. Distinct multiplicity vectors have disjoint support. The independent polynomial variable for $\zeta(2)$ and $\pi^2=6\zeta(2)$ give the remaining transcendence. Grouping Hoffman words by last letter yields the dimension series $1/(1-t^2-t^3)$.


## The conjectures of Leopoldt and Gross–Kuz’min

Fix an embedding $\iota_p$ of the algebraic numbers into $\mathbb C_p$ and normalize $L(a)=\log_p\iota_p(a)$ by $\log_p p=0$. The [logarithm theorem](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L205-L241) states that all polynomial relations over the algebraic numbers among a finite list of such logarithms are generated by their rational linear relations. The distinction between linear and polynomial relations becomes concrete when a regulator minor contains products of several logarithms.

### Copying a bit on a triangle

A [matrix product](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L1782-L1818) has an $n$-bit word and an auxiliary index of size $d_0$ at each endpoint. Each intervening station $i$ must see bit $i$. The desired tensor factors into an endpoint wire and $n$ three-site shared bits. Place the endpoints at $x,y$ and one station at $z$. In the plane the [normalized mean width](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L2033-L2096) equals half the convex hull perimeter. For each direction, total projection variation around a convex polygon is twice its projection range. Taking Gaussian expectation and normalizing a segment to its length proves the formula. The extra cost per bit visible at the third site is

$$
\gamma=\frac{|x-z|+|z-y|-|x-y|}{2},
$$

strictly positive off the segment. At $x=(-1/2,0), y=(1/2,0), z=(0,\rho)$ it is $\sqrt{1/4+\rho^2}-1/2$. To second order the saving vanishes as $\rho^2$ when the station approaches the midpoint.

In the manuscript's [repeated-block arrangement](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L1862-L1898), $A_0$ labels remain active, each matrix of order $H_0$ repeating $I_0$ times. The inactive index is shared at the endpoints only. The auxiliary coordinate travels down the chain. The logarithmic bound for the main part is

$$
\log_2(A_0 I_0 H_0)+\gamma(\log_2 A_0+2\log_2 H_0).
$$

The target costs about $n+\log_2 d_0+\gamma n$. For $A_0 I_0 H_0=2^n d_0$ the difference is $\gamma\log_2(I_0/(d_0H_0))$. Repetition helps only when it outweighs the auxiliary routes. The manuscript requires the logarithmic surplus divided by $\log U$ to diverge, alongside a state-size bound. Low-rank corrections can mix the inactive labels, so the proof must also factor those corrections through small spaces.

### Making repeated blocks from a polynomial relation

At the distinguished embedding, [cyclic translation](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L3506-L3536) reads a Fourier label one bit at a time. A shift of $u$ with $|u|<N$ in a cube of side $N$ disagrees with character multiplication on at most $|u|/N$ of the columns. The uncontrolled magnitude of those columns permits a rank estimate. On a coset $\lambda_0+T_W$, when the differentiation direction lies in a suitable rational subspace $W$, [the frequency action](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L3859-L3907) takes the form

$$
[f]'(\lambda_0+\lambda,t) E_\nu(\lambda,t)
=e(f(\lambda_0)/N) E_{\nu+\bar f}(\lambda,t).
$$

Here $\bar f$ is restriction to the lattice of $W$. Many ambient translations collapse to the same restricted translation. The lattice index hypothesis supplies room for repeated blocks of the resulting frequency matrices.

The polynomial relation holds at a target tuple $\ell$, while every interpolation sample $\gamma$ could miss its zero set. To [correct the differentiation direction](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L4949-L5058), homogenize a primitive integral polynomial $A$ of degree at most $k$ to a linear functional $\mathcal L_A$ on symmetric tensors. A pure power need never give a $p$-adic unit. For example, $Z^p-Z$ vanishes on all integers modulo $p$. The orbit sum $b_0$ of **distinct** basis tensors for a coefficient prime to $p$ avoids the multinomial factor, giving a unit $u=\mathcal L_A(b_0)$. Choose it using only coordinates fixed by $\tau C_\gamma^{-1}$. Then

$$
(\tau C_\gamma^{-1})^{\otimes k}
\left[(1,e_*)^{\otimes k}-A(\gamma)b_0/u\right]
=(\tau,e_*-\gamma)^{\otimes k}-A(\gamma)b_0/u\in\ker\mathcal L_A.
$$

At $\ell$ the disturbance is at most $|A(\ell)|_p$. At *every* complex sample the direction lies exactly in the same rational hyperplane. The [field trace](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L2580-L2608) combines local models into $T_{\mathrm{id}}^{\otimes t}=A'+Z+E$, with divisible integral $A'$, dyadic $Z$ and small relative Frobenius error $E$. Arithmetic comparison bounds the deficit in the logarithmic value of $Z$ by a constant. The triangular surplus on repeated copies forces it to diverge. This is a direct application of the Euclidean shared-label law within a number-theoretic proof.

### Extracting the two regulator ranks

The [logarithm kernel](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L950-L978) consists of algebraic numbers with some positive power in $p^\mathbb Z$. Neither real logarithm nor ordinary valuation kills $p$. [Center them](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L1106-L1187) using the number field norm, with $n=[K:\mathbb Q]$.

$$
\chi_\infty(a)=\log|j(a)|-n^{-1}\log|N_{K/\mathbb Q}a|,
\qquad
\chi_p(a)=v_p(\iota_p a)-n^{-1}v_p(N_{K/\mathbb Q}a).
$$

Both respect all rational linear relations among the original logarithms. The polynomial ideal statement forces every vanishing rational minor to vanish after substitution. Thus a nonvanishing substituted minor proves a lower bound for the original rank. On units, the real substitution gives Dirichlet's rank. For $p$-units choose $(\pi_w)=\mathfrak p_w^{h_w}$. Group embeddings by place. With local degrees $d_v$ and residue degrees $f_v$, the substituted columns are $f_wh_w(e_w-d/n)$. They span the coordinate-sum-zero hyperplane since $\sum d_v=n$. This gives rank equal to the number of places over $p$ minus one.

## The full $p$-adic Schanuel conjecture

In the [convergence disk](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L214-L265) $D_p=\{z:v_p(z)>1/(p-1)\}$ let $E=\exp_p$. For tuples $z$ in this disk of rational rank $r(z)$, the manuscript states

$$
\operatorname{trdeg}_{\mathbb Q}\mathbb Q(z,Ez)\ge r(z),\qquad
\dim_{\mathbb C_p}\langle dE(z_i)/E(z_i)-dz_i\rangle=r(z).
$$

The previous argument handles algebraic exponential values. To include transcendental values the proof transports Taylor conditions on algebraic approximations across several embeddings.

For finite-dimensional rational $U$, choose a basis $u$ inside the disk. Set $t_k(U)=\operatorname{trdeg}_k k(u,Eu)$ and let $\rho_k$ be the rank of the discrepancy forms relative to $k$. Clearing denominators in a rational basis change gives power relations among exponentials, preserving $t_k$. The [rank formula](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L930-L970) is

$$
\rho_k(U)=\dim_{\mathbb Q}U+\min_{V\subseteq U}\bigl[t_k(V)-\dim_{\mathbb Q}V\bigr].
$$

For each $V$, the discrepancy forms lie in the entire differential span, so the deficit from $\dim V$ cannot exceed the total number of relations on $U$. Equality is attained on the sum of the minimal rational subspaces carrying relations. Coordinate elimination expresses every relation as a sum from those subspaces. On each minimal subspace the forms already span the entire relevant differential space. This explains the minimization over rational subspaces even when the desired statement concerns one tuple.

### Comparing solution lengths at two places

Both [log-volume increments](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L4056-L4080) use

$$
V(s)=D^{-1}\sum_{i=1}^D(\theta\log\sigma_i-s)_+.
$$

At infinity $\sigma_i$ are singular values, at $p$ absolute values of elementary divisors. Scanning $s$ measures integrated tails. The [distance theorem](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L6262-L6287) gives equal limiting laws in the two common cases. In the arc case it gives convex-order domination, hence $d_p\le d_\infty$. [Taylor transport](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L11114-L11137) expresses rank as domain length minus kernel length. The one-sided comparison is enough for an upper bound on arc rank. Equality at a common point needs bounds for inverses on images. Arbitrarily small coefficients can change rank even when their size is harmless to a norm estimate.

Two concrete changes of representation make this comparison possible. [Arithmetic frames](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L9535-L9554) combine all roots of a monomial at once to exploit cancellation from polynomial dependence on the sheet number. At the prime two, [base-five labels](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L12203-L12245) replace normalized binary Fourier labels. One Walsh matrix has elementary-divisor valuations $-1/2,1/2$. In its $B$-fold tensor power the valuations $j-B/2$ have multiplicity $\binom Bj$. Their mean vanishes, yet their variance is $B/4$. A character matrix for a group of order $5^b$ normalized by $5^{b/2}$ and its inverse are both integral at two and unitary at infinity.

### Why short blocks of digits suffice

The [simultaneous realization](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L2374-L2417) lets receivers measure only short segments. Filter by divisibility. A shifted falling-factorial basis makes each segment's evaluation matrix triangular, giving [determinant and final comparison](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L2828-L2895)

$$
L^{s_k\sum_{\beta\in\mathcal A}|\beta|}
\prod_{\beta\in\mathcal A}\prod_{r=1}^h\beta_r!,
\qquad \mathcal A=\{\beta\ge0:|\beta|\le d\}.
$$

At fixed $d,h$ its valuation is $o(\log k)$. Factorials vanishing modulo $L$ therefore cost zero normalized length. Summing the image lengths bounds the common solution length from above. The contact bound gives the opposite inequality. Appending a slack coordinate $d-|\beta|$ makes weak compositions of $d$ into $h+1$ parts, so the average degree is $hd/(h+1)$. Cancellation leaves

$$
wR\le\frac{2(B_0h+1-\eta)}{h+1}d+\frac{wC_0R^h}{\binom{d+h}{h}}.
$$

Choose $d=\lfloor R^{n/(n+1)}\rfloor$. The right side is $O(R^{n/(n+1)})$ uniformly in $1\le h\le n$, whereas $wR\ge2\eta_*R$. This contradiction depends on [fixing the positive lower weight](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L12991-L13053) independently of $R,d$.

## Effective Zilber–Pink for mixed Shimura varieties

In a fixed projective embedding let $a(Z)$ be the dimension of the smallest special subvariety containing $Z$ and $\delta(Z)=a(Z)-\dim Z$. A relatively closed irreducible $Z$ in $Y$ is optimal when each strict irreducible enlargement inside $Y$ increases defect. The [two theorems](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L202-L268) bound $\sum_{Z\in\mathrm{Opt}(Y)}\deg Z$ by a recursive function of the degree of irreducible $Y$, and give a listing algorithm under the specified congruence-level and algebraic input assumptions. The algorithm takes fixed data describing canonical periods and cover maps.

### Winning one dimension through Taylor conditions

[Finite-precision comparison](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L2831-L2877) supplies small rational bases of generic Hodge tensors and a submersion for the frame discrepancy $\Phi=c^{-1}\sigma$ on the relevant locus to the generic Mumford–Tate group. The comparison applies to representatives with the manuscript's separation property at its chosen scale. It also supplies one such representative on the period graph.

Suppose rank falls to $r_0<h$ for target dimension $h$. Restrict polynomials of degree at most $d_0$ to the group. There are at least $\binom{d_0+h}{h}$ independent restrictions. At a center $b$ test $p(\Phi(z)^{-1}\Phi(b))$. The argument equals the identity at $b$, and Taylor coefficients can be written in terms of the algebraic connection. Vanishing through order $j-1$ imposes at most $\binom{j+r_0-1}{r_0}$ conditions. Sum and divide by the polynomial space dimension. The [mean truncated order](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L3251-L3291) satisfies

$$
\mu\ge n-\frac{\binom{n+h-1}{h}}{\binom{d_0+h}{h}} .
$$

For $n=A d_0$ the lower bound is $A d_0-O_A(1)$. Evaluation at the identity kills every positive step. Transport its small image to enough translates to separate the polynomial space. An upper bound $\mu\le C'd_0$ independent of $A$ contradicts the lower bound.

Compared with complex Schanuel, [two new costs](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L11907-L11937) appear. The translates span only a finite-index lattice, and the locus carrying Taylor conditions changes with arithmetic scale. Parallel jets in a fixed ambient space keep the required templates fixed. The [embedding selection estimate](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L6531-L6552) bounds distinct calls through

$$
1+\log k+\sum_{(V,x)}(1+\log k+h(x))\le\delta k^\alpha ,
$$

where $\delta$ here is the least packet mass. Together with [active length](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L7304-L7335) and [specialization](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L8512-L8530), the common scale preserves the positive fraction needed to bound the mean.

### From a nearby point to a global degree bound

Start with an optimum $Z$ of dimension $s$. [Sampling](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L3003-L3046) arranges that the closure $Y$ of the base projection of the controlled locus $T$ contains $Z$. Write $d_B=a(B)$ for the flag orbit dimension in the canonical variation. Map $(x',\sigma)$ to $(x',\sigma^{-1}F_{\mathrm{dR}}(x'))$. The [dimension argument](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L3121-L3215) bounds the image above by base dimension plus $d_Z$ from the flag equations. For the lower bound, correct $s$ approximate horizontal vectors using an invertible minor with controlled inverse. Their projected independence survives. Submersion supplies a further $d_Y$ directions, giving

$$
d_Y+s\le\operatorname{rank}(d\pi|_{T_qT})\le\dim\overline{\pi(T)}
\le\dim Y+d_Z .
$$

This is $\delta(Y)\le\delta(Z)$, forcing $Y=Z$. The equations now bound the degree and Chow point complexity $B$, and the first comparison bounds Hodge basis size $H$. With $u=\max(B,H)$ both would be $u^{o(1)}$ along an unbounded sequence. [Counting Chow forms](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L1170-L1218) and [reducing bounded-degree families](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L954-L984) turn individual bounds into the asserted sum.

## How the mechanisms differ

The most direct geometric intervention in these eight texts is the off-segment station. Removing its additional contribution eliminates the deficit separating two matrix products of the same ambient dimension. The other recurrent intervention is a dimension count on jets. Losing one independent local variable saves an entire power in the number of Taylor constraints. That power becomes decisive only if translated evaluations still separate the space with uniform weight. These arguments identify distinct prerequisites for using the mathematics elsewhere. A proposed computational application would need explicit local maps and compulsory shared labels for the first argument, or a finite jet model with independently accessible translates for the second.

---

[All chapters](../README.md#reading-order) · [← 14 · Transfer across places](transfer.md) · [17 · Heights and integral points](heights.md) →
