# The exact rectangular matrix multiplication exponent

How far can the inner dimension grow while the multiplication exponent remains two? For an $N\times\lceil N^t\rceil$ matrix times a $\lceil N^t\rceil\times N$ matrix, $0\le t\le1$, the [formal statement](https://github.com/openai/math/blob/main/lean/docs/379.md#L59-L69) gives **$t=1/2$** as the last such weight. The increase immediately above that threshold is quadratic.

## What counts as computation

The [Lean gate and program definitions](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/MatrixExponent.lean#L13-L58) count one operation for each addition, subtraction or multiplication. Input and constant gates are free. Output entries point to registers. There are no division gates. [Correctness and admissibility](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/MatrixExponent.lean#L76-L104) require formal polynomial identities even over a finite field.

For wire weights $(a,b,c)$, the program multiplies matrices of dimensions $D_c\times D_a$ and $D_a\times D_b$, where $D_w=\lceil N^w\rceil$ and $N\ge1$ is integral. A candidate exponent $\tau$ must permit, for every $\epsilon>0$, a constant $C>0$ and a correct program for every $N$ costing at most $CN^{\tau+\epsilon}$. The exponent $\omega_F(a,b,c)$ is the infimum of such $\tau$. It gives neither a finite-size operation count nor a bound on memory traffic.

The comparator file specifies the statements. The [proof declarations](https://github.com/openai/math/blob/main/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean#L10-L61) identify the program exponent with an integral-format exponent, use the exact theorem for nonnegative weights, and sort the result. The proof of the dual exponent invokes the square equality and rigidity.

## Formula and domain

For any field $F$ and any real weights, replace negative weights by zero, since $D_w=1$ for $w\le0$. Sort the results as $x\ge y\ge z\ge0$. Let $d=(x+y)z-xy$. The [rectangular theorem](https://github.com/openai/math/blob/main/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean#L48-L61) gives

$$
\omega_F(a,b,c)=
\begin{cases}
x+y,&d\le0,\\[3pt]
x+y+\dfrac{d^2}{4xyz},&d>0.
\end{cases}
$$

The first branch includes every coordinate plane, with no division by zero. For $x,y>0$, the region at the largest pairwise sum is precisely $z\le xy/(x+y)$. Sorting matters. The largest pair of exponents may describe the size of an input.

A [direct optimization over positive arms](../derivations/tripod-optimization.md) recovers the two regions from the tripod expression.

## What the exact result adds

The [September extraction method](https://github.com/openai/math/blob/main/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/introduction.tex#L65-L88) gave $\alpha>0.465$ and $\omega(1,0.709,1)<2.092$ in characteristic zero. The [November manuscript](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex#L64-L90) gives the square exponent $9/4$, the interval $1/2\le\alpha_F\le2/3$, and a rectangular lower bound by flattenings and cycling three copies. In exponent units that bound is $\max\{x+y,3(x+y+z)/4\}$. The [formal result](https://github.com/openai/math/blob/main/lean/docs/379.md#L59-L69) resolves the gap.

| Contracted weight $t$ | Flattening and cycling lower bound | Exact exponent |
| --- | --- | --- |
| $1/2$ | $2$ | $2$ |
| $3/5$ | $2$ | $121/60$ |
| $2/3$ | $2$ | $49/24$ |
| $0.709$ | $2.03175$ | $2.0616093\ldots$ |
| $1$ | $9/4$ | $9/4$ |

For $t=1/2+\delta$ with $0<\delta\le1/2$, the excess is $2\delta^2/(1+2\delta)$. At $t=3/5$ this is just $1/60$. The exact exponent has already increased where cycling still permits exponent two. An asymptotic gap this small cannot predict a hardware crossover without concrete algorithms and their costs.

---

[All chapters](../README.md#reading-order) · [← 06 · The matrix exponent](matrix.md) · [08 · Circuits and set systems](circuits.md) →
