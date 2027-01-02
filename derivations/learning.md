# How much interaction does a two-stream predictor need?

**Repository derivation** · [Overview](README.md)

Consider a layer that compares two independent collections of vectors. Each side may use arbitrary computation before the interaction. The output should contain all pairwise dot products. How much mean-square accuracy can a downstream tensor contraction recover?

Here is a deduction from the [correlation theorem](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2418). The new step in this note is projecting **functions** onto a prescribed coordinate system by local maps. The bound applies to population prediction and to complete Cartesian test grids. It makes no empirical claim about a trained language model.

## Model and theorem

Let $U,V$ be independent. Let $a(U)\in\mathbb R^{n\times d}$ and $b(V)\in\mathbb R^{m\times d}$ each be an orthonormal family of scalar functions in the corresponding $L^2$ space. In coordinates,

$$
\mathbb E\,a_{it}a_{i't'}=\delta_{ii'}\delta_{tt'},\qquad
\mathbb E\,b_{jt}b_{j't'}=\delta_{jj'}\delta_{tt'}.
$$

This requires no independence among coordinates on one side. Consider the target

$$
T_{ij}(U,V)=\sum_{t=1}^d a_{it}(U)b_{jt}(V).
$$

A branch places arbitrary square-integrable features of $U$ at $A$, features of $V$ at $B$, and a fixed linear readout with $nm$ outputs at $C$. The feature arrays can have several local indices. Auxiliary nodes carry fixed tensors. All connections are ordinary pairwise contractions. Sum the branches. The internal wires $e$ in branch $j$ have dimensions $r_e$. A placement of all the nodes in a common Euclidean space gives lengths $\ell_e$. Use

$$
B_j=\sum_{e\in j}\ell_e\log_2 r_e,\quad
W=\tfrac12(\ell_{AB}+\ell_{BC}+\ell_{AC})>0,\quad
w=\ell_{AB}\log_2 d+\ell_{AC}\log_2 n+\ell_{BC}\log_2 m .
$$

Here $\ell_{AB},\ell_{BC},\ell_{AC}$ are distances between terminals, whether or not the network contains those edges. Every such predictor $F$ satisfies

$$
\boxed{\frac{\mathbb E\|F-T\|_F^2}{nmd}
\ \ge\ \max\left(0,1-\sum_j 2^{(B_j-w)/W}\right).}
$$

The placement is a mathematical choice in the lower bound. The network graph and bond dimensions are fixed. One may optimize the right side over placements. Physical distance in a machine need not equal this choice.

## Proof

Write the coefficient of a predictor in the product basis as

$$
X_{it,ju,kl}=\mathbb E\big[a_{it}(U)b_{ju}(V)F_{kl}(U,V)\big].
$$

Independence makes the products orthonormal. The target coefficient is $Y_{it,ju,kl}=\delta_{ik}\delta_{jl}\delta_{tu}$. This is the product of three independent shared labels with dimensions $n,m,d$, and $\|Y\|_F^2=nmd$. By Bessel's inequality and the exact expansion of $T$,

$$
\mathbb E\|F-T\|_F^2
=\|X-Y\|_F^2+\mathbb E\|F-\operatorname{proj}F\|_F^2.
$$

Fix the wire indices. The integrand of a branch is a product of a function of $U$, a function of $V$, and constants. Expectation replaces the local encoder $\phi_\alpha(U)$ by the numerical array $\mathbb E[a_{it}\phi_\alpha]$, and similarly on the other side. **Every internal wire is unchanged.** Thus $X$ has a contraction realization with exactly the same budgets. Any sum of branches still has its original branch structure.

For $X\ne0$, minimize over rescalings to get $\|X-Y\|_F^2\ge\|Y\|_F^2(1-\gamma(X,Y)^2)$. Apply the [unequal-budget bound](branch-sums.md). When $X=0$ the lower bound follows directly. The orthogonal remainder cannot improve the loss.

There is also a converse about the role of nonlinearity. If the encoders admit arbitrary linear combinations of the target features, replace each encoder entry by its own orthogonal projection onto their span. This realizes $\operatorname{proj}F$ in the original wiring. Consequently the best risk over arbitrary encoders **equals** the best risk over encoders linear in those features. This assertion uses the product distribution and linearity in each local tensor. The geometric bound on the optimal value may still be loose.

## A computable example

Take an equilateral placement with unit distances and $n=m=d=q$. Then $W=3/2$ and $w=3\log_2q$. A family of $h$ branches of cost at most $2\log_2q$ must have relative squared loss at least

$$
(1-hq^{-2/3})_+ .
$$

At $q=2^{15}$ and $h=3$ this is $1021/1024$. The [explicit tensor](branch-sums.md) realizes all three required flattening ranks with this budget. Therefore comparing those ranks alone cannot rule out accurate prediction. The result holds for every choice of local feature dimension allowed by the wires, irrespective of training. The [calculator](../examples/overlap.py) gives the bound without forming any dense arrays.

A simple control exposes the dependence on the graph. One branch with the three target wires in place has $B=w$. The encoder arrays can be the input features, and the output uses the two free row indices. This computes the target exactly. It consumes the same terminal dimensions as the full-rank example.

## Which assumptions can change?

**Separated gates.** A scalar gate $g_j(U,V)=\sum_{k=1}^{s_j}p_{jk}(U)q_{jk}(V)$ can be absorbed into $s_j$ copies of the branch provided the new features remain square integrable. Multiply its cost term by $s_j$. Alternatively send one additional index from $A$ to $B$ of dimension $s_j$. This adds $\ell_{AB}\log_2s_j$ to $B_j$. Take the representation giving the smaller bound. A gate allowed to read the pair freely could simply calculate an output coordinate, and one such gate per coordinate solves the problem. Counting that joint computation is essential.

**Input dependence.** If the evaluation law dominates $\rho$ times a reference product law, then the unnormalized loss is at least $\rho$ times the product lower bound by integrating a nonnegative function. With no overlap assumption, taking $V=U$ can allow one encoder alone to compute the entire answer. The product experiment can be realized exactly by crossing independent data banks with uniform sampling and whitening their feature columns on the banks. Evaluating only matched pairs changes the measure.

**Attention.** The target is the score array before normalization. Actual self-attention typically has a common input and a nonlinear output map. A small error in the final weighted values need not imply a small score error. Even the rowwise softmax itself forgets a constant in each row. Neither the score lower bound nor its dependence on branch count can be transferred across those changes without a new argument.

**Quantum states.** For normalized real or complex coefficient arrays the [same squared overlap](../notes/correlation.md) is pure-state fidelity in the squared convention. A coherent sum of networks is in scope. A classical mixture with weights $p_j$ has fidelity against a pure target equal to the weighted sum of the individual squared overlaps. Thus it obeys the stronger bound $\sum_j p_j\min(1,2^{(B_j-w)/W})$. Normalization, allowed operations and success probabilities must be specified separately for a preparation protocol.

---

[All chapters](../README.md#reading-order) · [← D3 · Sums of networks](branch-sums.md) · [21 · Cuts and mixtures](cuts.md) →
