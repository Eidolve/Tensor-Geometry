# Calculations in tensor geometry

[Matrix multiplication](#matrix-multiplication-over-three-coefficient-systems) · [Rational approximation](#one-omitted-direction) · [Triangle geometry](#the-geometry-of-unequal-branch-counts) · [Two pairings](#exact-projection-for-two-pairings) · [Arithmetic approximation](#rank-under-a-local-precision-requirement)

## Matrix multiplication over three coefficient systems

Read the [three original coefficient arrays](../references/multiplication.md) in local checkouts of AlphaTensor and AlphaEvolve. Python with NumPy suffices. The program reads the notebook as data. It evaluates every coefficient by exact integer arithmetic, reducing modulo two or separating real and imaginary parts when required.

```sh
python3 compute/multiplication.py /path/to/alphatensor /path/to/alphaevolve
```

The 47-, 49- and 48-term arrays each give zero discrepancies over their indicated coefficient systems. Interpreting the binary array as integers changes 465 entries relative to the target. The calculation concerns the listed identities only.

## One omitted direction

The [derivation for a non-diagonal retained block](../derivations/retained-block.md) identifies a limiting constant. For the binary example, supply integral directions $(a,b),(a,b),(b,a)$ and a positive scale $m$. The following commands use only the Python standard library.

```sh
python3 compute/retained_block.py 2 1 1
python3 compute/retained_block.py 97 56 100
```

The first gives denominator 785 and squared error $737612/616225$. The second approximates $a/b=\sqrt3$ and gives scaled excess $16.81223519$, near $3\sqrt[3]{176}=16.81223598\ldots$. Only the all-zero coordinate of either numerator is odd. These are constructed approximants. The finite errors need not be optimal, and the asymptotic limit need not be approached from above.

For a different format use `construct(block, d, directions, m)` with a sparse integral numerator indexed from one, positive denominator $d$, and one integral vector per mode. Only the final scaled display uses floating point. Each original nonzero entry contributes to at most $2^s$ blocks, without constructing a dense tensor power.

## Two omitted directions

For the [binary example with a varying retained block](../derivations/two-directions.md#computing-one-feasible-sequence), compute the rational error before converting the scaled excess to floating point.

```python
from compute.retained_block import two_direction_example

for step in (1, 5, 8, 11):
    q, numerator, error = two_direction_example(step)
    odd = [idx for idx, n in numerator.items() if n % 2]
    print(q, odd, q ** (2 / 3) * float(error - 2))
```

At step 11, $q=170400029184001$. The only odd entries are at $(2,2,2)$ and $(3,3,3)$ in zero-based indexing. The scaled excess approaches the chosen tuple's objective of 36.

## The geometry of unequal branch counts

A fixed network can look unconstrained on an equilateral triangle and lose at least **29/32 of the target energy** on a better choice of triangle. The network, its outputs and the loss are identical in both calculations. We vary the geometry used to prove a bound valid for every placement.

## Run the calculation

From the repository root, compile the C11 implementation and link the C++17 example. The only additional library is the system math library.

```sh
cc -O3 -std=c11 -c compute/geometry.c -o /tmp/geometry.o
c++ -O3 -std=c++17 compute/example.cpp /tmp/geometry.o -lm -o /tmp/geometry
/tmp/geometry
```

| Computation | Output |
|---|---:|
| Width of a unit-edge regular dodecagon | 6 |
| Logarithmic spectral value of a common 64-bit word on those sites | 384 |
| Squared overlap upper bound, equilateral placement | 1 |
| Squared overlap upper bound, optimized placement | 0.09375 |
| Rectangular exponent at contracted weight 0.6 | 2.01666666667 |

The first calculation supplies the geometry in [the twelve-terminal example](../derivations/two-error-example.md). The overlap calculation below is a separate deduction using the ordinary Frobenius norm.

## Optimizing the proof over placements

Let the target share one independent 15-bit label on each of the three edges. A branch is a triangle of wires followed by arbitrary local linear maps, one at each vertex. Every edge carries 3 bits, and one distinguished edge carries **24 additional bits**. Add 512 branches distinguished at $AB$, one at $BC$ and one at $CA$. The maps may differ across all 514 summands.

Each cut separates a single vertex from the other two. The target has rank $2^{30}$ there. For every vertex there exists a branch with incident dimensions $2^{27}$ and $2^3$, enough to meet that cut's rank by itself. A sum of cut capacities gives no useful obstruction.

For side lengths $\ell_i$ put $W=\tfrac12\sum_i\ell_i>0$ and $r_i=\ell_i/W$. The three $r_i$ sum to two and lie in $[0,1]$. Conversely every such triple is a possibly degenerate triangle in the plane. Higher Hilbert dimensions add no further possibilities for three sites.

The target has value $30W$. A branch distinguished at $i$ has value at most $6W+24\ell_i$. Apply the [bound for a sum of networks](../derivations/branch-sums.md) with $m=(512,1,1)$, obtaining

$$
\gamma^2\le\min\{1,U(r)\},\qquad
U(r)=\sum_{i=1}^3m_i2^{24r_i-24}.
$$

At $r_i=2/3$ the sum is $514/256$. There is a way to optimize this expression without searching. The three summands have fixed product since $\sum_i r_i=2$. By arithmetic–geometric mean their sum is least when all three are equal, provided this is feasible. With $\bar b=\frac13\sum_i\log_2 m_i$ the candidate is

$$
r_i=\frac23+\frac{\bar b-\log_2m_i}{24}.
$$

Here $\bar b=3$, so $r=(5/12,19/24,19/24)$. All three sides satisfy the strict triangle inequalities. Each contribution equals $1/32$. Consequently the best bound obtainable from **this expression** is $\gamma^2\le3/32$. In particular the relative squared error is at least $29/32$, even after optimizing a global scalar. This argument does not establish attainability of the bound by a network.

The gap persists with growing dimensions. Multiply all bit counts by an integer $h\ge1$ and set $m=(2^{9h},1,1)$. The same triangle equalizes the terms, giving $\gamma^2\le3\cdot2^{-5h}$ even though the branch count grows exponentially. At the equilateral placement the unclipped expression grows as $2^h+2^{1-8h}$. Under the independent-input and orthonormal-feature hypotheses of [two-stream learning](../derivations/learning.md), this also bounds normalized prediction error from below by $1-3\cdot2^{-5h}$ for the corresponding score array.

## Using the C interface

[geometry.h](geometry.h) exports a C ABI. Input arrays are borrowed and remain unmodified. [example.cpp](example.cpp) builds the target and each budget without allocating a coefficient tensor.

| Function | Inputs and result |
|---|---|
| `tg_planar_width(points, n)` | Nonempty array of `tg_point {x, y}`. Monotone hull chains give half the perimeter. A segment returns its length and a singleton returns zero. Repeated sites are allowed. |
| `tg_product_price(labels, n)` | Each `tg_label {sites, count, bits}` gives an independent shared symbol with $\mathrm{bits}=\log_2 q$. The sum of the widths times bits is zero for an empty product. |
| `tg_log2_overlap_bound(width, target, budgets, n)` | Positive total width and nonnegative target values and branch bounds in the same placement. Returns the log base two of the clipped bound on **squared** overlap. At least one budget is required. The peak is subtracted before exponentiation. |
| `tg_rectangular_exponent(a,b,c)` | Arithmetic exponent for dimensions $\lceil N^c\rceil\times\lceil N^a\rceil$ and $\lceil N^a\rceil\times\lceil N^b\rceil$. Negative weights clamp to zero. After sorting $x\ge y\ge z\ge0$, the correction is active precisely when $(x+y)z>xy$. The implementation uses ratios to avoid forming cubic products. |

All numeric inputs must be finite. Invalid arguments and failed allocations return NaN. The outputs are floating-point evaluations. Nearly collinear sites can be sensitive to rounding, and an unrepresentable result can overflow. Preserve logarithmic output for very small bounds. Use the exact argument above for the rational example.

## Arbitrary triangle networks in Rust

[triangle.rs](triangle.rs) solves the same placement problem for any finite list of three-terminal branch groups with independent edge labels. The optimizer permits unrelated edge dimensions in different groups. It uses the Rust standard library.

```sh
rustc --edition=2021 -O compute/triangle.rs -o /tmp/tg-triangle
/tmp/tg-triangle < compute/triangle.txt
```

The first row of [triangle.txt](triangle.txt) gives the three target bit counts in $AB,BC,CA$ order. Each remaining row gives a positive integer multiplicity followed by the three branch bit counts in that same order. Use `2^9000` for a large power of two. The program sums grouped contributions without expanding them. Empty lines and text following `#` are ignored.

For the 514 branches above, the output sides are approximately $(0.416667,0.791667,0.791667)$. The JSON fields `equilateral_squared_cap` and `squared_cap` are $1$ and $0.09375$.

### The full optimization problem

Normalize the perimeter to two. Let $t$ be the target edge-bit vector and $b_j$ the bit vector of a branch occurring $m_j$ times. Write $d_j=t-b_j$, $r_i=1-y_i$. Triangle inequalities reduce exactly to $y_i\ge0,\ \sum_i y_i=1$. The logarithm of the unclipped bound is

$$
f(y)=\log_2\sum_j 2^{u_j(y)},\qquad
u_j(y)=\log_2 m_j - d_j\cdot(\mathbf 1-y).
$$

With $p_j=2^{u_j-f}$, the gradient is $g=\sum_jp_j d_j$ and the Hessian is $\ln(2)$ times the covariance of the $d_j$ under $p$. This gives convexity even if all active directions lie on a line.

First fix $y_3=z$ and minimize over $y_1=x$, $y_2=1-z-x$. Bisect on $g_1-g_2$, checking endpoints first. At the minimum only coordinates with the smaller of $g_1,g_2$ can carry positive mass among those two. The tangent inequality therefore gives a supporting slope $g_3-\min(g_1,g_2)$ for the minimized function of $z$. Bisect once more using that slope. This includes optima where a side approaches zero. If terminals must be distinct, interpret a coincident solution as a limit.

For any candidate, minimizing its tangent plane on the simplex gives

$$
f(y)-\underbrace{\left(y\cdot g-\min_i g_i\right)}_{\text{gap in bits}}
\le \inf_{y'} f(y') \le f(y).
$$

The output reports `tangent_lower_log2`, `gap_bits` and `log2_sum` before clipping. The tangent lower bound concerns the **geometric expression**. It gives no lower bound on the attainable overlap. The two caps use the feasible placements and are clipped to one. A cap smaller than floating-point range is printed as `null`. Use the corresponding log value in that case. The tangent gap is a floating-point estimate and does not enclose rounding error.

As an independent boundary calculation, a target of $(4,7,5)$ bits and two copies of $(2,2,2)$ give $f=1-(2,5,3)\cdot r$. The minimizing side lengths are $(0,1,1)$ and $f=-7$.

```sh
printf '4 7 5\n2 2 2 2\n' | /tmp/tg-triangle
```

## Exact projection for two pairings

The [four-terminal calculation](../derivations/pairings.md) has a closed optimum over all four factors. Often two factors are fixed. The [C++ solver](pairings.cpp) takes any rational matrices $M,C$ and returns the best approximation after optimizing $N,D$. It uses the GMP C++ interface for exact rational arithmetic.

```sh
c++ -std=c++17 -O2 compute/pairings.cpp -lgmpxx -lgmp -o /tmp/tg-pairings
printf '3\n0 1 0 -1 0 0 0 0 0\n1 0 0 0 1 0 0 0 0\n' | /tmp/tg-pairings
```

The first integer gives the dimension $q$, followed by $M$ and $C$ in row-major order. The example embeds the two-dimensional alternating form and identity into three dimensions. The answer is 4 units of captured energy, squared projection $4/9$ relative to the target, and relative squared error $5/9$.

With $M,C$ fixed, each column of the target is projected onto the span of the $2q$ tensors $M_{ij}\delta_{ka}$ and $C_{ik}\delta_{ja}$ for $1\le a\le q$. Their Gram matrix and their inner products with all target columns are

$$
G=\begin{pmatrix}
\|M\|_F^2 I&C^\top M\\
M^\top C&\|C\|_F^2 I
\end{pmatrix},\qquad
R=\begin{pmatrix}M^\top\\ C^\top\end{pmatrix}.
$$

The captured energy is $\operatorname{tr}(R^\top G^\dagger R)$. Eliminate one independent direction at a time by a Schur complement, accumulating the squared norm of the transformed row of $R$ divided by the current pivot. A zero diagonal of the residual Gram matrix means the corresponding residual column is zero. This costs $O(q^3)$ rational operations and $O(q^2)$ stored numbers. Bit lengths can grow during elimination.

Try two nearly coincident spaces.

```sh
printf '2\n1 0 0 0\n1 0 0 0\n' | /tmp/tg-pairings
printf '2\n1 0 0 0\n1 0 1/1000000 0\n' | /tmp/tg-pairings
```

The captured energy jumps from 1 to 2. For $M=e_1e_1^\top$ and $C=(e_1+t e_2)e_1^\top$, subtracting the two columns with $a=1$ and dividing by $t$ recovers the direction $e_2\otimes e_1\otimes e_1$ whenever $t\ne0$. This costs coefficients of size $1/|t|$. At $t=0$ the direction disappears. The optimum in the chapter permits arbitrarily large coefficients. A norm constraint on the free matrices would change this example.

## Sources

The [Euclidean width theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L25-L58) fixes the segment normalization. For a planar convex polygon the sum of absolute edge projections equals twice the projected width in each direction. Every unit edge has mean absolute projection $2/\pi$. Normalizing by that same factor for a unit segment yields half the perimeter.

The [direct-sum argument](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L289-L302) and the [correlation theorem](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2418) apply here to real or complex arrays in the target format. The [rectangular theorem](https://github.com/openai/math/blob/main/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean#L48-L62) concerns the cost of formal computation. [Its derivation](../notes/rectangles.md) explains the transition from an endpoint optimum to a positive tripod.

## Rank under a local precision requirement

[Chapter 33](../derivations/matrix-precision.md) derives the minimum rank of an approximant to a rational matrix tensor power with relative maximum error at most $p^{-b}$, as well as the limiting precision budget over all places. The [program](matrix_precision.py) uses Python 3.10+ and SymPy. Clear denominators jointly before entering a rational matrix. Scaling does not affect the answers.

```sh
python3 compute/matrix_precision.py '[[1,0,0],[0,5,0]]' --local 5 64 16
python3 compute/matrix_precision.py '[[1,0,0],[0,3,4]]' --local 5 64 16
```

For an independent small calculation use three copies and two digits. In the first case keep the all-unit direction and the three ways to use 5 once, giving rank four. In the second case both base directions are units and all eight remain. At zero digits the zero matrix suffices. Taking four digits forces all eight directions in both cases.

For repeated queries call `analyze(rows)` once, then `required_rank(result["smith"], p, k, b)`. After Smith reduction, group directions by their valuations. The recurrence uses $O(bd)$ arithmetic operations and $O(b)$ integer storage for $d$ distinct valuations. Counts can have $O(k\log r)$ bits. The full report also factors the product of the Smith factors for the list of contributing primes. The finite-rank query with known Smith factors avoids that operation.

### Several sites with one shared index

[Chapter 41](../derivations/weighted-labels.md) changes the cost constraint from a matrix rank to the spectral value of a tensor with any number of legs. For a shared index with unequal nonzero integer weights, run

```sh
python3 compute/weighted_labels.py '[1,5]' --copies 64 --local 5 16
python3 compute/weighted_labels.py '[3,-5,6,3]' --copies 4 --local 3 2 --budget 13
```

The [calculator](weighted_labels.py) first finds the minimum budget for the required relative finite precision. It uses that number for a separate real optimization unless a budget is supplied. The last pair of integers is the numerator and denominator of the optimal squared relative error. The outputs allow different approximants at the two places. The second example has 256 words. Exactly 13 have fewer than two factors divisible by three. At budget 13 the real relative squared error is $26619865/38950081$.
