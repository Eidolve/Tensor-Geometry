# Optimizing the tripod ratio

**Repository derivation** · [Overview](README.md)

Use the ordering $x\ge y\ge z\ge0$ from the [rectangular formula](../notes/rectangles.md) and put $d=(x+y)z-xy$. The case $x=y=z=0$ has ratio zero.

Here is a direct optimization of the tripod expression from [the matrix chapter](../notes/matrix.md). It explains the formula independently of the organization of the Lean proof. The geometric inputs are a common-label rate bounded below by the tripod value and attainment of that value on homogeneous tripods. Passing from that spectral optimization to the arithmetic exponent also requires the rank and program comparison theorems.

For positive arms $u_1,u_2,u_3$ set $h=(\sum_i 1/u_i)^{-1}$. Weight the three wires by $x,y,z$. Each arm contributes to two distances, so its coefficient is one of $p_1=x+y$, $p_2=x+z$, $p_3=y+z$. The extremal ratio of logarithmic values is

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

---

[All chapters](../README.md#reading-order) · [← D1 · A bound from Gaussian partitions](width-bound.md) · [12 · A twelve-terminal example](two-error-example.md) →
