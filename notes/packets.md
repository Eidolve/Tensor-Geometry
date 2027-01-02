# From traces to a representation at every place

Two elementary losses recur in Papers XIX–XXIV. An aggregate can merge contributions from different sources. Even a family of individual traces can discard the nilpotent part of a parameter. The two problems call for different remedies.

## Recovering a label after a collision

[Paper XIX](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIX/paper.tex#L283-L303) works spectrally with a Poisson formula. A positive grading permits the summation construction. Boundary contributions depend on germs of tests. The [operator on a form](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIX/paper.tex#L360-L372) has its own hypotheses. The transfer itself need not admit the same grading as the datum used in the summation.

For a simple count, primitive integral pairs modulo simultaneous sign with maximum coordinate magnitude $m$ give $4\varphi(m)$ points of $\mathbf P^1(\mathbb Q)$, including the four at height one. The Dirichlet series is $4\zeta(s-1)/\zeta(s)$ by Möbius inversion. A denominator zero gives a pole unless another factor cancels it.

[XX](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XX/paper.tex#L206-L235) encodes the centered cuspidal representations over $\mathbb Q$ up to a fixed rank bound in a quartic height count. The embedding of the [integral graph](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XX/paper.tex#L546-L559) carries the information. In the shifted function, label $j$ has real part $1/2+1/(4j)$. Ordinates $y$ and $-y-2$ give the same unordered pair $\pm(y+1)$. Thus simply sorting the poles cannot recover multiplicities.

The [recovery argument](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XX/paper.tex#L1017-L1024) extracts a prime trace sum. Removing a known phase leaves the trace of $V_{\pi_j}\oplus e^{-2ix}V_{\pi_j}^{\vee}$. Pair with a centered candidate $V_\tau^\vee$. Only the first summand can have a stationary invariant, detected by a pole at one. The standard correspondence then identifies the representation and hence the individual zeros. This use of the correspondence prevents reading the point count as an independent derivation of the critical line.

## Why the complete local parameter matters

Let $b(u)=\operatorname{diag}(|u|^{1/2},|u|^{-1/2})$. The two maps $(u,g)\mapsto b(u)$ and $(u,g)\mapsto g$ agree on $g=b(u)$. They disagree on $(1,g)$ for nontrivial $g$. These are the familiar trivial and Steinberg parameters for $\mathrm{PGL}_2$ in the convention of the series. Restriction to the diagonal loses precisely the distinction needed for temperedness.

[XXI](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXI/paper.tex#L229-L243) assumes unitarity and weak containment in automorphic $L^2$ with the central character fixed. The absence of $q_v$ from the adjoint spectrum at one spherical place, temperedness there for some spherical place, and temperedness at every spherical place are equivalent in its setting. [Passage to all places](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXI/paper.tex#L302-L313) has additional hypotheses. The all-rank result for general linear groups cannot simply be copied to arbitrary groups.

[XXII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXII/paper.tex#L227-L242) asks for a **single** automorphic subquotient on a quasi-split target of the listed types $A$–$D$ and $G_2$. At each place one conjugation must match the entire parameter, including the Deligne factor where present. Elementwise matching with potentially different conjugators is weaker. Discreteness and cuspidality impose additional conditions. [XXIII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIII/paper.tex#L249-L284) imposes vanishing of proper constant terms and studies universal preservation of cuspidality. For the base change example $\mathbb Q(\sqrt[3]{2})$, the normal closure has degree six. The universal condition $\gcd(n,6)=1$ excludes rank two, despite the cubic degree. This concerns all inputs and base extensions, so a particular rank-two lift may still be cuspidal.

## The remaining exceptional cases

[XXIV](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIV/paper.tex#L219-L240) reduces universal strict transfer to **two open assertions** for split $E_8$. One concerns bounded embeddings after removing the indicated surjective and Levi cases. The other concerns base change along primitive nonnormal extensions. The inputs are globally generic everywhere tempered cusp forms. The reduction supplies neither assertion.

[XXVI.A](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVI.A/paper.tex#L278-L283) isolates a tractable exceptional weight. In the 26-dimensional representation of $F_4$ the 24 nonzero short weights leave a two-dimensional zero-weight space. Regularity makes the relevant image normalize a torus. The remaining plane is nondegenerate and carries a finite Weyl action. The [invariant-plane result of XXII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXII/paper.tex#L151873-L151877) then forces ordinary weight one in this bounded, elliptic, regular root-integral setting. The paper attaches extra integral Hecke hypotheses to the corresponding exceptional $E$ cases.

---

[All chapters](../README.md#reading-order) · [← 37 · Which extensions come from cycles?](cycles.md) · [39 · What survives reduction?](integral.md) →
