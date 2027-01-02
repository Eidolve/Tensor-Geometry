# What does a common bit measure?

Give three laboratories separate finite-dimensional spaces. Allow each lab to perform any linear operation on the indices it holds. Nobody can touch an index held by another lab. At issue is a change of joint coefficients. Which initial resources suffice?

Start with two different resources. In the first, three sites hold a copy of **one** symbol. In the second, every pair shares its **own** symbol.

$$
D(q)=\sum_i e_i\otimes e_i\otimes e_i,\qquad
M(q)=\sum_{i,j,k} e_{ij}\otimes e_{jk}\otimes e_{ki}.
$$

With $q$ values per symbol the local dimensions are $q$ and $q^2$, respectively. Compare $D(q^2)$ with $M(q)$ to match them. All three one-versus-two flattenings now have rank $q^2$ in both cases. In each flattening the rows have disjoint nonempty support.

There is a more informative question. If each site can locally process its own leg, how large must $r$ be for $D(r)$ to produce $M(q)$? The three local maps send the shared basis vector $e_j$ to three vectors $a_j,b_j,c_j$. Thus the output is $\sum_{j=1}^r a_j\otimes b_j\otimes c_j$. The smallest such $r$ is exactly tensor rank. The restriction problem here is exactly the problem of decomposing $M(q)$ into simple tensors.

## A logarithmic functional on a placement

Write $X\preceq Y$ when $Y$ can produce $X$. A spectral point $F$ is additive on direct sums, multiplicative on tensor products, normalized at zero and one, and monotone for this order. The Euclidean paper calls $H=c\log_2 F$ a *price*. We use the [logarithmic functional](notation.md) $H$, with $c>0$ fixed by the normalization. If $H$ evaluates a binary wire between $x$ and $y$ to $d(x,y)$, it evaluates a $q$-symbol wire to $d(x,y)\log_2 q$. Taking powers of the wire and bounding the alphabet between consecutive powers of two proves this for every integer $q$.

Two wires can be joined by a local contraction. Their values therefore satisfy a triangle inequality. A common label can be restricted to any pair, giving a lower bound by the diameter. Conversely, connecting a tree of wires and equating all incident symbols locally gives an upper bound by the length of the tree. For a unit equilateral triangle these bounds are one and two.

The [Euclidean width theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L39-L88) places the **owners of the indices** in a real Hilbert space. The tensor coefficients themselves can lie in any field. The common-label value on a finite subset $S$ is $W(S)\log_2 q$, where the Gaussian is standard on the finite span and

$$
W(S)=\sqrt{2\pi}\,\mathbb E\max_{x\in S}\langle g,x\rangle .
$$

For two endpoints, subtract the projection of one endpoint and average a positive half-normal variable. The coefficient gives exactly the segment length. For a triangle, project the three vertices to a line. The sum of the three absolute edge projections is twice the range. By sign symmetry the expected maximum is half the expected range. Since each edge $v$ contributes $\sqrt{2/\pi}\|v\|$, we get **half the perimeter**. The unit equilateral answer is $3/2$.

## A limitation that directs the next proof

On any Euclidean triangle of positive perimeter $P$, the comparison becomes

$$
P\log_2 q\le (P/2)\log_2 r.
$$

Optimizing the triangle cannot change the exponent two. More strikingly, $M(q)$ and $D(q^2)$ have identical values at every Euclidean placement of their three parties. This holds even if the triangle degenerates.

The three tips of a tripod with unit arms also have all pair distances equal to two. Each of the three independent wires retains value two. The decisive issue is whether a common label can be assigned value $8/3$ instead of three. A system attaining this value would force

$$
6\log_2 q\le (8/3)\log_2 r,\qquad r\ge q^{9/4}.
$$

The inequality $D\ge 8/3$ alone would give the wrong direction. The [tripod principle](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/boundary.tex#L1-L58) explains how equality propagates. The full proof also has to handle the alternative in which the relevant motion is absent.

The distinction is between **extending to every site of a Euclidean flat** and **extending along three rays meeting at one point**. The same finite distance table sits in both. The permitted extensions constrain which evaluations coexist on tensors with more than two legs.

## Where the questions separate

| Question | Mathematical input | What must still be shown |
|---|---|---|
| Can a single transformation be ruled out? | One monotone that goes the wrong way | The maps in the proposed implementation really are local |
| Can many copies be transformed? | Comparison on the whole spectrum | The cost and order of any extra direct sums |
| Can noise bypass a rank obstruction? | A lower bound stable under approximation | A target class and an error model to which the bound applies |
| Can arithmetic information change a real approximation bound? | Control of denominators and simultaneous errors | A way to recover a common label at the boundary |

These are the reasons for keeping the spectra, the geometry of their extensions and the arithmetic theory in one reference.

---

[All chapters](../README.md#reading-order) · [← 00 · Definitions and normalizations](notation.md) · [02 · Strassen comparison](spectrum.md) →
