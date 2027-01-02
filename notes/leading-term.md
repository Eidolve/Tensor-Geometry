# The coefficient that a rank calculation cannot see

For an abelian variety $A$ over a number field $K$ let $z=s-1$ and $r=\operatorname{rank} A(K)$. [Paper VII, Theorem 1.1](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L155-L191) states that $L(A/K,1+z)/z^r$ extends as a single-valued holomorphic unit to the union of $\operatorname{Re}z>0$ with a disk around zero, with value

$$
\frac{L^{(r)}(A/K,1)}{r!}
=\mathcal B(A/K)
=\frac{\Omega_K(A)\,R_K(A)\,\#\mathrm{Sha}(A/K)}
{\#A(K)_{\mathrm{tors}}\,\#A^\vee(K)_{\mathrm{tors}}}
\prod_{v\nmid\infty}c_v(A).
$$

Here $\mathrm{Sha}$ denotes the Tate–Shafarevich group. The regulator is the absolute determinant of the summed Poincaré height pairing on bases modulo torsion for $A$ and its dual. The empty determinant is one. In dimension one over $\mathbf Q$, self-duality explains the square of the torsion order in [Paper V](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex#L185-L209).

For perspective, [386.1](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L273-L278) determines the order for rational elliptic curves, and [386.2](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L176-L179) establishes finiteness over number fields. Multiplication of a germ by any nonzero constant preserves its order. The logarithmic potential separates the three unknowns.

$$
L(1+z)=z^r u(z),\qquad
\log|L(1+z)|=r\log|z|+H(z),\qquad H(0)=\log|u(0)|.
$$

The singular mass fixes $r$. Adding a real constant to $H$ changes the modulus. Multiplying $u$ by a complex unit of absolute value one preserves even the whole potential. These are three separate tasks in the proof.

## Route through elliptic quotients

The example in [Paper V](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex#L210-L241) uses $E:y^2+y=x^3+x^2-2x$ and its twists $F_0,F_1$ by $-2,-1$. The [two-descent calculation](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex#L13595-L13616) gives ranks $2,0,1$. The quotient

$$
U(s)=\frac{L(E,s)L(F_0,s)}{L(F_1,s)^2}
$$

has order $2+0-2=0$. Equality of dimensions and equality of ranks play different roles. In [the Euler quotient comparison](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex#L608-L626), the exponents sum to zero. In [the central comparison](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex#L628-L675), equal ranks cancel the split tori and geometric isogeny matches the Lie determinants. The [elliptic zero theorem](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L202-L205) fixes the positive sign on the real ray. Consequently

$$
\frac{\tfrac12 L''(E,1)L(F_0,1)}{L'(F_1,1)^2}
=\frac{\mathcal B(E)\mathcal B(F_0)}{\mathcal B(F_1)^2}.
$$

### Why this still needs calibration

Write $\delta_i=\log(L^*(E_i)/\mathcal B(E_i))$ for positive coefficients. Any identity tested only on combinations $\sum n_i=\sum n_i r_i=0$ is unchanged by replacing $\delta_i$ with $\delta_i+a+b r_i$. Two independent absolute inputs are needed to eliminate these two freedoms on a twist family.

[The general proof](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex#L682-L725) takes rank-zero and rank-one twists $T_0,T_1$ of $E$. It compares $T_0$ to the fixed curve $E_*:y^2=x^3-x$ at the higher weights $n=(p-1)p^j$ for each prime $p$. These weights tend to zero $p$-adically. The determinant sections are regular and nonzero at weight zero, so their valuations there are locally constant. Equality at the sampled weights gives equality at zero. The two resulting ratios are **positive rationals**. Equality of all prime valuations therefore identifies their values. The known rank-zero formula fixes the first ratio at one.

A second comparison uses the rank-one twist $E_*^{(5)}$ and the equal-rank surfaces $T_1\times E_*$ and $T_0\times E_*^{(5)}$. For rank $r\ge2$, compare $E\times T_0^{r-1}$ with $T_1^r$. This explains why proving the quotient identity alone would leave the argument unfinished.

## General dimension and the two proofs in VII

```mermaid
flowchart TD
  A["IV · Marked central volume"] --> B["VI · Regular part at zero"]
  C["VI · Common Lie coordinates"] --> B
  D["V · Harmonicity in all dimensions"] --> B
  D --> E["VI · Euler comparison"]
  F["VII · Frobenius cancellation"] --> G["Positive real continuation"]
  B --> H["Modulus on the overlap"]
  E --> H
  H --> I["VII · Full leading coefficient"]
  G --> I
```

[The first proof](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L394-L429) uses [VI's geometric comparison](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L301-L348). Relative comparisons leave a Galois-invariant additive discrepancy on geometric isogeny classes,

$$
\delta(\bar A)=\frac{1}{[K:\mathbf Q]}
      \log\frac{|u(0)|}{\mathcal B(A/K)}.
$$

An absolutely simple surface need not contain any elliptic factor. Additivity plus all elliptic formulas would still leave that class free. [VI removes the discrepancy](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L1790-L1806) by realizing the local Lie coordinates as one arithmetic isomorphism, then applying the volume product formula.

[The second proof](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L434-L507) measures one unit of rank by the residue of the zeta function. It uses [the harmonicity theorem of V](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex#L436-L455) for arbitrary dimensions. It can dispense with the elliptic leading coefficient of V. Conversely V proves its elliptic formula independently of the conclusions of VI and VII. At the level of papers the citations run both ways. At the level of these particular theorems their roles are distinct.

### Step 1. Realize the same coordinates at all places

For a finite diagram of semiabelian varieties over a field splitting the tori, [VI's coordinate theorem](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L711-L725) gives

$$
J_P(G)\simeq W\otimes_{K,\alpha_P}\operatorname{Lie}(G).
$$

Its realizations are the Betti–Lie map at infinity and the finite jet comparisons in intrinsic Lie coordinates. The [descent statement](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L14042-L14062) controls the map **and its inverse** with a common denominator. In [the marked volume proof](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L18167-L18248) the determinant path then closes. The finite changes from volume coordinates have determinant of absolute value one. [III's product formula](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L3056-L3067) sums the translations around the loop to zero. This is the step for which independently chosen local bases would fail.

### Step 2. Remove the auxiliary factors

Put $B=\operatorname{Res}_{K/\mathbf Q} A$. Over a rational prime the local Euler polynomial of $B$ is the product of those for $v\mid p$ with the argument replaced by its $f_v$-th power. This [includes bad and ramified places](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L314-L342). The period has a factor $|D_K|^{-\dim A/2}$ because an integral basis has covolume $\sqrt{|D_K|}$ per Lie coordinate with complex measure $2\,dx\,dy$. The summed height and the full localization kernel are preserved. [VII explains the transport of the arithmetic side](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L439-L460).

For the marked extension of $B$, combining [VI's identity](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L18295-L18306) and the [punctured volume](comparison.md) gives

$$
P_B(z)-r\log|z|
=\tfrac12\Psi_G(z)-\log|D_{B,S}(z)|-r\log|z\zeta^S(1+z)|.
$$

The first term at zero is $\log(\mathcal B(B/\mathbf Q)D_{B,S}(0)b_S^r)$. The other two terms remove exactly $\log D_{B,S}(0)$ and $r\log b_S$. Thus $H(0)=\log\mathcal B(A/K)$. VI also gives [a shorter argument using coordinates only on the abelian variety](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L18335-L18343).

### Step 3. Show the determinant computes the Euler function

On a right-hand subdomain let $h_S=\Phi_{m,S}-2\log|U^S|$ be the discrepancy for a fixed integral combination of coefficients. [VI, the common subchart argument](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L3806-L3863), changes $S$ by omitting one good prime. Both terms change by the same local logarithm. Thus **the same harmonic function** can be studied with fixed $S$ for growth and with moving $S(T)$ for decay. Polynomial area growth gives an exponential lower bound on distant disks if this function is nonzero. With the small primes removed the Euler tail is $O(e^{-cT^2})$. A separate estimate for the section determinant gives decay faster than $e^{-aT}$ for every fixed $a>0$. Uniqueness forces zero discrepancy. Harmonic continuation and restoring the local factors give [the Euler identity](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L497-L510).

### Step 4. Select the branch

A positive local factor at $s=1$ does not settle the sign. The paper [illustrates the obstruction](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L194-L207) with $\zeta(s-1/2)$, whose pole interrupts the positive real path. Paper VII proves [a holomorphic logarithm on $\operatorname{Re}s>1$](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L527-L563) using [Frobenius cancellation](frobenius.md).

On a small disk let $h$ be holomorphic with real part $H$ and $h(0)=H(0)$. On the right half of the disk, the ratio

$$
\frac{L(A/K,1+z)}{z^r e^{h(z)}}
$$

has modulus one, initially almost everywhere and then everywhere by continuity. The open mapping theorem makes it constant. On the positive ray $L$ is positive and the phase of $e^h$ tends to zero. The constant is one. [The last lines of VII's second proof](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L481-L507) thus recover the value with sign.

This local conclusion is compatible with a much subtler continuation problem away from the center. [VI's theorem on the logarithmic derivative](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L807-L831) gives a meromorphic function with real residues for $A/\mathbf Q$. Single-valued meromorphic continuation of the original Euler germ on the whole plane would require integrality of all those residues.

---

[All chapters](../README.md#reading-order) · [← 28 · Localization and volume](comparison.md) · [30 · Frobenius traces](frobenius.md) →
