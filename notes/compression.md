# What survives a change of computational model?

Three references in family 379 play different roles. A lower bound for determinants gives the earlier scale of the permanent problem. A packing argument gives a way of arranging wires that several decompositions can share. A subexponential algorithm fixes the precise strength of the hypothesis in a later lower bound for tape machines. Following the notation alone can hide all three distinctions.

## A cubic obstruction from a smooth section

[108.1, definition and theorem](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/introduction.tex#L24-L49) asks how small an affine determinant can approach the permanent over $\mathbb C$. Write $\operatorname{bdc}(f)$ for the least order $n$ at which determinants of matrices $A_0+\sum x_jA_j$ converge coefficientwise to $f$. Only the outputs have to converge. The entries can diverge. For $m\ge 1408$ the paper obtains

$$
\operatorname{bdc}(\operatorname{per}_m)\ge \frac{m^3}{5\,529\,600e}.
$$

The proof needs orders of magnitude in two independent dimensions. A smooth homogeneous form of degree $r$ in $d$ variables costs at least $(r-1)(d-1)/(4e)$ in determinant order. The permanent admits a fixed affine substitution yielding such a form with $r$ linear and $d$ quadratic in $m$. The word *fixed* carries the border argument. Applying one substitution to the entire sequence preserves convergence and matrix order.

### Why smooth forms are expensive

Take a form $G$ defining a smooth projective hypersurface and put $h=d-2$. Intersect $G=0$ with $h$ general first polars $\partial_{w_i}G=0$. Smoothness makes the polar system free of base points on the hypersurface. Transverse intersection and the product of degrees give $\mu=r(r-1)^h$ simple points, all visible in one affine chart. The [persistence argument](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/polar.tex#L205-L231) uses the implicit function theorem at each point. Every sufficiently close approximating polynomial has at least $\mu$ such solutions in disjoint neighborhoods. The directions stay fixed in the ambient space even after restriction to a chart.

For an approximating determinant $Q=\det A$, simplicity forces corank one at each selected point. Higher corank would kill every first derivative of $Q$, so the first equation would have a zero Jacobian row. Let $p$ and $b$ represent the right and left kernel lines. The adjugate is a nonzero multiple of $pb^\top$. Each polar now says $b^\top(\partial_{w_i} A)p=0$.

The [lift to kernel coordinates](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/polar.tex#L245-L300) adds $n$ right equations and $n-1$ left equations. One left equation follows from the others on a common chart where the corresponding right coordinate is nonzero. An invertible minor eliminates the auxiliary coordinates locally and preserves simple zeros. With $H,U,V$ marking the base, right and left projective coordinates, the [multidegree count](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/polar.tex#L351-L399) becomes

$$
\begin{aligned}
\mu &\le [H^{h+1}U^{n-1}V^{n-1}]
 (H+U)^n(H+V)^{n-1}(U+V)^h\\
 &\le 2^h\binom{2n-1}{h+1}.
\end{aligned}
$$

The second line sums all coefficients with the same $H$ degree. Taking roots gives $n\ge (h+1)\mu^{1/(h+1)}/(4e)$, hence the [smooth lower bound](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/polar.tex#L408-L434). Other components of the lifted equations can have positive dimension. Counting the selected simple lifts avoids a global finiteness assumption.

### Manufacturing smoothness from the permanent

Set $k=\lfloor m/11\rfloor$, $q=\lfloor(k-1)/3\rfloor$, $r=k-2q$ and $D=\operatorname{diag}(\theta_1,\dots,\theta_k)$. Consider

$$
G_D(X)=[s^qt^q]\operatorname{per}_k(X+sI+tD).
$$

The [selector](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/selector.tex#L55-L153) turns the coefficient operation into one affine substitution. Color the two extra diagonal choices separately. For each color a matching gadget with $k-q$ extra rows and columns forces exactly $q$ distinguished edges, contributing $((k-q)!)^2$ completions for each selected set. A three-row coupling for each colored edge of weight $w$ contributes $-2$ if both choices are absent and $-2w$ if both are present. Mixed choices cancel. With $2k$ couplings the final order is $11k-2q$ and the overall scalar is $(-2)^{2k}((k-q)!)^4$.

This scalar vanishes in characteristic two. The proof moves **the integral coefficient formula** to characteristic two, saving the matching construction for the eventual complex substitution. Over $\overline{\mathbb F}_2$ choose distinct diagonal entries. Here determinant and permanent agree. Put $M=sI+tD+uX$ and $F_X=\det M$. The [plane curve](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/adjugate.tex#L37-L63) $C_X=V(F_X)$ has a finite flat projection to $[t:u]$. Distinct roots over $u=0$ ensure generic separability and reducedness.

At a zero of $\nabla G_D$, the functional $\Lambda=[s^qt^qu^{r-1}]$ kills all entries of $\operatorname{adj} M$ by differentiation. Let $Z$ be their common zero scheme. The [generation lemma and length argument](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/adjugate.tex#L238-L306) extend the vanishing of $\Lambda$ to every degree-$(k-1)$ form vanishing on $Z$. For any degree-$q$ form $P$ vanishing there and any $i+j+\ell=q$,

$$
[s^it^ju^\ell]P=\Lambda(s^{q-i}t^{q-j}u^{r-1-\ell}P)=0.
$$

The exponents are nonnegative since $r-1\ge q$. Thus restriction to $Z$ is injective on degree-$q$ forms, forcing length at least $T=\binom{q+2}{2}$. This argument counts multiplicities and makes no division by the degree in characteristic two.

Two dimensions remain to be bounded.

* **Curves.** Locally over the projection, the [conductor of the normalization](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/conductor.tex#L18-L40) lies inside the adjugate ideal. The quotient by that ideal therefore has length at most the normalization defect. Summing gives $\delta(C_X)\ge T$. The resulting curve locus has dimension at most $k(k+3)/2-T$.
* **Matrices producing one curve.** Use a different scheme defined by the row $(1,\ldots,1)\operatorname{adj}M$. It has length $N=k(k-1)/2$. Its boundary values over $u=0$ fix a basis of row sections. Multiplication by $s$ in this basis recovers the matrix through the [row identity](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/dimension.tex#L179-L225). Each such subscheme determines at most one matrix. The [incidence with the Hilbert scheme](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/dimension.tex#L317-L367) bounds the fiber dimension by $N$.

Adding gives $\dim V(\nabla G_D)\le k^2+k-T$. The [transfer and slice](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/transfer.tex#L249-L308) use upper semicontinuity for the projective gradient family to obtain a complex choice with singular codimension at least $T-k\ge k^2/64$. A general linear section in $d=\lfloor k^2/100\rfloor$ variables avoids singularities and meets the smooth part transversely. Over $\mathbb C$ the selector scalar can now be divided out in one row. Since $r-1\ge k/4$ and $d-1\ge k^2/200$, the [two bounds combine](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/build/source/sections/consequences.tex#L8-L39) to give $k^3/(3200e)$. Now $k\ge m/12$ gives the stated constant.

### The change in 379.3

[379.3](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/intro.tex#L22-L50) bounds the gate count in the closure of degree-$m$ components of unrestricted arithmetic circuit outputs. For the permanent outside characteristic two its lower bound is $\exp(c(\log m)^2/(\log\log m)^2)$ at sufficiently large orders for each fixed characteristic. [Its comparison with 108.1](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/intro.tex#L95-L110) goes in one direction. An affine determinant admits a polynomial-size division-free circuit, and taking a homogeneous component preserves convergence. A sufficiently strong circuit lower bound therefore forces large determinant order. A determinant lower bound alone leaves other circuit representations open. The [circuit proof](circuits.md) uses a common logarithmic functional across many decompositions. The polar calculation above exploits a kernel lift specific to determinants.

## Packing the same wires for several decompositions

[378.1, Appendix D](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-reduction.tex#L15-L49) evaluates a bipartite Boolean tensor network with at most $Cs$ wires, degree at most $\lceil s^{9/10}\rceil$ and polynomially many vertices. Entries lie in $(\mathbb Z/2^{P_0}\mathbb Z)[V]/(V^\ell)$ with $P_0,\ell\le Cs$. Given descriptions of length $\mathcal L$ and the stated local entry cost, contraction takes $(s+\mathcal L)^{O(1)}2^{O(s/\sqrt{\log s})}$ bit operations in polynomial space. Why can one decomposition expose many small subproblems simultaneously?

For an active call with $M$ wires and degree bound $\Delta$, give each vertex an independent label in $[r]^a$. Put $D=r^{2a}$ and $L=2^a$. If $X_\gamma$ counts edges with ordered endpoint labels $\gamma$, then

$$
\mathbb E\sum_\gamma(X_\gamma-M/D)^2\le 2M\Delta.
$$

Disjoint edge pairs contribute zero to the excess collision count. At most $2M\Delta$ ordered pairs share a vertex. Conditional expectation fixes the labels deterministically. For $M\ge 2D^2\Delta$ and $M\ge LD$, padding each class up to the maximum load rounded to a multiple of $L$ uses at most $3M/D$ slots per class.

Now fix the unordered symbol pair in every coordinate. If $a'$ coordinates differ, there are $2^{a'}$ orientations. Give each orientation $2^{a-a'}$ slots per packet. Bit $i$ of the slot records the orientation in coordinate $i$, or selects a copy when the symbols coincide. This [packing lemma](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex#L106-L171) gives at most $3M/L$ packets and at most $3M/r$ real ports on each side for any symbol in any coordinate.

The [polynomial deformation](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex#L176-L197) within a packet has entries

$$
W_{xy}(T)=\frac{\mathcal C(T)}{\mathcal C'(0)(T-y+x)},\qquad
\mathcal C(T)=\prod_{j=-L}^{L-1}(T-j).
$$

Since $y-x$ lies in the node set, the denominator cancels one factor. At zero the surviving diagonal entries are one, recovering the original wires. At a nonzero integer node $t$ in its interpolation set, slot $x$ can connect only to $y=x+t$. Setting $i=v_2(t)$ forces opposite bits at position $i$. Reversal of the orientation matches the row symbol to the column symbol, so surviving interactions are local in coordinate $i$. Near the node, [crossing terms](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex#L394-L442) of weight $j$ carry a factor of $2^j$. Precision bounds the total weight of contributing monomials. For each monomial, [each child](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex#L516-L530) uses at most $6M/64<M/8$ wires. The new vertices have at most $2L\le\Delta$ ports. With $u$ retained valuation levels the [branching exponent](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-reduction.tex#L51-L63) is $O(M/\sqrt u)$. As $u$ halves and $M$ falls eightfold, the exponents sum geometrically.

### What changes in the Euclidean construction

[379.1 explicitly points to Appendix D](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L146-L164) for related packing. Its six-party construction offers two placements for a wire endpoint $C$, either at $A$ or at $B$, while $D$ may already be constrained elsewhere. Each placement makes one group of supply wires local. The [metric inequality](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L214-L250) is

$$
\tfrac13 d_{AB}^2+d_{CD}^2\le \tfrac{31}{16}\sum_e q_e d_e^2.
$$

The demand ratio comes from distributing the quarter of wires with two thick endpoints over the remaining three quarters. The metric estimate uses points one third of the way from $C$ to $M,N$, whose separation is at most $d_{MN}/3$ by geodesic convexity. The midpoint inequality at the midpoint of $MN$ supplies the $d_{CD}^2$ term. Weighted Cauchy–Schwarz bounds the remaining demand.

The decisive inequality is $31/16<2$. Choose a conversion factor $H'$ strictly between them. [After expanding the identity](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L372-L396), each list of terms can choose one common layout retaining the smaller of the two total supply energies. The leading cost factor is at most $H'/2<1$, leaving room for rounding at scale. Here the saving comes from choosing a placement after expansion. Appendix D gets its small groups from the valuation of an interpolation node.

## Which time bound would contradict which hypothesis?

[378.1](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex#L73-L94) gives deterministic exact counting for fixed-width CNF on $v$ variables in polynomial space with exponent $O_k(v\log\log v/\sqrt{\log v})$, improving to $O_{k,D}(v/\sqrt{\log v})$ for at most $Dv$ clauses. Both are $o(v)$. Even the smaller displayed scale divided by $v^{1-\delta}$ is $v^\delta/\sqrt{\log v}$, diverging for every fixed $\delta>0$. These bounds refute ETH while leaving variable-count Weak ETH open. [379.5](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/intro.tex#L22-L42) assumes the latter to obtain an $\Omega(n\sqrt{\log n})$ lower bound for exact multiplication on deterministic multitape machines. The authors [state this compatibility explicitly](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/history.tex#L52-L56).

[102.1 §8.1](https://github.com/openai/math/blob/main/preprints/The-Unique-Games-Theorem-September-23-2026/build/sections/07-consequences.tex#L19-L94) enters [378.1's Max-$k$-SAT discussion](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex#L102-L144) as context for polynomial-time approximation. Unique Games hardness with the fixed-language CSP reduction yields the semidefinite approximation threshold up to arbitrarily small error. For a fixed constraint instance with optimum $A$ below relaxation value $B$, distinguishing optimum at least $B-\eta$ from at most $A+\eta$ is NP-hard whenever $0<\eta<(B-A)/2$. The subexponential additive guarantee has an independent derivation. Sample $O(v/\varepsilon^2)$ clauses and use concentration plus a union bound over $2^v$ assignments to control all satisfaction fractions within $\varepsilon/2$. Optimize the sample by encoding threshold queries as linear-size 3-CNF and applying the counting theorem. Comparing the sample optimizer and true optimizer costs at most $\varepsilon$ in satisfied fraction. The extra running time allows a different guarantee without altering the polynomial-time threshold.

---

[All chapters](../README.md#reading-order) · [← 22 · From an area law to a PEPS](peps.md) · [24 · Earlier arithmetic bounds](precursor-bounds.md) →
