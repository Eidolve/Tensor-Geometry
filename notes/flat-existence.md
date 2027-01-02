# Why there is no largest spectral flat

The first two chapters establish a [calculus of logarithmic functionals](spectrum.md) and [rigidity once a flat exists](rigidity.md). There is a real gap between rigidity and existence. A tree is CAT(0) and has no Euclidean plane. The extra power here comes from what the metric measures. An inequality valid simultaneously for *all* spectral metrics can implement a local tensor identity. That identity in turn can change the cost of a computation that reasons about its own implementation.

The [existence proof](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L203-L249) runs by contradiction. The following two uses of the same missing dimension have to meet, with quantitative bounds intact.

```mermaid
flowchart TD
  A["Largest flat has dimension k"] --> B["Uniform cube exclusion"]
  B --> C["Sparse graphs control squared distances"]
  B --> D["Long wires detect all local directions"]
  C --> E["Exact compression with permutation gates"]
  D --> F["Approximate permutation gates"]
  E --> G["Small network for repeated computations"]
  F --> G
  C --> H["Distribute the evaluator's trace"]
  G --> I["Strict bound on the difference"]
  G --> H
  H --> J["Program the difference to be identity"]
  I --> K["Contradiction on the same external wires"]
  J --> K
```

Everything from the sparse graphs through the computational acceleration below is conditional on the missing dimension. The theorem that survives the contradiction is the existence of flats over every field.

## Reducing a missing dimension to a forbidden finite array

The [field transfer lemma](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ports.tex#L12-L37) needs only the distances of finite configurations. In characteristic $p$, extend the spectral evaluations of the relevant wires from the prime field. In characteristic zero take the same real distance array over successively larger prime fields. Its diameter and a spanning tree bound the common normalization below and above. Countably many rational tensors in standard bases admit a simultaneous subsequential limit of evaluations. Each *fixed* restriction or product identity survives modulo every sufficiently large prime. Hence the limit respects all rational identities, and field extension finishes the transfer. Exhaust rational points in the desired flat by finite lists based at the origin. The pointed ultralimit realizes those rational points together, and completion fills their closure.

Suppose a dimension is missing. We may [fix a prime field and a largest dimension](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ports.tex#L39-L59) $k\ge1$. Magnifying a geodesic segment about its midpoint gives the first line. Even *approximate* realizations of the corners of a unit $(k+1)$-cube must now miss by a uniform amount in maximum distance error, allowing arbitrary positive rescaling. Otherwise the ultralimit has the exact corners. Equality in the CAT(0) rectangle inequalities fills the cube, and magnifying the interior gives a forbidden flat. This turns a global assumption into a bounded local obstruction.

## From the missing cube to sparse communication

A [port graph](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/port-graphs.tex#L20-L61) is useful because an arbitrary assignment of its vertices to spectral sites obeys

$$
\mathbb E_{i,j\ \mathrm{independent}}d(x_i,x_j)^2
\le \gamma\,\mathbb E_{i\to j}d(x_i,x_j)^2.
$$

The same degree and $\gamma$ must work for arbitrarily large graphs and for every spectral metric over the field. This lets a bounded collection of neighbors replace a dense collection in a comparison of wire values.

### A strict loss on a Grassmann graph

Take $m$ a sufficiently large power of two and consider $m$-planes in $\mathbb F_2^{2m}$. The binary field indexes a graph independently of the field of tensor coefficients. Average the squared image distance of two planes with sum of dimension $m+r$ and call the result $B_r$. In the [quadrilateral argument](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ports-appendix.tex#L33-L109), choose independent blocks $K,R_0,R_1,S_0,S_1$ of dimensions $m-r-s,r,r,s,s$. The four planes $K+R_i+S_j$ have side types $r,s$ and diagonal type $r+s$. Average the CAT(0) bound on the sum of squared diagonals. This yields

$$
B_{r+s}\le B_r+B_s,\qquad B_m\le m B_1.
$$

Why is the last inequality strictly improvable? Normalize $B_1=1$. Equality forces $B_r=r$ at every intermediate integer and equality in each quadrilateral, since the average of the nonnegative deficits vanishes. Opposite sides then agree. To see how this controls individual pairs, write the planes as a shared supplement of $m-r$ columns plus either of two independent lists of $r$ columns. Changing one supplement column to a column outside the total span leaves the image distance unchanged by the $(r,1)$ quadrilateral. For $r<m$ a spare direction permits such moves even between supplements inside the old span, using an intermediate column. To replace an unshared column $z$ by an outside column $z'$, first include $z+z'$ in the shared supplement. The represented plane stays fixed during the substitution. These moves connect the presentations, forcing squared distance $r$ pointwise for $r<m$.

Choose $k+1<m$ independent pairs of columns with $m-k-1$ common columns. Choosing one column of each pair realizes Hamming distance as *squared* image distance. These are the forbidden cube corners. Compactness now improves the global bound to $B_m\le(m-\eta)B_1$ for some $\eta>0$.

### Why a small strict improvement is enough

The [graph recursion](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ports-appendix.tex#L110-L243) uses random linear maps. Complementary subspaces see independent columns, while adjacent subspaces retain shared columns. Choose the slack so that $\alpha=(m-\eta)(1+\epsilon)<m$. After $j$ rounds, inner graphs of order $D^{m^j}$ have row support $O_j(D)$ and comparison cost $O(\alpha^j)$. A lazy Cesàro walk of length $t$ on the outer graph improves its comparison bound to at most $\max(12,48\gamma/t)$ by CAT(0) barycenter estimates. Replacing vertices by inner graphs and joining the ports by a matching trades this gain for the inner cost. Taking $t=m^j/4$ makes the coefficient of the old constant $O((\alpha/m)^j)$. Choose $j$ large once, then fix the degree parameters. Without the strict loss, this iteration has no guaranteed contraction.

## Converting quadratic inequalities to exact circuit expansions

For a demand graph $D$ and connected supply graph $S$, assign positive rational masses $p_e,q_e$. Suppose all spectral metrics satisfy

$$
\sum_D p_ed_e^2\le H_0\sum_S q_ed_e^2.
$$

Write $W_D(b)$ for the product of demand wires of bit widths $b_e$. For every $H'>H_0$, the [conversion theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L36-L128) yields

$$
W_D(b)=\sum_\alpha\left(\bigotimes_v L_{v,\alpha}\right)W_S(c_\alpha),
\qquad
\sum_S c_{\alpha,e}^2/q_e\le H'\sum_D b_e^2/p_e+O(1).
$$

The inversion of the masses follows from weighted Cauchy–Schwarz. With demand energy $L=\sum b_e^2/p_e$, the weighted demand is at most $\sqrt{LH_0\sum q_ed_e^2}$. A real supply ellipsoid of energy $LH'$ has support function $\sqrt{LH'\sum q_ed_e^2}$. A finite rational net retains strict domination after normalization. The maximizing supply depends on the metric. Taking a direct sum of alternatives permits **one** comparison against all spectral points. On expansion, communicating a common choice along a supply spanning tree keeps the local maps synchronized. Grouping choices by their total widths and retaining each word once inside its group preserves coefficients even in positive characteristic. Slack accommodates the extra communication.

The [six-site construction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L146-L253) explains where the saving comes from. Put $U,V$ one third of the way from $C$ to $M,N$, respectively. We abbreviate distances by endpoint pairs. Define

$$
E=\frac{AC^2+BC^2}{2}+\frac{AM^2+BN^2}{4}
 +\frac56(CM^2+CN^2)+DM^2+DN^2 .
$$

Squared-distance convexity at $U,V$ leaves $CM^2+CN^2+DM^2+DN^2$ after subtracting $\tfrac34(AU^2+BV^2)$. The midpoint of $MN$ bounds the remainder below by $CD^2+MN^2$. Since $AB\le AU+BV+MN/3$, Cauchy–Schwarz gives

$$
AB^2/3\le (25/27)\left[\tfrac34(AU^2+BV^2)+MN^2\right].
$$

Thus $E$ bounds the sum of both demands. The supply edges split into $\{AC,AM,CM,DN\}$ and $\{BC,BN,CN,DM\}$. Each group has total coefficient $31/12$. Dividing coefficients by $31/16$ gives each group the same mass $4/3$ as the demands. One layout makes the first group local, another makes the second local. For each expansion history a common layout leaves at most half the aggregate cost. Choose $31/16<H'<2$. Then $H'/2<1$ even after allowing strict comparison.

[Slot packing](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor-appendix.tex#L9-L106) and [degree restoration](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L405-L551) make the estimate repeatable. Sparse port graphs reconnect high-degree intermediate sites with bounded loss independent of their degree. A fixed block of shrinking steps absorbs this loss. With $P_i$ positions the block recurrence bounds $\mathcal L_{i+1}$ by $\mathcal L_i/4+O(P_i^2)$, and position counts shrink fast enough to sum the rounding errors. Under the lane and degree hypotheses of the [iteration theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L314-L341), every history ends with

$$
\sum_{e\,\mathrm{final}}b_e\le 2^{-T}\left(\sqrt{\mathcal L_0}+O(P_0)\right).
$$

This controls the remaining communication in *each* summand. The number of summands can be large. Evaluating the sum will use the field's addition explicitly.

## The second use of maximal dimension

For $n=2^h$, the [tagged permutation tensor](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/catalysts.tex#L35-L72) has entries one precisely when the addresses $a_i$ form a permutation and the $w$-bit payloads obey $q_i=p_{a_i}$. All those bits remain inputs. Place the data at the origin and borrow $b_j$ pairs of binary ports at $\pm e_j$. Their through identity $I_X$ costs $h_X=2\sum b_j$. The approximation contract is

$$
H(X-f\otimes I_X)\le h_X-D
$$

on every spectral placement of this ordered flat frame. The error may be nonzero. Its operational meaning is a strict saving compared with returning the borrowed pairs. Reopening $p$ fixed bits costs at most $2kp$ by summing their conditional tensors. [Substituting](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/catalysts.tex#L73-L93) $u$ new factors reduces the gap by at most $2ku$ by expanding the error subsets. Both estimates use a star of length $2k$ to encode the choice.

### Long wires as directional measurements

In Euclidean space a long segment reads displacement through

$$
\|M\alpha+u\|-M=\langle u,\alpha\rangle+O(\|u\|^2/M)
$$

for unit $\alpha$ and bounded $u$. The [local flattening lemma](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L342-L477) has to recover this behavior before any such coordinates have been granted to nearby sites. In a limiting configuration, nearly saturated long opposed wires give parallel lines. Splitting their parallel sets produces $\mathbb R^k\times Y$. Two distinct points in $Y$ would supply the extra coordinate for a forbidden cube. Thus on the required bounded neighborhoods the displacement has only the original $k$ components.

Passing from limiting rays to finite measurements takes an estimate. Along a ray $p_s$ from $c$ set $E_s=d(b,p_s)-s$ and $D_0=d(b,c)\le1$. Triangle inequality makes $E_s$ nonincreasing. Squared-distance convexity for $0<r<M$ gives

$$
(r+E_r)^2\le r^2+2rE_M+D_0^2,\qquad
0\le E_r-E_M\le D_0^2/(2r).
$$

One can fix a large finite $r$ before sending $M$ to infinity. Ordinary convergence on bounded balls alone would give no estimate at moving endpoints.

### How a probe decreases the potential

The [routing bound](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L1-L95) includes $\lambda_e y_e$ for placing $wy_e$ bits along length $\lambda_e$, plus $t_e^p$ for using slots at address scale $t_e$ with $p>1$. The total is at most $10n+2MN_c/w$ with $N_c$ borrowed bits. A slot at positive scale has at most $2^{t_e h+o(h)}$ possible partners. Including the slot term prevents spreading a tiny payload over arbitrarily many choices.

For the vector $z$ of remaining wire demands in payload units, the [adaptive potential](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L156-L205) uses $\langle u,v\rangle=n^{-1}\sum u_i v_i$ and

$$
F_s(z)=\max_{0\le x\le a}\{\langle z,x\rangle-sf(x)\}.
$$

The maximizer $x$ is a vector of dual variables. Strong convexity and the derivative condition at the lower face give $x_i>0\Rightarrow z_i>0$. If no functional realizes the proposed local values, [strict comparison on the ball](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/probing-appendix.tex#L42-L119) replaces a batch of demands with $x_i>0$ and their catalysts by a sum of strictly smaller total weight. The first-order saving in a small batch dominates the quadratic change of the potential.

For consistent values with excess weight, [measure signed movement](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L478-L563) using both signs of each axis. At a small scale $t=2^{-W}$ put $T=t^2$ and $v_i=(x_i-M)_+$. The score adds

$$
\frac{W^{-4}}{nN}\sum_i(v_i/T)^2
$$

to a small strongly convex quadratic, with $N=18(t^{-1}-1)+1$ path segments. Excess forces many readings with one sign satisfying $s(v_i/T)^2\ge1/(4k)$. A sampler [connects marked tiles into chains](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L564-L665) of length $\lceil32k/T\rceil$. A unit shortcut between endpoints forces at least one marked reading to halve. Otherwise the signed displacements telescope to more than the allowed length.

For updated dual variables $x'$, the score divergence $\mathcal D_f(x',x)$ subtracts the tangent approximation at $x$. A halved reading contributes at least $W^{-4}/(32knN)$ to $(s/2)\mathcal D_f$. This exceeds the term $t^p/n$ for large $W$, since $W^4Nt^p\to0$. The [schedule of demands](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/probing-appendix.tex#L121-L212) starts with half the demand at half the time parameter, so $F_{s/2}(z/2)=F_s(z)/2$. Injecting the remainder at rate $z/s$ makes the upper bound on the rate of increase

$$
\langle z/s,x'\rangle-f(x')\le F_s(z)/s-\mathcal D_f(x',x).
$$

The divergence therefore dominates the additional communication term. The step requires coherent coordinates along a chain only. A global embedding of the routing instance would assume more than local flattening supplies.

## From wide records to logarithmic width

The [width theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L1-L34) obtains for every $r>0$ a trivalent approximation of $\operatorname{Tag}(h,h)$ with size $O(2^h h^{1+r})$ and gap $2^h2^{-C(\log_2(2h))^2}$. Three arguments make the width reduction close.

1. [Pruning](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L211-L319) discards terms below the required bound on the catalysts. At $w\ge h^{1+\kappa}$ their $\Omega(nw)$ saving covers $O_k(nh\,\mathrm{polylog}\,h)$ selector and tag expenses. In surviving terms the budget bounds the number of shorter tests. [Compaction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compaction.tex#L11-L57) installs capacity for active slots.
2. [Sparse corrections](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L56-L129) amplify a batch of $s$ tests. Expanding exact tests as approximations plus errors and retaining terms with at most $\lfloor s/h\rfloor$ corrections makes the omitted terms contain many errors. After including the selectors the batch gap reaches $sD/(2h)$ under the lemma's size conditions.
3. [Stable radix packing](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L130-L210) relates the best overhead exponent $r(a)$ at width $h^a$ to the desired $r_*=r(1)$ by

$$
r_*\le1-1/a+\max\{r(a)/a,r_\infty\}.
$$

The [induction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L357-L441) uses a smooth upper profile $u(a)$ with slope $-b$, $0\le b<1$. A shorter call with address factor $T$ and width factor $Y$ consumes a relative allowance proportional to $T^{u(a)+ab}Y^{1-b}$ per slot. With $Y=T^p$ the count costs another $T^{-p}$, leaving $T^{u(a)+(a-p)b}$. Choosing $p$ just above one keeps the exponent positive. If $r_*>0$, start just above it with slope $-b_0$ where $1-r_*<b_0<1$ and flatten eventually at $r_*/3$. At $a=1+t$ for small positive $t$, both branches of the packing bound then improve on $r_*$. Thus $r_*=0$ as an infimum. An exactly linear-size network does not follow.

## Descent and the cost of exposing borrowed wires

The [exact compiler](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L16-L32) applies to a normalized trivalent network $G$ of size at most $m$, with $e$ open bits and $2^h\le m\le2^{Jh}$. For some $a>0$ and $\log_2 d=O((\log h)^2)$ it implements $G^{\otimes d}$ at size

$$
O\bigl(d(m/h^a+e\,\mathrm{polylog}\,h)\bigr)
$$

counting every bit incident to a tagged permutation call. [Stacking the copies, encoding the contraction records and matching wires](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L98-L268) convert the variable expansion into fixed calls. Approximate those gates at overhead exponent $a/4$. Exposing every borrowed pair at the next round would add the compiler's boundary term all over again.

The [lens estimate](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/descent.tex#L34-L148) chains returned wires through a grid of $g^k$ cells at spacing three. With $B$ pairs per direction per cell, only $g^{k-1}B$ per direction reach the exterior. Place external foci at $\pm Re_j$, $R\ge8g$. The longitudinal lengths telescope, and the transverse excess is $O_k(g^2/R)$ per rail by expanding the square root. For $E$ exterior pairs and up to $2^\ell$ choices the difference has logarithmic value at most

$$
2RE-D+O_k(Eg^2/R)+2kR(\ell+g^k).
$$

Every error term saves at least one gap $D$. The final term bounds all selectors and error subsets. Enlarging $R$ helps transverse cost and hurts selector cost, so the argument needs a range of admissible radii. [Grid reuse and iteration](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/descent.tex#L149-L246) give the [amortized simulation theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/descent.tex#L1-L32). With $V=2^w$, sufficiently few fixed input pins and any sufficiently large fixed $A$, a group of $q\le V^{o(1)}$ ticks of size $V$ has an approximation of size $\le qV/w^A$ and pointwise gap $V^{1-o(1)}$. Each tick keeps its own input.

## A program that makes the error equal identity

A [universal capped RAM](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex#L25-L142) sums the terminal weights of its accepting paths in $F$. Its tick has time $m\asymp V/w^{c_0}$. Uniform envelopes $Q$ on the batch size and $D_*$ below the gap let the construction expose $P=\lfloor D_* /(Q2^{\sqrt w})\rfloor$ pins per tick at loss $2kqP=o(D_*)$. The approximation $X$ is fixed **before** choosing the controller code $a$.

Let $Z(a)$ use exact ticks on the grid and $\widehat Z(a)$ use $X$. The lens estimate gives $H(Z(a)-\widehat Z(a))<2RE$ for all admissible controllers. An evaluator of $\widehat Z(a)$ guesses the selectors and contracted wires, multiplying the local entries. The saved work must also fit the separate input budgets of the exact ticks. The [trace construction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/trace-appendix.tex#L1-L106) sorts memory operations by address and time with unique auxiliary histories, then compresses the resulting network. Its [distributed expansion](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex#L143-L187) is

$$
\widehat Z(a)[u]=\sum_{\xi,t}\prod_j f_{\xi,j}(u|_{J_{\xi,j}},t).
$$

Here $\xi$ chooses a compression history and $t$ the remaining shared wire values. For each history the $J_{\xi,j}$ partition input and advice positions independently of their values, keeping paired ends together. Local products can therefore be assigned before learning the external bits. For evaluator time $U$ and $T=g^kq$ ticks, the work ratio is $Uw^{c_2}/(Tm)=O(w^{c_0+c_1+c_2-A})$. Choosing $A$ large absorbs the interpreter and distribution costs. Keeping each pair together makes one touch of its rail sufficient.

Finally [program the controller](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex#L189-L324) with one simulation selection for each admitted $(\xi,t)$ and a unique additional selection carrying the through identity. Each wire assignment outside its touch is forced. Multiplicities would alter field coefficients, so uniqueness matters. The evaluator takes controller bytes as ordinary input to a capped interpreter. Its trace layout was fixed before those bytes were supplied. Thus no unbounded recursive invocation is required.

Entrywise this yields $Z(a)=\widehat Z(a)+I$. The very same difference now costs $H(I)=2RE$, a contradiction. The field transfer at the beginning gives all finite dimensions. Only now can the Hilbert-space construction and the [mean-width law](rigidity.md) be used without a flat-existence hypothesis.

---

[All chapters](../README.md#reading-order) · [← 03 · Euclidean rigidity](rigidity.md) · [05 · Six earlier algorithms](precursors.md) →
