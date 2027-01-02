# Why modular spectral flats exist in every finite dimension

[Part III of Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2526-L2614) converts a missing Euclidean dimension into an implausibly efficient computation. To refute that computation the proof needs one tensor with a robust lower bound in the **existing** dimension. This choice of dimension keeps the proof from being circular.

## One coordinate frame throughout the argument

In the modular comparison relation $X\preceq_{\mathrm M}Y$ on dyadic tensors, for each $\varepsilon>0$ and positive integer $c$, for all sufficiently large $n$, a local restriction $P_n$ from at most $2^{\varepsilon n}$ copies of $Y^{\otimes n}$ satisfies

$$
X^{\otimes n}=P_n+G_n+L_n,\qquad
(G_n)_i\in 2^{cn}\mathbb Z,\qquad |(L_n)_i|\le2^{-cn}.
$$

[The definition](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L926-L988) controls both absolute values and denominators of local matrices by $2^{O(n)}$, with constants allowed to depend on the requested precision. If outer maps combine at most $2^{an}$ terms with coefficients bounded by $2^{bn}$ and common denominator dividing $2^{dn}$, inner precision $c'$ leaves small error at most $2^{-(c'-a-b)n}$ and divisibility by $2^{(c'-d)n}$. Thus one chooses $c'>c+\max(a+b,d)$ after fixing the outer maps. This calculation explains the precision quantifier for composition. Multiplying several corrections needs a separate argument.

[Geometric extension](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1235-L1303) gives complete geodesic CAT(0) extensions and a modular spectral line. Assume a $k$-flat exists but a $(k+1)$-flat does not. There must be a **uniform** positive gap between realizable distance arrays and the distances among the vertices of a Euclidean unit $(k+1)$-cube. Otherwise a metric limit realizes its corners, filling produces a cube, and rescaling and passing to a further limit gives the missing flat.

On the frame $\{\pm e_1,\ldots,\pm e_k\}$ let $I$ be the product of $E$ binary identity wires, each joining opposite endpoints on a coordinate axis. Its ordinary value is $2E$. [The coordinate lower bound](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2500-L2524) applies to any dyadic $C$ with denominator dividing $2^B$, $\log_2(B+1)=o(E)$ and entrywise discrepancy

$$
I-C\in 2^{4E}\mathbb Z+[-2^{-4E},2^{-4E}].
$$

The [two-error theorem](arithmetic.md) gives

$$
\mathcal P_k(C)\ge2E-O_k(1+\log_2(1+B/E)).
$$

Indeed, the origin lies on every wire, so the common upper bound on excess logarithmic value from the star through the origin is zero. Of $2^{2E}$ entries only $2^E$ are nonzero, so the relative Frobenius error is at most $2^{-7E/2}$. This makes $\theta=(1+o(1))/(1+B/(4E))$. In the entropy divided by $\theta$, the $\theta$ term is $\log_2(1/\theta)$, the small-error term tends to zero, and the divisibility term stays bounded by $(1-\beta)/(\theta\ln 2)$. The precision loss depends only logarithmically on $1+B/E$.

## Turning one distance inequality into a finite replacement

Suppose every modular spectral point satisfies $\varphi(X)\le\max_j\varphi(Y_j)$ in logarithmic units for a demand wire pattern $X$ and alternative supplies $Y_j$. [Batch the pattern](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1344-L1436) before taking the direct sum of supplies. Choosing one alternative per batch of $b$ copies costs at most $\log_2(\#\text{ alternatives})/b$ bits per copy. Expanding a fixed number of local matrices into binary digit planes contributes polynomially many choices when all entries of a matrix use the same plane. The result has form $X^m=Z+G+L$. There are at most $2^{\delta m}$ ordinary terms in $Z$. The signed description sizes for the corrections have exponential growth constants independent of the requested high and low precisions. This independence allows a later choice of precision after counting paths.

The [geometric construction](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3011-L3110) starts from the inequality

$$
\sum_{\mathrm{demand}}p_e d_e^2\le J\sum_{\mathrm{supply}}q_e d_e^2 .
$$

Measure width by reciprocal masses, $\|v\|_p^2=\sum v_e^2/p_e$. For unit demand width, let $t^2=\sum_{\mathrm{supply}}q_e d_e^2$. Cauchy–Schwarz gives $\sum v_e d_e\le\sqrt J\,t$. In the supply ball of radius $\lambda>\sqrt J$, the widths $u_e=\lambda q_e d_e/t$ attain $\lambda t$ when $t>0$. For $t=0$ the demand is already free. Normalize by $t$ in the positive case. The strict slack permits a finite rational net of widths, so after clearing denominators a finite list of integer wire patterns works simultaneously for all spectral points.

### Error terms in a contraction

The [prescribed-exponent lemma](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2776-L2864) assumes that the sum of block multiplicities is at most $bU$ and that, after cutting the blocks, the remaining integer paths have total absolute weight at most $2^{bU}$ per entry before applying scalar factors $2^j$. Aim at error level $1\le z\le bU$.

1. Keep $-z-(b+2)U\le j<z$. The high tail is divisible by $2^z$ and the low tail has magnitude at most $2^{-z-2U}$.
2. Specify first the set of low corrections. Keep the other factors together as $Z_i+G_i=X_i^{m_i}-L_i$. Each such entry has magnitude at most two. For weights $q_i$ and $q_*=\max q_i$, a discarded set with $\sum q_i m_i>\delta U$ uses more than $\delta U/q_*$ copies. Its contribution including the count of sets is bounded by $2^{3bU+z-c_L\delta U/q_*}$. Choose $c_L\delta/q_*\ge5b+1$.
3. Now split the other factors. For too many high corrections choose $c_H\delta/q_*\ge(c_L+M)b+3b+2$, where $M$ controls the signed descriptions. Even after denominator and external exponent losses, the term is divisible at level $z$.

The order prevents a large multiple from annihilating the apparent savings of a tiny error by multiplication. In particular $2^a2^{-a}=1$ would survive if the two tails were independently declared negligible.

## Two placements and a strict contraction

The [six-point substitution](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3154-L3226) uses demands $AB,CD$ with relative masses $1/3,1$. Each of the two supply groups $(AC,AM,CM,DN)$ and $(BC,BN,CN,DM)$ has relative masses $(16/31)(1/2,1/4,5/6,1)$. CAT(0) comparison gives $J=31/16$, greater than one. A second operation is essential.

| Placement | Coincident groups | Supply edges made local |
|---|---|---|
| First | $A,C,M$ and $D,N$ | $AC,AM,CM,DN$ |
| Second | $B,C,N$ and $D,M$ | $BC,BN,CN,DM$ |

One expansion fixes the supply widths before either identification. Each supply edge disappears in one placement. Compare totals over all blocks and keep the smaller. This preserves consistency of shared endpoints and retains at most half the energy. With $n$ positions of degree $d$ and $Y^2=nd\sum w_e^2$, the estimate takes the form

$$
Y_{\mathrm{new}}^2\le
\frac{J'_s}{2(1-\delta_0)}Y^2+
O(n^2m^2+n\sum f^2)
$$

for $31/16<J'_s<2$, small discretization slack $\delta_0$, template scale $m$ and correction loads $f$. The limiting leading factor is $31/32$. The integer rounding estimate comes from splitting an integer width $b$ into $s$ nearly equal parts. Its squared sum is at most $b^2/s+s/4$. Controlling highly concentrated correction loads is equally important for preserving the small gap.

### Where the missing cube enters

Degree increases after substitution. To restore it at a cost independent of the port count $D_0$, [the port graph construction](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3227-L3308) needs fixed degree $d_H$ and fixed $\gamma_H$ with

$$
\frac1{D_0^2}\sum_{u,v}d(u,v)^2
\le\frac{\gamma_H}{D_0d_H}\sum_{(u,v)\text{ arc}}d(u,v)^2.
$$

The manuscript uses its ordinary Euclidean predecessor's construction after checking the metric hypothesis. Index points by $b$-subspaces of $\mathbb F_2^{2b}$ and average squared distances at intersection codimension $i$, obtaining $B_i$. Quadrilateral comparison gives $B_i\le iB_1$. For sufficiently large fixed $b$, equality with $B_1=1$ and $B_b=b$ forces the excluded cube. Compactness of normalized finite arrays enforces a uniform gap. Sparsification and amplification turn it into the fixed port estimate. The finite field labels the indexing geometry. The metric comparison still takes place in modular spectral spaces.

Perform enough six-point substitutions to absorb a fixed restoration cost. After $r$ blocks the [width estimate](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3308-L3379) is $Y'\le2^{-r}Y+A_r(nm+\sqrt{n\sum f^2})$. Narrower wires by themselves have yet to give a reduction in the operation count. Every rearrangement of the data must also be performed.

## Bounding the contribution of an address

A [trivalent program](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2615-L2673) contracts local tables of arity at most three with entries $0,\pm1$. Multiple auxiliary encodings of the same witness change a coefficient. Canonical padding and deterministic tie-breaking maintain unique extensions. [Tagged permutations](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3933-L3987) check both the permutation of addresses and the data at those addresses. Packing short records into long words bounds the contribution of the rearrangement.

For remaining demand $z$, proposed distances $x$, box bounds $a$ and normalized length already used $S_0$ net of borrowed wires, the [routing potential](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4497-L4518) is

$$
S_0+F_s(z),\qquad
F_s(z)=\max_{0\le x\le a}\{\langle z,x\rangle-sf(x)\}.
$$

Strong convexity makes the maximizer unique. Inconsistent local distances allow a small fraction of disjoint replacements with a first-order gain against a second-order cost. For core-consistent arrays with excess bounded away from zero, [probing](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4253-L4277) forces any new consistent array $x'$ to satisfy, with a positive margin $\xi$,

$$
\tfrac s2\mathcal D_f(x',x)\ge P+\xi,\qquad
\mathcal D_f(y,x)=f(y)-f(x)-\langle\nabla f(x),y-x\rangle,
$$

where $P$ is the cost of the probes. Probes alone leave $F_s(z)$ unchanged. [Releasing and restoring half the demand](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4567-L4642) realizes the gain. Start with $F_{s/2}(z/2)=F_s(z)/2$. Restore demand at velocity $z/s$ over parameter length $s/2$. The first-order box condition at $x$ bounds the derivative at $x'$ by

$$
\langle z/s,x'\rangle-f(x')
\le F_s(z)/s-\mathcal D_f(x',x)
\le F_s(z)/s-2(P+\xi)/s.
$$

Integration costs at most $F_s(z)/2-P-\xi$. Including the probe terms leaves $\xi$ for discretization and rounding. This is where distance separation yields a strict computational saving.

## Returning every auxiliary wire to the same frame

The [descent lemma](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4778-L4816) reduces a stage of size $Y$ to at most $(Yh^{-a}+e)h^{4\kappa}$, with $0<\kappa<a/10$ and $e$ the total open-bit count. Starting at $eh^A$, a fixed number of rounds reduces the initial power of $h$ below any prescribed small exponent with a sufficiently small $\kappa$. Each step leaves tensors of small logarithmic value as well as two numerical errors. Inserting the borrowed identities along original rails permits all comparisons of values on the same external frame. The [slanted end segments](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4968-L5008) cost quadratically in their relative transverse displacement because

$$
\sqrt{a^2+b^2}-a=\frac{b^2}{\sqrt{a^2+b^2}+a}.
$$

For normalized scale parameter $L_0$, the final term is $O_k(E/L_0^2)$ against a saving of order $E/L_0$. Fix $L_0$ large. The numerical errors are estimated on the difference between consecutive stages and added by telescoping, so older errors never need to pass through the new replacement maps.

The [controller](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5102-L5218) compares $Z(u)$, the original contraction at program string $u$, with $\widehat Z(u)$, its accelerated contraction. The difference is a tensor $C$ of small logarithmic value plus numerical errors. The sum over descriptions still leaves $\mathcal P_k(C)\le2E-d_*E/2$. A [second compression](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5275-L5404) implements $F(u)$ approximating $\widehat Z(u)$ with only numerical errors. It identifies two copies of long free strings internally, so the outer description is small enough to fit back in the original program.

Both comparisons hold for every program string. Choose a program copying its own description into a read-only input row. One branch produces $I$. The others implement $F(u)$ with one encoding for each valid choice. The exact relation $Z(u)=I+F(u)$ requires no recursive execution. Thus

$$
I=(Z(u)-\widehat Z(u))+(\widehat Z(u)-F(u)),\qquad
I-C\in 2^{20E}\mathbb Z+[-2^{-18E},2^{-18E}].
$$

The denominator exponent satisfies $B\le Eh^{O(1)}$ with $E=2^{h+o(h)}$. Both precisions exceed $4E$. [The contradiction on the original frame](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5480-L5546) is

$$
2E-O_k(\log h)\le\mathcal P_k(C)\le 2E-d_*E/2.
$$

The absence of the next dimension has been excluded. Starting with the line gives every finite dimension. Only the resulting existence and stability statements survive as unconditional conclusions. The acceleration used the missing-cube hypothesis.

---

[All chapters](../README.md#reading-order) · [← 10 · Two kinds of error](arithmetic.md) · [13 · Code and basis formulas](formulas.md) →
