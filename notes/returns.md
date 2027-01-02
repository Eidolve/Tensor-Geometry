# From a fixed functional to multiplicities of zeros

There are three spectra in this argument. A point in Strassen's spectrum assigns a value to every tensor in a semiring. A spectral measure in Paper I describes a quadratic cost on translated sections. A time generator in Paper II acts on a Hilbert space. Confusing any two of them hides most of the work.

## How a dimension enters a quadratic form

Work on a marked level with compact label group $G$. Impose a profile $P(x,g)$ of vanishing conditions in a family of width $w$. Take $P$ nonnegative, bounded, Borel and of bounded time support, with mass $\mu(P)<w$. The [section theorem](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L13267-L13315) computes ranks on rectangles, including restrictions after previous vanishing. The [convolution estimate](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L16275-L16294) controls intersections with an averaged translate. For the finite-energy tests in that proposition,

$$
\sqrt{\mathcal E(F+A*B)}
  \le\sqrt{\mathcal E(F)}+\sqrt{\mathcal E(A)\mathcal E(B)}.
$$

The proof adds random translates successively. Assuming convexity of the unknown energy at the outset would beg a question. Compare the [earlier argument](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L17257-L17269) in synthetic arithmetic cohomology.

The [spectral representation](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L16549-L16577) removes a term linear in the residual rank. With Haar probability $dg$, write

$$
A_{\rho,t}(P)=\int e^{(1/2+it)x}P(x,g)\rho(g)^{-1}\,dx\,dg .
$$

Then $h_w(P)-(w-\mu(P))\nu(P)$ equals
$\frac12\sum_{\rho,t}m_\rho(t)\|A_{\rho,t}(P)\|_{{\mathrm{HS}}}^2$ in the paper's normalization. Here $h_w$ is a section cost, distinct from projective height. Multiplicities belong to the atomic part. The result identifies a positive discrete measure there. The full transform in the theorem is a signed measure.

**Why positivity alone fails.** A coefficient $m=3/2$ gives a positive squared norm at every frequency. At a nonreal frequency the three-copy count would contain $m(m-1)(m-2)=-3/8$. More generally, for $m$ strictly between $j$ and $j+1$, the falling factorial of length $j+2$ first becomes negative. The hard step in [I, §14](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L17950-L17962) is realizing these constraints by nonnegative ranks. At frequency zero in real type the argument uses half the mass and gives even multiplicity.

**Why integrality alone fails.** An integer can still overcount actual forms. [II, Theorem 4.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex#L1487-L1499) bounds a family by its degree. The converse constructs independent elliptic families from measured bases on the same arithmetic, [II, Theorem 17.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex#L17659-L17672). [Taking both bounds together](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex#L18910-L18928) identifies the number of copies. [Theorem 22.3](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex#L21901-L21924) realizes them on the positions of the curve.

## Why the return period fixes the local factor

Over a prime $p$, a residue-degree-$f$ cycle of sheets modulo inertia closes after $f$ steps of length $\log p$. Thus the period is $\log q$ with $q=p^f$ [on the cover](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27911-L27923). For a single return operator $U$ and $z=q^{-s}$, the identity

$$
-\frac{d}{ds}\log\det(1-zU)^{-1}
 =(\log q)\sum_{j\ge1}\operatorname{tr}(U^j)q^{-js}
$$

follows by expanding the logarithm where the series converges. The coefficient carries $\log q$, with the $j$ canceled by differentiation. The physical time is $j\log q$. Two places of the same norm contribute at the same times. Summing the distribution first loses their individual labels.

At a ramified place [Paper III](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/III/paper.tex#L247-L266) uses the model $W_{F_v}\times\mathrm{SU}(2)$ and writes the restriction as a sum of $E_k\otimes\operatorname{Sym}^k\mathbb C^2$. On the latter factor integrate against $\det(1-ru)^{-1}$ with $r=q^{-j/2}$. Its power series has the characters of the symmetric powers as coefficients. Schur orthogonality gives $r^k/(k+1)$ times the identity. Tracing cancels $k+1$. Averaging over inertia leaves $E_k^{I_v}$, so the contribution to the Euler product is

$$
\prod_k \det(1-q^{-s-k/2}\Phi_v\mid E_k^{I_v})^{-1}
$$

in the arithmetic Frobenius convention. The finite return sees one end of a monodromy block. The conductor can depend on the whole block.

For a sharp check, take the [two nodal readings](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/III/paper.tex#L672-L678) $p^{-1/2},p^{-1}$. If both came from powers of a single determinant-one plane after inertia acts trivially, Cayley–Hamilton would give second trace $p^{-1}-2$. The contradiction accounts for the need to detect the extra compact factor. [III, §14](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/III/paper.tex#L10725-L10742) addresses faithfulness.

## Why the real part is one half

Degree scales by $e^x$ under time pullback. A height norm therefore scales by $e^{x/2}$. After division by this factor one has a strongly continuous unitary group $e^{ixD}$, so $D$ is self-adjoint. This places the degree-one exponents on $\frac12+i\mathbb R$. It leaves the identification with zeros to be proved.

[IV, positive times](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L677-L684) compares the alternating spectral trace with the local terms just calculated. Tests supported away from zero miss distributions supported at zero. The [regularized determinant](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L810-L823) fixes the normalization of the gamma and Euler factors. The [full trace formula](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L2533-L2544) also sees the term at zero needed for reflection. For a finite-dimensional continuous unitary coefficient $V$ on the simultaneously marked curve the [completed divisor](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L154-L175) is

$$
\operatorname{ord}_s\Lambda(V,\cdot)=
 \dim H_F^1(V^\vee)_s-\dim H_F^0(V^\vee)_s-\dim H_F^2(V^\vee)_s .
$$

The minus signs allow poles in degrees zero and two. For Hecke characters [Paper II](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex#L22667-L22681) already provides a comparison. The construction imports earlier Dedekind and Artin results. To apply the displayed formula to an arbitrary cusp form one still has to construct its coefficient and identify its local data. That is the subject of [the next chapter](cuspidal.md).

---

[All chapters](../README.md#reading-order) · [← 32 · One functional across all places](prices.md) · [35 · A common Hecke eigenfunction](cuspidal.md) →
