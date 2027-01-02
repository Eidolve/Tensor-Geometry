# When can geometry beat every cut?

**Repository derivation** · [Overview](README.md)

There is a tempting explanation for a successful geometric lower bound. Perhaps Euclidean distances simply encode stronger cuts. Here we can settle that question for one precise class. For a single network of ordinary wires and a target made of shared labels, optimizing the Euclidean overlap estimate recovers exactly the strongest cut estimate. **For a sum, the same statement fails exponentially.**

This is a derivation within the guide. The mathematical inputs are [mean width](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L25-L58), the [correlation inequality](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2418) and the [sum of branches calculation](branch-sums.md). The identities below concern the best value of that estimate. They do not assert that networks can always attain it.

## What a cut measures

Fix a finite set of terminals $S$ and a shared-label product $Y$. Each label has support $P\subseteq S$ and contributes $b_P=\log_2 q_P$ bits. Repeated supports add their bit counts. Place independent wires with dimensions $r_e$ on terminal pairs. Arbitrary local linear maps produce a coefficient tensor $X$. For a nontrivial bipartition $C\mid C^c$ write

$$
t_C=\sum_{P\text{ meets both sides}} b_P,\qquad
a_C=\sum_{e\text{ crosses } C}\log_2 r_e,\qquad
d_C=a_C-t_C .
$$

The normalized target has exactly $2^{t_C}$ equal nonzero Schmidt coefficients on this cut. Each crossing label is maximally entangled, and the other labels remain within one side. The candidate has rank at most $2^{a_C}$ by expanding just the crossing wires. Its squared overlap is therefore at most $\min(1,2^{d_C})$. This is an upper bound calculated from wire capacities. Taking the rank of a known coefficient tensor could give a lower ceiling.

## Why one network gains nothing from optimizing the shape

Take any placement $s\mapsto x_s$ with $W(S)>0$. For a standard Gaussian direction $g$ put $z_s=\langle g,x_s\rangle$ and $C_u=\{s:z_s\le u\}$. For fixed $g$ the measure of thresholds separating $P$ is its projected range. Sign symmetry gives

$$
W(P)=\sqrt{\pi/2}\ \mathbb E_g\int_\mathbb R
\mathbf 1\{C_u\text{ separates }P\}\,du.
$$

For $P=S$ this defines a normalization. Weight a cut by the expected length of the interval that generates it, times $\sqrt{\pi/2}/W(S)$. Denote the resulting probability distribution by $\pi$. A set and its complement may be identified. The **same** distribution works for every wire and every label.

For $B=\sum_e\ell_e\log_2r_e$ and $w=\sum_P W(P)b_P$ we obtain

$$
\frac{B-w}{W(S)}=\sum_C\pi_C d_C\ \ge\ \min_C d_C.
$$

Conversely, move all terminals of any one cut to its two endpoints at distance one. An arbitrarily small perturbation separates coincident sites if required. Width is continuous on finite configurations. The infimum of the normalized deficit is exactly $\min_C d_C$.

### What happens to hidden vertices?

The single-network equality survives **arbitrary auxiliary vertices** if we may optimize all positions. Keep the denominator $W(S)$ on the output terminals and let $V$ include the auxiliary vertices. Minimize over cuts of $V$ that separate at least two terminals. Call this minimum deficit $d_*$.

For a threshold cut of the full graph, there are only two cases. Inside the projected terminal range the deficit is at least $d_*$. Outside, no label is separated and the crossing wire cost is nonnegative. Pointwise,

$$
a_{C_u}-t_{C_u}\ \ge\ d_*\,\mathbf 1\{C_u\text{ separates }S\}.
$$

Integration gives $B-w\ge d_* W(S)$. Placing **all** vertices at opposite ends of a unit segment according to a minimizing cut gives equality in the limit. This proves the extension without assigning probability mass to thresholds that separate only hidden vertices. Fixing the positions of the hidden vertices in advance can prevent the converse construction. The [elimination of internal sites](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L674-L691) is why the branch index contributes a term on the terminal set.

## The order of averaging and summation

Suppose the candidate is a coherent sum of branches $X_j$ and $d_{jC}$ is the deficit for branch $j$. The same placement must work for the entire sum. Two candidate bounds, before clipping at one, are

$$
U_{\mathrm{cuts}}=\min_C\sum_j 2^{d_{jC}},\qquad
U_{\mathrm{geom}}=\inf_{\pi\ \mathrm{realizable}}\sum_j 2^{\sum_C\pi_Cd_{jC}} .
$$

Every isolated cut is realizable in the limit. Thus $U_{\mathrm{geom}}\le U_{\mathrm{cuts}}$. The second expression forms a weighted geometric mean **within each branch** before summing the costs. A branch that fills one cut and underfills others is now penalized for the latter.

The passage from a network to this sum uses the spectral direct-sum law with the diagonal on the *whole output set* as normalization. Interpolating the individual final rank inequalities alone would give a geometric mean of their sums, a weaker expression. Nor can one bound the cosine of an arbitrary coherent sum by adding the individual cosines. Almost cancelling terms could amplify a small residual.

## A complete solution for three sites

Let the sides be indexed by $i=AB,BC,CA$. Index a cut by the edge it leaves uncut. Write $W$ for the half-perimeter. The normalized lengths and the three probabilities satisfy

$$
r_i=\ell_i/W,\qquad \pi_i=1-r_i,\qquad
\pi_i\ge0,\qquad \sum_i\pi_i=1.
$$

Indeed a side crosses exactly the other two cuts. Conversely the three lengths $1-\pi_i$ sum to two and each is at most one, precisely the triangle constraints. **Every probability vector occurs.** With four terminals some mixtures already fail. The [four-terminal calculation](pairings.md) solves the placement problem in every ambient dimension for two competing pairings.

For a group of $m_i$ branches with deficit zero on two cuts and $-b$ on the cut indexed by $i$, minimize $\sum_i m_i2^{-b\pi_i}$. If the unconstrained solution is interior, equalizing the three terms attains the lower bound from arithmetic and geometric means,

$$
U_{\mathrm{geom}}=3(m_1m_2m_3)^{1/3}2^{-b/3},\qquad
\pi_i=\frac13+\frac{\log_2m_i-\tfrac13\sum_k\log_2m_k}{b}.
$$

For each positive integer $h$ choose a target with $15h$ bits on each edge. Each branch has $27h$ bits on its distinguished edge and $3h$ on the other two. Its deficits have just this form for $b=24h$. With multiplicities $(2^{9h},1,1)$ the optimum is

$$
\pi=(7/12,5/24,5/24),\qquad
U_{\mathrm{geom}}=3\cdot 2^{-5h}.
$$

Every cut admits at least two zero-deficit branches. Its estimate clips to one. The equilateral estimate also clips to one since $(2^{9h}+2)2^{-8h}>1$. At $h=1$ the optimum gives $3/32$ even though there are 514 branches. A minimizing placement has sides $(5/12,19/24,19/24)$ at half-perimeter one.

## What is computable

For arbitrary groups put

$$
f(\pi)=\log_2\sum_j m_j 2^{d_j\cdot\pi}.
$$

The gradient is the mean of $d_j$ under the normalized weights in this sum. Its Hessian is $\ln 2$ times their covariance. It follows that the tangent plane at any proposed $\pi$ bounds the optimum from below,

$$
f(\pi)-\left(\pi\cdot\nabla f-\min_i\partial_i f\right)
\ \le\ \min_{\sigma}f(\sigma)\ \le\ f(\pi).
$$

This gives a check on optimization accuracy independent of the search procedure. The [Rust program](../compute/triangle.rs) minimizes the convex expression including boundary placements. The [C++ calculation](../compute/example.cpp) evaluates the analytic optimizer through the [C interface](../compute/geometry.h). See [build commands and input format](../compute/README.md). The network description occupies four rows of data.

For the [independent two-stream regression model](learning.md), the same bound implies a relative population loss of at least $1-3\cdot2^{-5h}$. For pure-state approximation, it constrains fidelity to a specific product of shared labels. The argument requires that target structure. The [ground-state construction](../notes/peps.md) addresses a different, Hamiltonian-defined class.

---

[All chapters](../README.md#reading-order) · [← 20 · Two-stream learning and fidelity](learning.md) · [26 · Two pairings and a missing third](pairings.md) →
