# What survives a change of the prescribed functional?

[Paper I](prices.md) constructs an arithmetic theory for a fixed admissible functional. The two-site formula alone does not specify its higher-order values. Suppose two constructions start from different choices. Comparing the groups, comparing the linear realizations, and comparing numerical periods are three distinct questions.

## A hierarchy of comparisons

| Data kept fixed | Conclusion in the series | Freedom that remains |
|---|---|---|
| Cuspidal labels on all field covers and the Weil projection | [X, Theorem 1.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/X/paper.tex#L197-L210) compares the groups of motions | Conjugation by the Weil kernel. A group section need not give the marked lifts. |
| A prime and coefficient embedding | [XIII, Theorem 1.2](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XIII/paper.tex#L327-L343) provides mixed reciprocity at each choice | The resulting complex tensor equivalence by itself does not compare two rational structures. |
| An abelian variety, fixed polarization and named points | [XV, Remark 4.2](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.tex#L1366-L1382) gives a unitary time intertwiner matching all point forms | Freedom to choose an isometry away from the kernel. |
| Systems arising from algebraic pairs and Tate twists | [XXIX, Proposition 149.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex#L73107-L73116) places them in the common category | Extending equality of numerical comparisons to every system is a separate problem. |

For the third row one can see the construction directly. Send each stationary point form to its namesake. Equality of the Gram matrices implies that any vanishing linear combination maps to a vector of squared norm zero. This defines a well-defined isometry. The point forms span the kernel. For nonzero frequencies, equality of multiplicities permits an independent unitary choice on each finite-dimensional eigenspace. The Hilbert sum intertwines time without selecting preferred bases.

## An off-diagonal entry invisible to traces

For the relative homology of the multiplicative group with endpoints $1,a$ for $a>1$ rational, take a positive loop and a path from $1$ to $a$. Integration of $dx/x$ and evaluation of the boundary give

$$
P(a)=\begin{pmatrix}2\pi i&\log a\\0&1\end{pmatrix}.
$$

Changing $a$ from three to five changes a Kummer extension without changing the trace of any triangular Galois action on the two graded lines. This example changes the **input system**. It supplies no counterexample to independence of the chosen functional for a fixed system. In fact both examples are of geometric origin. It does show what comparing the two graded lines misses. Compare the [period matrix calculation](../derivations/period-example.md).

## Why almost all can still miss a generator

For a finite list of systems, [XXIX, Proposition 50.3](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex#L21667-L21696) measures the transcendence degree by the dimension of the Betti tensor group in its category. Passing to the reductive quotient removes the unipotent radical, whose dimension counts the extra mixed coordinates. Identifying this group with an independently defined motivic Galois group would require a further comparison.

Read the quantifiers in [Theorem 1.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex#L376-L401) in order. Take a nonempty family of admissible functionals, the specified theory at each, and one reference. The authors choose an increasing exhaustion and a **single rational tensor comparison**. At stage $d$, a fraction at least $1-O(d^{-3})$ of the mixed coordinates can be selected on systems of geometric origin. Their full period matrices and Galois actions agree. The independence statement is at each place separately. The denominator counts coordinates in these chosen windows. It is neither a uniform statement over exhaustions nor a count of objects.

A missing system would force a relative loss at least $d^{-C}$ in total complex transcendence degree for large $d$. This can coexist with an error of order $d^{-3}$, for example when $C=5$. The two statements also count different spaces. In particular, the first one cannot settle agreement for every system.

The paper changes how the windows grow. As a finite-alphabet illustration, count all words of length $n$ in two letters. Forbid one fixed word of length $m$. Checking only disjoint blocks already bounds the survivors by $2^n(1-2^{-m})^{\lfloor n/m\rfloor}$, an exponential loss. If the forbidden length instead grows like $5\log_2 n$, even checking every position removes at most a fraction $n^{-4}$ by a union bound. The example explains why holding generator costs fixed matters. The [fixed-cost result](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex#L76372-L76395) uses weighted generators and tensor relations. Its equivalence is stronger than the illustration and does not assert that the required growth equality has been established for every family.

The implication back to the beginning is precise. The same ordinary matrix formula can be used at every choice. The matrix calculation cannot decide uniqueness of higher-order functionals or equivalence of the underlying curves. A proposed invariant distinguishing choices must get past the comparison on common systems and specify the extra structure it sees.

---

[All chapters](../README.md#reading-order) · [← 39 · What survives reduction?](integral.md)
