# Why the same function has to satisfy every Hecke equation

Knowing two operators each have eigenvalue $1$ is weak. Take $\operatorname{diag}(1,0)$ and $\operatorname{diag}(0,1)$. They even commute, yet the joint eigenspace for $(1,1)$ vanishes. The central construction in Paper VII must retain a **single nonzero function** while changing primes.

## Two measurements with different jobs

For a centered unitary cuspidal representation $\pi$ of $\mathrm{GL}_n$ over a number field, $n\ge2$, let $A_v$ denote the unramified Satake matrix. Write $R_i(z)$ for right translation in argument $i$. The [simultaneous equations](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L884-L894) have the form

$$
\sum_i R_i(z_v)m=\operatorname{tr}A_v\,m,\qquad
\prod_i(1+uR_i(z_*))m=\det(1+uA_*)m.
$$

The trace equation ranges over conjugate placements at almost all degree-one places. The polynomial equation can be used at a single spherical place for the recurrence, once continuity is available. The construction supplies stronger orbit data. Distinct slots commute. Substituting a slot into the monic polynomial in a variable $T$ obtained from $\prod_i(T-R_i)$ kills $m$ in that slot. The resulting finite recurrence is useful even though the function lives on a continuous group.

For a volume form on an $n$-dimensional space, acting by $1+uA$ on all $n$ vectors multiplies its value by $\det(1+uA)$. Its linear coefficient gives the sum over single insertions. This explains the shape of both equations. It gives no reason that an arbitrary cusp form supplies a nonvanishing volume measurement.

[Paper VII.A](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.A/paper.tex#L298-L344) constructs compatible sections for independent modifications. Products on disjoint sets of measurements span at the generic level. [VII.B](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.B/paper.tex#L262-L328) handles maps created only at a measuring prime. Replacement preserves earlier matrix relations and the limiting weighted measurements, with a continuity qualification for the cut. On this common source a pairing with the conjugate cycle extracts a Petersson norm. The [nonzero reading](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L4720-L4729) and [simultaneous insertions](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L18892-L18904) are both necessary.

## From a joint solution to reciprocity

In a nonzero Fourier component, [recognition](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L937-L952) groups slots carrying the same irreducible compact type and time exponent. For a type of dimension $d$ the number of those slots is divisible by $d$. Counting one copy per $d$ slots gives total dimension $n$. This produces a semisimple representation and the measured identities. Unitarity and irreducibility require the pole and positivity arguments in [§5](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L1750-L1762). A simple pole for the self-pair constrains the sum of squares of multiplicities.

The missing higher power traces are controlled in the [comparison of completed functions](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L2051-L2061). Separating [individual places](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L2326-L2343) requires further information. An unramified trace at almost every prime alone omits the ramified monodromy. [The coefficient theorem](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L242-L265) and the [completed divisor](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L154-L175) then give the zero statement with multiplicities. The [temperedness proof](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L3156-L3183) uses smaller-rank twists, important at places with trivial standard factor.

[Paper VIII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.tex#L231-L252) goes in the other direction as well, starting with irreducible unitary motion coefficients. It proves [full local compatibility](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.tex#L206-L221). Once both directions hold, apply the representation operation on the group, decompose, and return the constituents by reciprocity. A reducible output generally gives an isobaric sum. This distinction becomes critical in [transfer](packets.md).

## The Galois route asks for more data

The identity matrix and a nontrivial unipotent Jordan block in dimension two have equal power traces for every positive exponent. Thus detecting a semisimple character cannot by itself prove Frobenius semisimplicity. [Paper V](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/V/paper.tex#L175-L190) controls weights on the monodromy filtration from one coefficient prime, and [its second theorem](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/V/paper.tex#L192-L198) addresses semisimplicity for semisimple geometric input. In cohomological degree $i$, geometric Frobenius on grade $j$ has absolute value $q^{(i+j)/2}$ in the [variety application](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/V/paper.tex#L43710-L43721). Inverting Frobenius reverses the exponent.

[Paper VI](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VI/paper.tex#L181-L230) compares semisimple geometric Galois representations with algebraic coefficients. It supplies [companions](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VI/paper.tex#L350-L379) over completions of one coefficient field for a finite list. The matching includes Weil–Deligne data. For pure weight $w$ the center is $(1+w)/2$. This explains the shift to zero in weight $-1$.

## What is canonical

[IX](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/IX/paper.tex#L230-L245) treats extensions and [flat realization](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/IX/paper.tex#L270-L289) corrects the logarithmic connection at infinity while retaining the finite residues. [X.A](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/X.A/paper.tex#L194-L205) constructs a marking with simply connected factors in the Weil kernel. [X](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/X/paper.tex#L197-L210) compares the motion groups over Weil, up to the indicated inner ambiguity. A splitting of the projection does not force its chosen lifts to agree with marked Frobenius lifts. [Chapter 40](comparison-curves.md) asks how much more can be recovered.

---

[All chapters](../README.md#reading-order) · [← 34 · From sections to zeros](returns.md) · [36 · Recovering a point from a zero](point-forms.md) →
