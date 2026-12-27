# The exact rectangular matrix multiplication exponent

When does shortening the contracted dimension make matrix multiplication as cheap in exponent as its output size? For an $N\times\lceil N^t\rceil$ matrix times a $\lceil N^t\rceil\times N$ matrix, $0\le t\le1$, the last such weight is **$t=1/2$**. The increase immediately above that threshold is quadratic.

## What counts as computation

The [Lean gate and program definitions](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/MatrixExponent.lean#L13-L58) charge one for each addition, subtraction or multiplication. Input and constant gates are free. Output entries point to registers. There are no division gates. [Correctness and admissibility](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/MatrixExponent.lean#L76-L104) require formal polynomial identities even over a finite field.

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

## Deriving the transition from a tripod

Here is a direct optimization of the tripod expression from [the matrix chapter](matrix.md). It explains the formula independently of the organization of the Lean proof. The geometric inputs are a common-label rate bounded below by the tripod value and attainment of that value on homogeneous tripods. Passing from that spectral optimization to the arithmetic exponent also requires the rank and program comparison theorems.

For positive arms $u_1,u_2,u_3$ set $h=(\sum_i 1/u_i)^{-1}$. Weight the three wires by $x,y,z$. Each arm contributes to two distances, so its coefficient is one of $p_1=x+y$, $p_2=x+z$, $p_3=y+z$. The extremal price ratio is

$$
R(u)=\frac{\sum_i p_i u_i}{\sum_i u_i-h}.
$$

Letting $u_1$ dominate shows $\sup R\ge p_1$. A proposed bound $\lambda\ge p_1$ holds for all positive arms exactly when

$$
\left(\sum_i(\lambda-p_i)u_i\right)\left(\sum_i1/u_i\right)\ge\lambda
\quad\text{for every }u.
$$

Cauchy–Schwarz gives the infimum of the left side as $(\sum_i\sqrt{\lambda-p_i})^2$. Equality uses $u_i$ proportional to $(\lambda-p_i)^{-1/2}$, with zero coefficients handled by a limit. For positive weights the function $\sum_i\sqrt{1-p_i/\lambda}$ increases strictly from its value at $p_1$ to $3$.

At $\lambda=x+y$ the test becomes

$$
\sqrt{y-z}+\sqrt{x-z}\ge\sqrt{x+y}
\iff (x-z)(y-z)\ge z^2
\iff xy\ge(x+y)z.
$$

When it fails, put $S=xy+xz+yz$ and $\lambda=S^2/(4xyz)$. The three roots $\sqrt{\lambda-p_i}$ have common denominator $2\sqrt{xyz}$ and numerators

$$
xz+yz-xy,\qquad xy+yz-xz,\qquad xy+xz-yz .
$$

The first is positive by the failed test, the others by ordering. They sum to $S$, so the test is tight. Subtracting $x+y$ leaves precisely $d^2/(4xyz)$. The change of regime reflects which arms can witness the optimum. On the first branch an increasingly dominant arm suffices. In the strict second branch a finite positive triple attains it.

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

[All chapters](../README.md#reading-order)  ·  [← 06 · The matrix exponent](matrix.md)  ·  [08 · Circuits and set systems →](circuits.md)
