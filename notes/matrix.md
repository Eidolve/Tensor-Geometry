# Why the Euclidean bound stops at two

[The matrix multiplication exponent is nine fourths](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex#L12-L83) uses formal arithmetic circuits. Even over finite fields the identities hold as rational functions of independent indeterminates. For every fixed field the paper obtains an infimum of exponents $9/4$. The upper bound supplies algorithms of order $O_{F,\varepsilon}(n^{9/4+\varepsilon})$ for each $\varepsilon>0$. The lower bound already constrains every fixed input size.

There are two very different kinds of equality in this proof. Equality at one point of a homogeneous tripod propagates over that tripod. Equality in a family of sphere tensor bounds is obtained under a hypothesis that will eventually be contradicted. Only the first is available without assuming a strict saving in matrix multiplication.

## A difference invisible to the distance matrix

The tensor $T_n=\sum_{i,j,k}e_{ij}\otimes e_{jk}\otimes e_{ki}$ shares three independent labels, one on each edge. A rank-$r$ decomposition supplies it from a *single* common label of size $r$. For wire distances $d_{ij}$ and three-way rate $D$, monotonicity gives

$$
(d_{12}+d_{23}+d_{31})\log n\le D\log r .
$$

[On a Euclidean flat](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex#L130-L155) the mean width of a triangle is its semiperimeter. Every nontrivial triangle therefore gives exactly $r\ge n^2$. Changing the shape cannot improve the exponent.

Write $d_{ij}=a_i+a_j$ with nonnegative $a_i$ using the triangle inequalities. This identity alone does not supply a branch point. The [tripod principle](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/boundary.tex#L15-L38) over an algebraically closed field has two parts.

- For every such triple of sites, $D\ge D_*=A-h$, with $A=\sum_i a_i$ and $h=(\sum_i a_i^{-1})^{-1}$. Set $h=0$ if an arm vanishes.
- On three actual infinite rays forming a metric tripod with radially homogeneous functionals, equality at one positive triple forces equality at all positive triples. So does vanishing **absolute** defect at infinity along one arm, the other two fixed and positive.

Since $h\le A/9$, the first part yields $2A/D\le9/4$. Maximizing the normalized spectral value thus gives an [upper bound](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/contact.tex#L683-L720) on asymptotic rank. To force a matching lower bound the argument needs a witness with $D$ sufficiently **small**. The necessary simultaneous equalities are $a_1=a_2=a_3$ and $D=D_*$. At unit arms they give $D=8/3$. At the same three pairwise distances, the rate on a Euclidean plane would be $3$.

## How the harmonic term enters

The [continuous polynomial multiplication profile](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/contact.tex#L22-L119) measures the logarithmic value of polynomial multiplication with input lengths $L_i/N\to t_i>0$, keeping every output coefficient. With natural logarithms and a common normalization,

$$
H(M(L))=D\ln N+P(t)+o(1),\qquad P(ct)=P(t)+D\ln c.
$$

Evaluation and interpolation bound the value from above. A convex piecewise affine weight on the degree axis with strict bends at interval boundaries keeps the equality cases of Jensen's inequality. This separates copies whose inputs all come from one interval. The resulting direct sums at larger degrees yield the complementary scaling comparison.

Take two inputs at $i,j$ and output at $k$. Write $d_i=a_j+a_k$ and $F_{ik}(t)=\exp(P_k(1,t)/d_i)$ for positive arms. The [determinant filtration and shifted three-block degeneration](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/contact.tex#L120-L190) refine the [six-permutation argument](precursors.md) by retaining the geometry of each leg. They give concavity and

$$
F_{ik}(3t+1)\ge 2F_{ik}(t)+F_{ij}(t).
$$

Comparing the exchanged inequalities at infinity forces equal asymptotic slopes $e^{c_i/d_i}$. Iterating their sum at $t_m=3^m(t+1/2)-1/2$ bounds the intercepts by

$$
t\le e^{-c_i/d_i}F_{ik}(t)\le t+\beta_{ik},
\qquad\beta_{ik}+\beta_{ij}\le1 .
$$

The upper envelope for inputs $(x,y)$ is $U_{ik}=c_i+(D-d_i)\ln x+d_i\ln(y+\beta_{ik}x)$. Put $E_{ik}=U_{ik}-P_k\ge0$. Since the derivative of a concave function is at least its limiting slope,

$$
\partial_y P_k\ge\frac{d_i e^{E_{ik}/d_i}}{y+\beta_{ik}x}.
$$

Swapping inputs supplies the other derivative. Homogeneity gives $x\partial_xP_k+y\partial_yP_k=D$. Test both at $u_i=1-h/a_i$, $u_j=1-h/a_j$ with reference intercept $\beta^*_{ik}=a_k/d_i$. The choice of $h$ ensures $u_j+u_i\beta^*_{ik}=1$ and $u_jd_i+u_id_j=A-h$.

Let $z_{ik}=d_i(\beta_{ik}-\beta^*_{ik})$ and $\Delta=D-D_*$. Expanding the reciprocal by $1/(1+r)=1-r+r^2/(1+r)$ gives the [contact inequality](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/contact.tex#L191-L244), for $\min u_i\ge\eta>0$,

$$
\frac{\Delta}{u_i u_j}
\ge -(z_{ik}+z_{jk})+
c_\eta\left(E_{ik}+E_{jk}+\frac{z_{ik}^2}{d_i}+\frac{z_{jk}^2}{d_j}\right).
$$

Sum over the three choices of output. Each row sum $z_{ik}+z_{ij}$ is nonpositive, so $\Delta\ge0$. The squares alone control deviations to order $\sqrt{\Delta}$ at fixed scales. Propagation needs a linear estimate. The row and column sums leave one alternating degree of freedom. Comparing the two upper envelopes cyclically cancels the three constants, forcing the alternating component to be of order $\Delta$ too.

## How a moving configuration creates contact

A [nonconstant analytic motion](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/motion.tex#L1-L56) here means a family satisfying translation symmetry, specialization and weighted submean conditions, with displacement vanishing at large valuation depth. Blow up at the onset of motion. The limiting branching is controlled by the valuation of differences of parameters. At four equal-depth tips write $L=2\ell$, $D_\ell$ for their common-label rate, and $p=\lim_{\ell\downarrow0}D_\ell/(2\ell)$.

[Three collision directions and two balancing directions](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/motion.tex#L340-L421) give

$$
0\le 3\frac{2\ell-D_\ell}{2\ell}
+\frac{D_\ell^- -D_\ell}{\ell}
+\frac{D_{3\ell/2}-D_\ell}{\ell}.
$$

The two extra directions balance the four depth slopes. Contracting the outer ray radially gives $\limsup D_\ell^-/(2\ell)\le p$. Thus $0\le3(1-p)+p$, or $p\le3/2$. Along a collision the two internal pair distances fall to $s$ while cross distances remain $L$. Convexity gives a four-tip value at most $L+(1/2+o(1))s$.

The paper now [decodes a rectangular product](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/boundary.tex#L40-L136) with outer dimensions $N^{1/2}$ and inner dimension $N^{1/4}$. For three arms $c,a,b$ the normalized wire cost is $c+3(a+b)/4\le D_*(c,a,b)$ because $ab/(a+b)\le(a+b)/4$. This uses only the universal inequality. The decoder splits each output into a sum of at most $N^\epsilon$ simple products and a correction in a common subspace of dimension at most $N^{1-\delta}$. Truncating the shear paths to typical letter counts limits the number of coordinates that can change. Exceptional paths go into the common low-dimensional correction.

[Copy the output to two sites](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/boundary.tex#L137-L211) $A,B$ and place the inputs at $C,D'$, with short pairs $AB,CD'$ of length $s$. The row and column labels each reach three sites. The inner index crosses the other short pair. Dividing by $\log N$ gives

$$
\frac{D_{ABC}+D_{ABD'}}2+\frac s4
\le\max\{D_\ell(s)+\epsilon s,(1-\delta)L+2s\}+o_N(1).
$$

Take $s/L<\delta/2$. Each three-tip rate is at least $L+s/4$ by the universal bound. First pass to large $N$, then shrink the configuration at fixed $s/L$. Rescale by $s/2$ and put $b=2L/s-1$. For each $\epsilon>0$ and sufficiently large $b$,

$$
b+\frac32+\frac{1}{4b+2}=D_*(1,1,b)
\le D(1,1,b)\le b+\frac32+4\epsilon .
$$

Sending $b$ to infinity before taking $\epsilon$ to zero makes the absolute difference vanish. A ratio tending to one would also hold for the Euclidean value $b+2$, whose limiting defect is $1/2$.

### From a boundary value to equal arms

Use reciprocal lengths $v_i=1/a_i$ and write the defect as $\Delta(v)$. Then $0\le\Delta(v)\le1/\sum v_i$ and $\Delta(rv)=r^{-1}\Delta(v)$. An infinite arm is a coordinate face. The [radial contraction comparison](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/contact.tex#L245-L317) uses the logarithmic value of polynomial multiplication optimized over input degrees with linear penalties. Adding an input and transferring degrees by a change of polynomial variables bounds its response to raising all penalties together.

Integrating the [directional derivative of this optimized value](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/contact.tex#L480-L587) and using the linear intercept estimates produces

$$
J_i(v)=\int_0^\infty
\big[\Delta(v+t e_i)-\mathbf1_{t\le1}\Delta(v)\big]\frac{dt}{t},
\qquad |J_i(v)-J_j(v)|\le C\Delta(v).
$$

At a zero of $\Delta$, the available $J_i$ agree and are nonnegative. Dilation of all coordinates scales this common value by the reciprocal dilation. Comparing with dilation one coordinate at a time gives the [strong minimum principle](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/contact.tex#L588-L681). Semiconvexity first rules out a strictly positive directional derivative at zero, since it would produce a divergent integral. Integration by parts then gives

$$
-J\ge \sum_{i:v_i>0}v_i\int_0^\infty\Delta(v+t e_i)\frac{dt}{t^2}\ge0 .
$$

Each tangential ray has zero defect. At an open face one more argument is necessary. Approach it from the interior, compare the normal integral with the vanishing tangential integrals, and use the transport bound to pass to the lower limit. The normal ray has zero defect as well. Homogeneity and iteration now reach equal arms.

## What if there is no such motion?

Suppose $\omega_F<9/4$ over an algebraically closed field. The preceding argument forbids the relevant motion. This is the branch on which the proof derives an impossible compression.

**Synchronization.** Let $\beta_H$ maximize the value per copy after taking powers and applying a joint functional at each new site. Under the strict saving, [the generic optimum](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/sync.tex#L12-L45) for a product of polynomial families is unchanged if all parameters are constrained to be the same. Independent choices always include the diagonal. The difficult direction allows a single compatible set of extension sites to support all the Laurent coefficients used next.

**Sphere tensors.** The [fermionic construction](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/fermions.tex#L27-L108) uses distinct marks $z_i$ to determine coefficients, while sites $x_i$ determine the values. An exterior generator $\psi_m$ has energy $m+1/2$. Contract generators on different marks by the kernel

$$
[x^m y^n]\frac1{z_j+y-z_i-x}
=\frac{(-1)^n\binom{m+n}m}{(z_j-z_i)^{m+n+1}} .
$$

Sum signed perfect matchings. As marks coalesce, the expansion factors through intermediate exterior spaces $V_h$. The logarithm of their dimensions grows with leading term $c\sqrt h$, $c=\pi/\sqrt3$ in natural units. [Fusion spans the full matrix space](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/fermions.tex#L140-L201) between two levels with input square-root energy at most the sum of theirs plus $O(1)$.

For $u_i=c\sqrt{h_i}/N$ and positive $\lambda_i$, the [penalized functional](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/sphere.tex#L26-L64) satisfies

$$
B_N=\max_{\mathbf h}\left(\frac{H(C)}N-\sum_i\lambda_i u_i^2\right)
\le E=\min_o\sum_i\frac{d(o,x_i)^2}{4\lambda_i}.
$$

Make the tensor at $o$, send the legs, then complete the square. For the reverse limit, [insert an extra leg](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/sphere.tex#L160-L231) at energy $g\sim N\log(2N)$ with normalized width $v=c\sqrt g/N$. Fusion isolates a rank-one map, yielding the original tensor times an independent wire. Subtract the original value. One common site $y_N$ must obey

$$
d(x_i,y_N)\frac{\log\dim V_g}{N}
\le2\lambda_i u_i v+O(v^2+\log(2N)/N)
$$

for every leg. Thus $E\le\sum_i\lambda_i u_i^2+O(v)$. [Reusing the levels at scale $N+1$](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/sphere.tex#L255-L295) bounds $(N+1)B_{N+1}-NB_N$ below by $N\sum_i\lambda_i u_i^2/(N+1)$. Summation forces $B_N\to E$.

**From incidence to sorting.** Project affine points $(u_i,v_i)$ to marks $u_i s+v_i$. Each pair collides at exactly one direction in the projective line. Thus all secants appear in the degeneration of a single family. For masses $a_i$, barycenter $o$ and radii $r_i$, let $K_L$ denote the largest initial directional saving from moving the common supplier of the legs on secant $L$, of widths $a_i r_i$. The [incidence bound](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/incidence.tex#L1-L71) is

$$
\sum_L K_L^2\le \sum_i(t_i-1)a_i^2 r_i^2
$$

where $t_i$ counts secants through point $i$. On a real line this reduces to expanding a square and using centering. In spectral geometry it controls permutation routing. [Conditional stable sorting](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/sorting.tex#L21-L43) takes $O(2^h h^p)$ trivalent network size for $2^h$ records of width $O(h)$, with $1<p<2$.

**Why the strict inequality matters.** [Concentrating arities](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/local.tex#L1-L27) keeps the large-station squared budget $O(WT)$ while reducing their count to $O(W/(DT))$. Cauchy–Schwarz bounds total large arity by $O(W/\sqrt D)$. The extra small tables still require routing and batched evaluation. In [one round](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/rounds.tex#L1-L58), a total-arity reduction by $h^{(1-\delta)a}$ against maximum growth $h^{(1+\delta)a}$ changes the upper bound $(\max u_v)^{p-1}\sum u_v$ by a factor

$$
h^{-a[(1-\delta)-(1+\delta)(p-1)]}.
$$

Only $p<2$ permits a positive $\delta$ with strict savings here.

**The contradiction.** For a fixed finite field, [compression](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/obstruction.tex#L27-L61) gives a power of $d=n^{o(1)}$ copies with separate exterior bits and size at most $d(mh^{-\gamma}+eh^\eta)$ for $m\le n^{1.05}$, $e\ge n$, $h=\lceil\log_2 n\rceil$. Yet [testing many lists](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/list.tex#L1-L46) can check a tagged permutation with two distinctness tests, and the [volume argument](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/list.tex#L86-L172) forces cost above $w^\sigma$ per exterior bit for up to $2^w$ lists, each containing $2^w$ words of $2w$ bits. Starting from a sorting network with cost per bit $O(w^2)$, [iteration](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/obstruction.tex#L67-L106) gives $x_{j+1}\le h^{-\gamma}x_j+h^\eta$ with $h=w+O(\log w)$. Fix $\eta<\sigma$ and $J>2/\gamma$. After $J$ rounds the cost per bit is $O(w^\eta)$ and the number of copies still lies inside the lower-bound range. This rules out the strict saving.

## Returning to arbitrary fields

[Extract the bilinear term](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/obstruction.tex#L113-L172) using $A+uX,B+vY$ with $u^2=v^2=0$ about a generic point. Each multiplication adds at most two new mixed products. The identity $bf=a$ handles a division. A strict saving would eventually beat the factor of two at a fixed matrix size. Specializing the finitely generated coefficient ring of that rank identity to a finite field contradicts the previous step.

[Tensor powers in a fixed format](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/consequences.tex#L6-L45) cost only a polynomial overhead to span a Zariski closure, which disappears under roots. Thus the geometric border rank is at least $n^{9/4}$ and asymptotic rank equals $n^{9/4}$. Cycling three copies of a rectangular product yields a square one. Together with flattenings this gives $\max\{ab,bc,ca,(abc)^{3/4}\}$ as a rectangular lower bound. The [paper's corollary](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex#L69-L87) bounds the dual exponent between $1/2$ and $2/3$. The [separate official formalization statement](https://github.com/openai/math/blob/main/lean/docs/379.md) records the sharper rectangular formula and $\alpha_F=1/2$.

---

[All chapters](../README.md#reading-order) · [← 05 · Six earlier algorithms](precursors.md) · [07 · Rectangular shapes](rectangles.md) →
