# Recovering the maps and measuring their determinants

The rank of a localization map determines the dimension of its kernel once the domain is known. To identify a Selmer group one needs the actual map with its local conditions. To calculate a leading coefficient one needs the integral volume as well. Papers III and IV make these transitions separately.

## The degree where direct comparison breaks

Take a number field $k$, the allowed set of places $S$ and a finite continuous coefficient module $M$ as in [Paper III](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L317-L377). Let $D$ be the rectangle, $W_D$ the functor placing ordinary coefficients on it and $r$ the number of active axes. Compare compactly supported Galois cohomology to the section complex via

$$
\alpha^j:W_D(H_c^j(k,S;M))\longrightarrow R_c^j(k,S;M).
$$

The [finite comparison](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L13663-L13671) gives an isomorphism for $j<r$ and an injection for $j=r$. For nonzero $M$ the [top cokernel](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L14826-L14852) has quotients of arbitrarily large length. Taking two axes and identifying the two degree-two groups would already break the argument.

How, then, can two axes suffice? [Auxiliary changes of coefficients](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L345-L377) supply additional diagrams. They allow recovery of the derived global-to-local arrow, including coefficient boundaries, in all degrees. That statement uses the family of diagrams. The direct comparison with any one member retains the degree restriction.

To see why the arrow matters even for free modules, compare multiplication by $1$ and by $p$ on $\mathbf Z_p$. All source and target ranks agree. After tensoring with $\mathbf Q_p$ both arrows are invertible. The integral cokernels have lengths zero and one over $\mathbf Z_p$. In the same way a comparison preserving only ranks loses precisely the sort of information that contributes to a determinant.

## A finite level can report torsion in the wrong degree

Fix a finite free $\mathbf Z_p$-lattice $T$ as in [recovery from lengths](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L505-L542), and write $L^j=H_c^j(k,S;T)$. In the direct range $j<r$, the coefficient sequence and [integral comparison](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L29326-L29343) give

$$
0\to W_D(L^j/p^m L^j)\to R_c^j(k,S;T/p^m T)
   \to W_D(L^{j+1}[p^m])\to0.
$$

Reduction on the last term acts by $p$. If its torsion exponent divides $p^b$, the transition across $b$ levels kills it. Thus it disappears in the inverse system even when its length stays positive at every level.

For $k=\mathbf Q$, $S=\{2,\infty\}$ and trivial $T=\mathbf Z_2$, Paper III obtains normalized lengths $m\log 2$ in degree one and $(m+1)\log 2$ in degree two on three active axes. The extra $\log 2$ comes from degree **three**. The real character producing it does not lift another level.

Here is an independent way to read the elementary divisors once the neighboring contribution has been separated. If $L=\mathbf Z_p^d\oplus\bigoplus_i\mathbf Z/p^{b_i}$, put $a_m=\log_p|L/p^m L|$. Then

$$
a_m=md+\sum_i\min(m,b_i),\qquad
a_m-a_{m-1}=d+\#\{i:b_i\ge m\}.
$$

The limiting slope gives the rank. Each drop in slope counts the factors ending at that exponent. For $d=1$ and $b_i=1,3,3$, the sequence begins $0,4,7,10,11,12$. Reading the constant term alone would only give total torsion length seven.

## Why all local isomorphisms may still leave an error

[Paper III, Theorem 7.10](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L3056-L3067) associates local translations to identifications of Haar volume lines for a rational exact sequence. In the paper's convention a scalar matrix $P$ on $h$ copies of the realization of $L$ acts by $-r(L)\log|\det P|_v$. A rational exact sequence has absolutely summable shifts with zero sum. For a [closed sequence of exact identifications](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L3114-L3121) the chosen intermediate origins telescope.

For example take $r(L)=1$ and $\det P=12/5$. At $\infty,2,3,5$ the shifts are $-\log(12/5),2\log 2,\log 3,-\log 5$. They sum to zero. If the real basis alone changes by a further factor of $2$, the sum is $-\log 2$. One must exhibit a common arithmetic change before applying the product formula.

More subtly, for a map $F$ of bounded complexes that becomes a quasi-isomorphism at one place, the manuscript's [formula with defect](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L3180-L3200) reads

$$
\sum_v d_v(F)=
\sum_j(-1)^j\ell\big(H^j(\operatorname{Cone} F)\big).
$$

Realization at every place can miss this term. Even a zero alternating sum allows opposite parities to cancel. Concentration in one parity gives a converse. This is why the later proof constructs an actual loop of exact identifications.

## Where the regulator enters

Work over $\mathbf Q$ in [Paper IV](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L280-L298). Let $A$ have dimension $g$ and rank $r$. Bases of points modulo torsion on $A$ and its dual play different roles. The dual points specify a Bloch extension of $A$ by $r$ copies of the multiplicative group. The points of $A$ supply lifts in this extension. Write $G$ for the extension.

In [the real calculation](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L1065-L1096) the last $r$ Lie coordinates are replaced by logarithms of norms. The change is triangular of determinant one. Period columns have zero lower coordinates and the lifted point columns record the height pairing. In the normalization with the paper's auxiliary integer $m$,

$$
P_G\ \longmapsto\
\begin{pmatrix}
 U_A & *\\
 0 & -2m(\langle P_j,Q_i\rangle)_{ij}
\end{pmatrix},
\qquad
|\det P_G|=\frac{\Omega(A)}{c_{\infty,A}}(2m)^r R_A .
$$

The regulator appears by taking this determinant. The auxiliary index and the component factor still have to be reconciled with the finite lattices.

```mermaid
flowchart TD
  A["Integral localization maps"] --> B["Marked Selmer triangle"]
  B --> C["Finite lattice exponents"]
  D["Period columns"] --> E["Height determinant"]
  C --> F["Punctured volume"]
  E --> F
  G["Exact decomposition"] --> H["Relative or absolute value"]
  F --> H
  I["Arithmetic volume shifts"] --> H
```

The [compact complex comparison](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L32009-L32044) preserves the arrows to the local complexes. At the coefficient prime the [marked Selmer triangle](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L36594-L36607) uses a Frobenius-fixed lift for the local term. With a full set of marks the [finite translation](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L36698-L36719) is $\rho_{p,G}=-m_{p,G}\log p$ on the negative Lie line. The signed $m_{p,G}$ are integral lattice indices in determinant coordinates. Multiplication by $p^{m_{p,G}}$ in the volume formula reverses the sign of that local translation.

With the prescribed $S$, $D_{A,S}$ the product of the omitted Euler polynomials in shifted coordinates, $b_S=\prod_{p\in S_f}(1-p^{-1})$, and $\mathcal B$ the BSD expression, the [punctured volume](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L2248-L2268) is

$$
\mathcal V_S(G)=|\det P_G|\prod_p p^{m_{p,G}}
                =\mathcal B(A/\mathbf Q)\,D_{A,S}(0)b_S^r.
$$

## What remains undetermined

[The exact decomposition](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L485-L509) reads $\Psi_G=\Phi_A+r\Phi_+$ almost everywhere. The plus sign denotes the split torus. An additive constant at this step would multiply a leading coefficient. In the central comparison of the restored potential, the outstanding terms have the form

$$
P_A(z)-\log\mathcal B(A/\mathbf Q)
=r\big(\log b_S-\tfrac12\Phi_+(z)\big)+\sum_v\rho_{v,G}+o(1)
$$

in planar density. A limit in planar density alone does not permit evaluation along a chosen ray. Paper IV states what follows if the difference has a harmonic representative on the punctured disk.

For two lists of equal total rank the torus terms cancel. Geometric isogeny then permits [repeating over conjugates](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L52142-L52165), turning the Lie determinant into $N_{K/\mathbf Q}(\det df)\in\mathbf Q^\times$. The same determinant can be realized on a reference coordinate. The two paths now close and the product formula cancels the difference of shifts. This proves a **ratio**. To determine one absolute value the next paper must fix the remaining normalization.

---

[All chapters](../README.md#reading-order) · [← 27 · Arithmetic sections](synthetic.md) · [29 · The leading coefficient](leading-term.md) →
