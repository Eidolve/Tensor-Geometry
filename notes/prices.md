# What has to stay fixed when a tensor moves between places?

On two sites at distance one, every [ordinary logarithmic functional](notation.md) gives the same answer, $\ln\operatorname{rank}T$. Yet the two matrices

$$
A=\begin{pmatrix}1&0&0\\0&5&0\end{pmatrix},\qquad
B=\begin{pmatrix}1&0&0\\0&3&4\end{pmatrix}
$$

have the same singular values and very different behavior modulo $5$. The last row of $A$ disappears. Both rows of $B$ survive. [Chapter 33](../derivations/matrix-precision.md) measures this difference on every power. With three or more sites, even the ordinary logarithmic value of an arbitrary array need not be specified by the distances alone. Which choices can underlie a single arithmetic?

[Paper I](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1173-L1197) of [family 389](../PAPERS.md#the-arithmetic-tensor-curve) starts with **one prescribed functional**. The order of the quantifiers is the point. Pick an admissible functional on rational tensors once. Extend it to algebraic entries. Now vary the field, sites, array, scales and places. Later measurements must still restrict to that same functional. Picking a convenient witness separately for each estimate would leave no reason for the resulting section maps to coexist.

## What the earlier geometry supplies

Fix $S$ in a real Hilbert space. Group the tensor legs at each site. For $w(S)>0$ the [ordinary functional](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1068-L1131), called an *ordinary price* in the manuscript, has the form

$$
H(T)=w(S)\log\phi_S(T),\qquad
w(S)=\sqrt{2\pi}\,\mathbb E\max_{x\in S}\langle g,x\rangle .
$$

Here $g$ is standard Gaussian in the span. The [spectral point](spectrum.md) adds on full direct sums and multiplies on products. [Euclidean rigidity](rigidity.md) determines the width by evaluating a common label. For $m$ arrays, fold their direct sum by a separate addition at each site. Monotonicity gives $H(\sum T_j)\le\max H(T_j)+w\log m$. Taking all sites together matters. An ordinary sum can cancel.

For a general tensor the [projection argument](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1595-L1599) needs more than the width formula. Moving a leg of dimension $d$ by $s$ changes $H$ by at most $s\log d$ by transporting it both ways. Translation along a whole line gives a bounded convex function, hence a constant. To project, reflecting the sites and averaging would already assume reflection invariance. Instead [copy the sites](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1585-L1593) in a spectral extension with the same values, identify the projected points as midpoints, then apply [joint convexity](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L502-L512). The conclusion compares congruent placements **for one fixed functional**. The argument does not imply uniqueness among all admissible functionals.

## Why one prime can control the other places

For a placed integer tensor $D$ let $T=R_a D$ be the entrywise centered remainder modulo $2^a$. [Definition 2.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1149-L1160) requires

$$
a\ge2,\quad 0<\|T\|_2<2^{a-1}\quad\Longrightarrow\quad
                 \phi_S(T)\le 4a\,\phi_S(D).
$$

The norm concerns the entire array. Entrywise reduction need not factor into local linear maps. The factor $4a$ comes from a [scale choice](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1208-L1238), building on Rodgers' single-prime comparison and the [earlier product formula](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L9633-L9677). Dilate until $w=a\log 2/\log 3$. For a local functional $P$ at $2$, multiplication by $2^a$ now gives a factor $1/3$ in $\exp(P/w)$. Write $r=\phi(D)/\phi(T)$. Apply subadditivity first to $D+(T-D)$ locally and then to $T-D$ ordinarily. The product formula gives

$$
-\frac{\log\|T\|_2}{w}\le \mathbb E\frac{P(T)-H(T)}w
 \le\log\left(r+\frac{1+r}{3}\right).
$$

Thus $r>(3^{1/a}-1)/4>1/(4a)$. This proves existence using an earlier arithmetic input. It does not assert that every Euclidean functional passes the test.

Over $F$, use $n_v=[F_v:\mathbb Q_{v|\mathbb Q}]/[F:\mathbb Q]$ and let $\ell_v$ denote the log Euclidean norm at infinity and log maximum entry norm elsewhere. For $T\ne0$, $h(T)=\sum n_v\ell_v(T)$ is projective. The [comparison](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1173-L1197) says that if, for unbounded common $k$, every $v$ in a finite set admits an array $D_{v,k}$ with

$$
H(D_{v,k})\le k(H(T)-\delta),\qquad
\ell_v(T^{\otimes k}-D_{v,k})\le k(\ell_v(T)-a_v),
$$

for fixed $\delta,a_v>0$, then $\sum n_v a_v\le h(T)$. The arrays may differ by place. The powers and the functional are common to all places.

### The converse in four lines

Suppose the dyadic test fails. Put $E=T-D$. Expand $(D+E)^{\otimes an}$ and keep all words with at least $n$ copies of $D$ in $Y$. Weight each such letter by three. Then

$$
\phi(Y)\le3^{-n}(\phi(E)+3\phi(D))^{an}
 \le3^{-n}(\phi(T)+4\phi(D))^{an}
 \le(e/3)^n\phi(T)^{an}.
$$

Every discarded word has more than $(a-1)n$ copies of $E$ and is divisible by $2^{a(a-1)n}$. Relative precision per copy is at least $(a-1)\log2+\ell_2(T)>h(T)$ since $T$ is integral and short. This contradicts the rational, one-place instance. The [original argument](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1510-L1532) explains why a strict exponential reduction in the spectral point is essential.

### From many places back to two

Suppose instead that the precision sum beats the height. Four operations in the proof preserve a strict margin.

1. **Freeze the denominators.** [Pick one large power](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1337-L1384) and expand its $j$-fold repetition. Keep words with at least $\rho j$ factors satisfying the strict bound. Choose $\rho$ small before choosing $k$ large. The loss from summing the words and bounding the errors is at most $2jw\log2$. The gain is at least $\rho jk\delta$. The omitted words form the error term. Every such word contains more than $(1-\rho)j$ error factors. Repetition of one fixed approximant bounds denominator growth exponentially in $j$.
2. **Turn accuracies into one congruence.** [Combine the archimedean approximants](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1385-L1444) with approximate coordinate selectors. Subtract that combination, clear denominators and use the Chinese remainder theorem on the finite places. The excess over height suffices for a Minkowski multiplier turning an ideal into an integer modulus $Q$, with the representative $U$ of larger logarithmic value and norm $o(Q)$ at infinity.
3. **Keep the right conjugate.** [Before tracing](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1446-L1495), attach a small proportion of copies of a tensor separating the finitely many conjugate functionals. First choose the proportion to retain the norm margin. Then dilate its sites to amplify the differences in their values without changing any coefficient. The trace-dual basis recovers the original tensor, so some pair of traces retains an exponential separation.
4. **Change the modulus.** For the representative of smaller logarithmic value $B\equiv U\bmod Q$ take $M=2^{Cm}$ and $j=\lfloor M/Q\rfloor$. Then $V=M(U-B)/Q+jB$ is integral, congruent to $jB$ modulo $M$, and $\|V\|/M\le\|U\|/Q+\|B\|/M<1/2$. The [dyadic test](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1496-L1512) gives $\phi(U)\le(4Cm+1)\phi(B)$. Linear growth contradicts the exponential gap.

## Where a curve first enters

[Theorem 3.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1948-L1993) extends the geometry to products involving tripods. On each Euclidean apartment the value is still the original one. A law at each prime supplies local functionals, simultaneously in the scale $\lambda$,

$$
g_{v,\lambda}=H_*+\lambda\ell_v-P_\lambda\ge0,\qquad
\sum_p\mathbb E_p g_{v,\lambda}\le\lambda h.
$$

[Theorem 4.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L3177-L3225) changes the objects under discussion. If a pair of maps realizes $B(S_i\otimes1_X)A=T_i\otimes g$ for every slice, then $|\operatorname{im} g|/|X|\le e^{H_*(S)-H_*(T)}$. Thus a difference of logarithmic values bounds a fraction of generic rank. The theorem makes this comparison on subquotients and supplies simultaneous evaluations. This is the extra construction needed after the height bound.

On a marked level the resulting section spaces allow several moving vanishing conditions to be imposed on the **same** sections. Their intersection degrees can then be compared on a square. The [curve construction](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L26484-L26510) uses positions and evaluations, with a compact group $K$ acting on the presheaf $Y$ of positions. The cover for $F$ is the quotient groupoid $[K_F\backslash Y]$, where $K_F$ lies over the absolute Galois group of $F$. Translation in real time commutes with this action. Independent factors in the square let one translate one position and hold the other still. [Chapter 34](returns.md) explains the resulting prime returns.

---

[All chapters](../README.md#reading-order) · [← 31 · Artin twists](twists.md) · [34 · From sections to zeros](returns.md) →
