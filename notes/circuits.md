# How one functional can compare incompatible decompositions

A flattening is a rank test after a specific split of the tensor legs. A sum of circuit outputs need not respect any common split. The first two papers let each summand choose its own minimizing placement of **intermediate** indices while forcing all summands to deliver to the same terminals. A third paper uses the difference between the value of independent labels and a single common label to bound a family of sets.

## One state sum and three computation models

[Paths, trees and grids separate Valiant's hierarchy](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/intro.tex#L34-L75) assigns a label in $[q]$ to every edge of $G=(V,E)$. At each vertex the table entries are independent formal variables. Its polynomial is

$$
Z_{G,q}=\sum_{\alpha\in[q]^E}\prod_{v\in V} X_{v,\alpha|_{E(v)}}.
$$

Read the coefficients of monomials containing one variable in each vertex slot. Factor each slot's index into its incident edge labels. The resulting tensor is a product of equality wires, one per edge. Across any cut $C$ the flattening has rank $q^{|\partial C|}$, since crossing edges give identities and uncut edges only contribute nonzero one-sided factors.

With $q=n$ the paper gives the following lower bounds over every field. The border model takes Zariski closure over the algebraic closure after extracting the target degree component. Variables in distinct slots stay independent.

| Graph | Efficient computation | Lower bound |
| --- | --- | --- |
| Path on $n$ vertices | Width-$n$ algebraic branching program for iterated matrix product | Formula size $n^{\Omega(\log\log n)}$ |
| Complete binary tree with $\lfloor\log_2(2n)\rfloor$ levels | A circuit reusing subtree messages indexed by the parent edge | Branching program size $n^{\Omega(\sqrt{\log\log n})}$ |
| $n\times n$ grid | Boolean summation over edge encodings, with invalid labels contributing zero | Circuit size $n^{\Omega((\log n)^{1/12})}$ |

These witness $\mathrm{VF}\subsetneq\mathrm{VBP}\subsetneq\mathrm{VP}\subsetneq\mathrm{VNP}$. The formula bound extends to the determinant of independent variables. A numerical tensor network with repeated local tables or a fixed number of states per edge would change the hypotheses.

### The common terminals lemma

Let $d=|V|$, $e=|E|$, $w=\log_2 q$. Put the two ends of each edge on opposite unit vectors of a dedicated Euclidean axis. The target costs $2ew$. Sum the terminal vectors at a vertex to get $a_v$, and put $a_C=\sum_{v\in C}a_v$. Cancellation on internal edges and orthogonality on crossing edges give $\|a_C\|^2=|\partial C|$.

Suppose a summand has rank at most $R$ on a cut with $|\partial C|\ge b$. Supply the factors from $0$ and $z=\lambda a_C/\|a_C\|$ and connect them with one rank label. A unit terminal $u$ satisfies $\|u-z\|\le1-\langle u,z\rangle+\|z\|^2/2$. The [cost comparison](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/cuts.tex#L75-L151) therefore gives

$$
H(\text{summand})\le2ew-\lambda(w\sqrt b-\log_2R)+ew\lambda^2.
$$

If $\log_2R<w\sqrt b/2$, choosing $\lambda=\sqrt b/(4e)$ saves at least $wb/(16e)$ for **every** summand. An ordinary sum of at most $2^d$ terms adds at most $O(d\sqrt{\log(2d)})$, from the mean width of the fixed terminal set. For $1\le e\le2d$ and $2\le d\le w^{1/3}$ this overhead is eventually smaller. Closed sublevel sets of the functional carry the contradiction to border limits. The drop from $|\partial C|$ to $\sqrt{|\partial C|}$ enforces compatibility across many cuts.

### Why the three separations require different cuts

**Grid.** [Homogenize through degree $d$](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/grid.tex#L24-L109). Descend through high-degree gates, following the larger factor at a product and accumulating the smaller one into its multiplier. At the first drop to degree at most $2d/3$, more than $d/3$ remains. Collecting by slot subset yields balanced cuts of rank $O((s+1)(d+1)^2)$ for circuit size $s$. In an $r\times r$ grid at least $r/3$ mixed rows suffice for that many crossing edges. Otherwise each color has a full row, and every column crosses. Pinning all but a grid of side $\lfloor(\log_2 n)^{1/6}\rfloor$ gives the small $d$ needed by the lemma.

**Tree.** One edge can already split a complete binary tree nearly in half. A [branching program](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/tree.tex#L29-L95) allows a cut at a prescribed cardinality $k$ by splitting paths after the $k$th selected variable. With prefix slot set and split vertex fixed, prefixes and suffixes pair freely. Each such vertex contributes rank one on that cut.

For $h$ levels let $b_0$ indicate whether the root belongs to $C$. Let $c_j$ sum the changes of membership from parents to children heading subtrees of $j$ levels. Telescoping over root-to-vertex paths gives

$$
|C|=b_0(2^h-1)+\sum_{j=1}^{h-1}c_j(2^j-1),\qquad
\sum_j |c_j|\le|\partial C|.
$$

Boundary at most $u$ yields at most $2\binom{2(h-1)+u}{u}$ sizes by counting positive and negative changes. For $u$ a sufficiently small constant times $h$, this misses a size $k$. Every cut of that size crosses $\Omega(h)$ edges. A subtree with $h$ of order $\log\log n$ suffices.

**Path.** Every cardinality occurs as a prefix. The [formula decomposition](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/path.tex#L35-L108) records the first product that splits a nonempty slot set into two nonempty parts. Recursing gives an ordered tree of slots. For a split $s$, leaves in its descendant set $B_s$ share a gate address of length $\ell_s$. Each leaf path contributes $\sum_{s:v\in B_s}\ell_s\le h$ at formula depth $h$. Shapes, orders and length lists cost at most $4^dd!(h+1)^{d-1}$ terms. Actual address choices are sent as shared labels within a term.

For each dyadic $k\le d/2$, [group maximal subtrees](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/path.tex#L120-L181) of size at most $k$ in leaf order into clusters of sizes $[k,2k)$ except possibly the last. Move each supplier by $\lambda z_v$, where

$$
z_v=\sum_k\frac{k}{d}\frac{a_{C_k(v)}}{\|a_{C_k(v)}\|}.
$$

Every cluster is a proper subset of a connected graph. At least $d/(2k)$ clusters contribute at each scale, so the summed first-order gain before scaling is at least $\lfloor\log_2 d\rfloor/2$. For $b=|B_s|$, scales $k\ge b$ translate the whole descendant set together. Smaller scales meet at most $2+b/k$ clusters, hence the mean width is at most

$$
C\sum_{k<b}\frac{k}{d}\sqrt{\log(2+b/k)}=O(b/d).
$$

All address labels together cost $O(\lambda h)$ by summing the leaf budgets. Against this, the wires save $\Omega(w\lambda\log d)-ew\lambda^2$. Choosing $\lambda$ a small multiple of $(\log d)/d$ rules out small depth $h\ll w\log d$ after including the summation term. [Balancing and projection](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/path.tex#L184-L246) transfer the result to formula size on the long path.

## A dichotomy for Hamiltonian cycle and the permanent

[Circuit lower bounds for Hamiltonian cycle and the permanent](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/intro.tex#L22-L51) gives the degree-component border-size lower bound

$$
\exp\left(c\frac{(\log N)^2}{(\log\log N)^2}\right)
$$

at all sufficiently large orders $N$ in each fixed characteristic. The constant is absolute. Directed Hamiltonian cycle sums monomials of single-cycle permutations. The permanent includes every permutation and requires characteristic different from two in this result. In characteristic two it coincides with the determinant.

The [geometric alternative](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/intro.tex#L108-L140) asks whether the characteristic has *ports*. These are arbitrarily large regular graphs of uniformly bounded degree with one nonlinear Poincaré bound for all placements in the associated spectral spaces,

$$
\mathbb E_{i,j} d(x_i,x_j)^2\le C\mathbb E_{ij\in E} d(x_i,x_j)^2 .
$$

The first pair is independent uniform and the second a uniform edge. Failure produces unusually effective placements. Success yields a contraction algorithm and enables a counting contradiction. The paper does not need to classify the characteristics.

### Without ports

For $d$ zero-sum Euclidean unit vectors, the expected squared norm of the sum of a uniform half is $d^2/(4(d-1))$ when $d$ is even. Indeed each squared norm enters with probability $1/2$ and each ordered cross term with probability $(d-2)/(4(d-1))$. Some bisection therefore has only $O(\sqrt d)$ norm gain.

The [binary lamp theorem](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/lamps.tex#L1-L65) uses a Hadamard cone. For $L$ balanced layouts $b_\ell$ it finds common unit row sites $x_i$ of barycenter zero and a pair $Z_{\ell,0},Z_{\ell,1}$ per layout. The two points are at most one apart, have radii $O(\sqrt{\log d+\log L})$, and satisfy

$$
\sum_i\langle x_i,Z_{\ell,b_\ell(i)}\rangle\ge cd/\sqrt{\log d},
\qquad \langle x,z\rangle=(\|x\|^2+\|z\|^2-d(x,z)^2)/2 .
$$

The pairing is homogeneous under positive dilations. It need not be bilinear. Taking products of cones adds pairings, enabling a minimax passage from estimates against distributions on layouts to simultaneous estimates.

To keep the target expensive the proof uses [exterior minors and threshold ranks](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/exterior.tex#L11-L74). With supply subspaces spanning dimension $e$, adding a full-space supplier at bias $s$ gives a value function whose right derivative counts the deficiency $e-r_s$. Subtracting the asymptotes and integrating yields

$$
\lambda(L)=\int_0^\infty r_s\,ds-\int_{-\infty}^0(e-r_s)\,ds.
$$

In a one-dimensional supply problem complementary exterior powers pair in dimension $\binom{\ell}{p}$. At $u=p/\ell$ the maximum of $r h(u)-a u$ with entropy in nats occurs at $u=(1+\exp(a/r))^{-1}$. This links a rank threshold to the logistic tail. A [fixed binary tensor](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/packing.tex#L100-L167) admits row restrictions after placement, allowing the proof to select suitable minors without changing the original hard instance.

For row cost scale $w$, moving the suppliers to $\tau Z$ saves at first order $\tau(cwd/\sqrt{\log d}-\log R)$ and costs $O(wd\tau^2(\log d+\log L))$ at second order. The [diagonal bound](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/prices.tex#L199-L274) contributes $O(\sqrt{\log d})$ per shared summation bit even though the whole placement need not be flat. With all balanced layouts $\log L=O(d)$, take $\tau$ a small multiple of $1/(d\sqrt{\log d})$. Then $w$ a sufficiently large multiple of $d(\log d)^{3/2}$ covers summation. [Grouping powers by rows](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/comparison.tex#L1-L27) multiplies the exponent while keeping degree $d$.

### With ports

The [compression identity](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/compress.tex#L1-L92) has the form

$$
A=\sum_\lambda\sum_z\prod_v\left(\sum_{y_v}K_{\lambda,v}(z|_v,y_v)\right).
$$

The bits $z$ are shared across locations while $y_v$ is private to $v$. For $P$ locations and maximum wire width $D$, after $t$ blocks the shared length falls to $O(2^{-t}P(D+1))$, while each private job grows by a constant factor per block. Evaluate the private sums separately for each shared choice. For closed bit networks of volume at most $s$ and degree at most $s^{1/20}$ this gives contraction with $2^{O(s^{1-\eta})}$ operations and local queries. The conditional [integer multiplication lower bound](fourier.md) uses the implications of this algorithm for satisfiability.

The [counting argument](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/gap.tex#L35-L78) compresses a larger time allowance into a shorter common allowance with private jobs. A simulation using a hypothetically small counting table then attempts to count itself with one extra success. Border complexity adds a problem. Individual terms can have poles even though the sum is regular. For instance $u=t^{-1},v=t^{-1}-t$ give $u^2-uv=1$.

The [Cartier construction](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/cartier.tex#L1-L97) converts boundary values in $\mathbb F_p$ into simultaneous eigenvalues. Choose $q=p^u$ greater than the relevant pole order of a test differential $\eta$. When $A$ specializes to $z\in\mathbb F_p$, the vanishing of $(A-z)^q$ makes $A^q\eta$ and $z\eta$ have the same residue. The formula

$$
C_q\left(\sum_jv_js^j\,ds\right)=\sum_i v_{qi+q-1}^{1/q}s^i\,ds,
\qquad C_q(A^q\eta)=A C_q(\eta)
$$

brings the expression back to first degree in $A$. The residue trace supplies a common nonzero vector $\Omega$ with $W(H)\Omega=Z(H)\Omega$ for descriptions $H$. Only matrix entries need to be generated. For a nonzero coordinate $H_*$, [exchanging finite sums](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/border.tex#L15-L78) would imply

$$
\sum_H Z(H)\Omega(H)=\Omega(H_*)+\sum_I(W(I)\Omega)_I
=\Omega(H_*)+\sum_I Z(I)\Omega(I),
$$

a contradiction. Characteristic zero is handled by prime specialization of finite data. The two branches return to the same polynomials via [sparse projections](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/gadgets.tex#L1-L54) from weighted Boolean verifiers, with unique extensions of accepted guesses. The resulting complexity statement concerns formal arithmetic circuits.

## Sunflowers and agreement across coordinates

[An exponential bound for sunflowers](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/intro.tex#L1-L65) bounds any family of distinct sets of size at most $k$ containing no $r$ distinct members with a common pairwise intersection, for $r\ge3$. Writing $H=\log_2(2r)$ and $L=\log_2(2H)$, its size is at most

$$
B_r^k,\qquad B_r=2^{C H^4L^{5/2}} .
$$

Private padding makes every set have size $k$. A random $k$-coloring retains an expected fraction $k!/k^k\ge e^{-k}$ of rainbow sets. Write them as words in color order. A sunflower requires every column to be constant or pairwise distinct. Among $r$ words, if two agree everywhere and all columns pass, all words coincide. If no two agree everywhere, passing gives a sunflower. Thus a tensor that kills partial repetitions in each column leaves only the diagonal on a sunflower-free family.

For $N$ words give each group $P_i$ an independent word label. Normalize diagonal rates by $w(P)=\delta(P)/\delta(S)$. If $\rho=w(\bigcup_iP_i)-\sum_i w(P_i)>0$, the [diagonal comparison](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/words.tex#L134-L164) gives $\rho\log_2N\le kf$ for net cost at most $f$ per column. The hard part is keeping $f$ bounded as the alphabet grows.

### Why the voting step has small net contribution

A [degree tensor](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/vote.tex#L19-L90) $W_m(C)$ keeps total degree $m-1$. In positive characteristic $p$ take $m$ a power of $p$. Extract the coefficient of $t^{m-1}$ from the product modulo $t^m=zt$. At nonzero $z$ interpolation at $m$ distinct roots bounds the value of $V(z)$ by $w(C)\log_2m$. Each reduction by $m-1$ degrees contributes one factor $z$, hence $V(0)=W_m$ and $V'(0)=W_{2m-1}$ in the corresponding local ranges.

To recover the cost one needs equality for the ordinary slot. The [intersecting-set degeneration](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/degree.tex#L29-L110) uses $t^m=u^m=0$ and replaces one local variable by $t+zu$. Frobenius makes this change compatible with the quotient. At zero the two factors belong to the union and intersection. Thus the unnormalized value divided by $\log_2m$, denoted $f$, is submodular on intersecting sets. Repeated translation gives

$$
N\|v\|\le f(K+[0,Nv])\le f(K)+N[f(K+[0,v])-f(K)] .
$$

Dividing by $N$ and using the subadditive upper bound makes addition of a segment increase the value by exactly its length. Rotation averaging converts a convex body to a ball, itself a limit of segment sums. Convexity and the original upper bound then pin the rate to mean width.

For [majority voting](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/vote.tex#L95-L153) allocate one slot per symbol. Sum over terms with one differentiated slot and report that symbol's projection. For $z\ne0$ the derivative multiplies an entry by $(\sum_i e_i-(m-1))/((m-1)z)$, a sum of local operators. Each summand needs one wire to the destination. Summing over voters costs another $\log_2|C|$, and specialization preserves the bound.

For $n$ active voters take $a=\lfloor n/2\rfloor+1$, $m\ge100(n+1)^2$ and $d=\lfloor(m-1)/a\rfloor+1$. Each voter lowers the degree in its chosen slot by $d$. A majority consumes $ad>m-1$, so only differentiation of the winning slot survives. Yet $nd\le2(m-1)$, allowing the derivative slot to support unanimity. Unused slots return their original value. This estimates a **net change in the tensor functional**, with no claim of an ordinary one-wire communication protocol.

### Removing dependence on alphabet size

The [mask recursion](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/masks.tex#L59-L109) splits a letter into head $a$ and tail $v$, retaining $v+m_a$ for a mask indexed by the head. Equal letters remain equal. A partial repetition can escape only if every shortened symbol is the same value $z$. Then $m_a=v+z$ at every occupied head, which permits reconstruction and subtraction of the false positives.

The [geometric layout](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/geometry.tex#L19-L64) splits active voters into two substantial groups, which therefore agree on a strict majority in near-unanimous cases. Its two destinations are farther apart than the sum of the longest incoming lines by at least $4\rho$. The [cost recurrence](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/recurrence.tex#L1-L84) first obtains a small linear slope with inner surplus $2\rho$, then logarithmic cost by removing a constant fraction of remaining bits. A final enlargement by $\alpha=\rho/(10r)$ per group retains surplus $9\rho/10$ and gives correction terms weighted by $2^{-\alpha t/2}$ for $t$ remaining bits. The geometric series removes the alphabet length.

Finally [the quantitative bound](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/recurrence.tex#L219-L280) multiplies $\rho^{-1}=O(H\sqrt L)$ by cost $O(H^3L^2)$ for $r\ge4$. A separate planar construction covers $r=3$. Choosing one element in each of $k$ disjoint blocks of size $r-1$ already gives $(r-1)^k$ examples. The gap in the dependence of the base on $r$ remains.

---

[All chapters](../README.md#reading-order) · [← 07 · Rectangular shapes](rectangles.md) · [42 · Depth-five circuits](depth-five.md) →
