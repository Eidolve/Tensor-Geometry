# Explicit evaluations for codes and bases

The appendices to *Arithmetic tensor geometry* turn spectral values into expectations of ranks. The code formula is exact at finite length. The exterior-power formula controls an optimized sequence of degree sectors with a finite-length error estimate. In both cases the random direction is shared by all the coordinates. The two laws of this direction differ.

## A Gaussian threshold formula for a finite abelian code

Let $A_j$ be finite abelian groups, $C\le\prod_{j\in J}A_j$, and put leg $j$ at $x_j\in\mathbb R^d$. Over any coefficient field write

$$
T_C=\sum_{c\in C}\bigotimes_j e_{c_j},\quad
S_t=\{j:g\cdot x_j>t\},\qquad g\sim N(0,I_d).
$$

For any ordinary spectral system on the entire Euclidean flat, [the cut formula](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7066) is

$$
H_C(x)=\frac{\sqrt{2\pi}}{2}\mathbb E_g
\int_{\mathbb R}\log_2 r_{T_C}(S_t)\,dt,\qquad
r_{T_C}(S)=\frac{|\pi_S C|\,|\pi_{S^c}C|}{|C|}.
$$

A translation to an affine coset simply permutes local basis vectors. For two sites a distance $a$ apart, the expected length of separating thresholds is $a\sqrt{2/\pi}$, giving $a\log_2 r$ as required.

**Evaluating one draw.** Sort projections $u_j=g\cdot x_j$ in decreasing order. With $P_i$ the first $i$ coordinates, sum $(u_i-u_{i+1})\log_2 r(P_i)$ over consecutive pairs. Ties have zero width. For a linear code generated over $\mathbb F_q$, scan the generator columns in both directions with incremental elimination. The three log cardinalities in the rank formula are ranks of column subsets multiplied by $\log_2 q$. The field of code symbols here need not equal the tensor coefficient field.

### The algebra behind the ranks

A nonzero row of the [cut matrix](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7350-L7395) sees a coset of $\pi_{S^c}\ker(\pi_S|_C)$. Different row supports are disjoint or identical. Each rectangular all-ones block has rank one, and the block width is $|C|/|\pi_SC|$. Divide the visible column count by that width to obtain the formula for $r_{T_C}(S)$. Over the complex numbers the normalized state consequently has equal nonzero Schmidt coefficients at each cut. Its entanglement entropy in bits is $\log_2 r_{T_C}(S)$.

The stronger property used to recover a single spectral value from all these cuts is [local extraction with sequential decoding](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7183-L7229). Fix any order and write $S_j$ for the predecessors of $j$. For every admissible prefix the allowed next symbols form a coset of

$$
K_j=\pi_j\ker(\pi_{S_j}|_C).
$$

Number the symbols within each coset from $1$ to $m_j=|K_j|$. The symbol alone determines its number. To invert, the prefix fixes the coset and the number selects its member. This gives a bijection between all codewords and a Cartesian product of independent numbers. The bit widths are

$$
a_j=\log_2 m_j=f(S_j\cup\{j\})-f(S_j),\qquad
f(S)=\log_2|\pi_SC|.
$$

Consequently one can collect all the numbers without first sharing prefixes. Distributing them must respect the order.

### A copy along a segment costs one codeword

Keep a copy of each symbol at both $x_j$ and $x_j+v$. Let $E$ be the resulting value and $m=|C|$. Then [segment copying](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7067-L7163) gives $E=H_C(x)+\|v\|\log_2m$. The upper bound follows from convexity of the functional in the placement and its limiting slope for a large displacement.

For the reverse inequality concatenate $n$ translated two-layer tensors, each with its own word $c_i$. At each interior layer replace the two symbols by their difference. Gather the endpoint words at $0$ and $nv$ for a cost independent of $n$. The variables $c_0,d_1,\ldots,d_{n-1}$ with $d_i=c_i-c_{i-1}$ range independently over $C^n$. The matrix between the ends, with differences fixed, is translation by $\sum d_i$.

Commuting translations can fail to be diagonalizable in positive characteristic. Extend to an algebraic closure preserving the finite set of spectral values and simultaneously triangularize. Conjugating an upper triangular matrix by the diagonal of powers $t^{m-1},\ldots,1$ multiplies position $(i,j)$ by $t^{j-i}$. Specializing at zero leaves $m$ diagonal entries, each a character evaluated on $\sum d_i$. Repeated characters still have distinct diagonal addresses. Copy this address to the interior, use extensions of the characters to the product group to cancel each character coordinatewise, then erase the temporary addresses. The additional width over the end segment is bounded by the width of the hull of $0$ and the $x_j$, independent of $n$. Therefore

$$
n\|v\|\log_2m+(n-1)H_C(x)\le nE+O(1).
$$

Divide by $n$. The replicated code is again a subgroup of the same size, so [iteration over segments](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7164-L7181) permits copying to all vertices of a zonotope $Z$ for the exact increment $W(Z)\log_2m$, where $W$ denotes normalized mean width.

### Realizing every order in a single construction

The [ordering chambers](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7231-L7285) come from the hyperplanes $g\cdot(x_i-x_j)=0$ plus coordinate hyperplanes. The Minkowski sum of the symmetric segments generated by their normals is a zonotope. Scale it so that its support function $h_Z(g)$ dominates all $|u_j|$ off zero. Each open chamber exposes a vertex $v$ fixing a decreasing order, up to coincident points.

Let $V$ be the vertex set. The increment of width when a label already at $p+tV$ is copied to $(t+1)v+Q$ has integrand

$$
[t(g\cdot v-h_Z(g))+g\cdot(v-p)+h_Q(g)]_+ .
$$

For large $t$ only the chamber exposing $v$ contributes in the limit. The positive part is dominated by a constant times $\|g\|$. Thus different orders can be used simultaneously with each evaluated only on its own chamber.

For [collection](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7307-L7346), send each local number from $x_j+tV$ to $(t+1)v$. This costs the increment with $p=x_j$, $Q=\{0\}$, hence integrand $h_Z-u_j$. Each vertex recovers a word. In the reverse construction, distribute numbers from a word at $tV$ to translates of the coordinate and all its successors. Now $p=0$ and $h_Q=u_j$ because the list is decreasing. The increment uses $h_Z+u_j$. Since $\sum a_j=f(J)$, the common terms cancel, and the matching bounds give

$$
H_C(x)=\sqrt{2\pi}\,\mathbb E_g\sum_j a_j(g)u_j .
$$

For fixed $g$, expand the sum as $f(J)\min u_j+\int_{\min u}^{\max u} f(S_t)\,dt$. Average this with the expression for $-g$. The two minimum terms subtract $f(J)$ over the threshold interval. The remaining integrand is $f(S_t)+f(S_t^c)-f(J)$, the desired log rank. The [failure of integrated ranks on arbitrary sums](arithmetic.md) explains why the group-specific two-way construction was necessary.

## Scored exterior powers and a maximum-weight basis

Now use the natural-log normalization $P_x=(\ln2)H(\cdot\,;x)$ and $\Delta_x=W(\{x_i\})$. Let $v_1,\ldots,v_s$ span $K^r$ over any field $K$. Color $j\in[n]$ selects columns of a basis. At input $i$ record the set $S_i$ of colors selecting it. The coefficient of $(S_1,\ldots,S_s)$ is the determinant of the list $v_i\otimes e_j$ for $j\in S_i$, in lexicographic order. It vanishes unless $\sum_i |S_i|=rn$. It keeps the sign arising from grouping by color.

Restrict to degrees $|S_i|=k_i$ to obtain $T_n(\mathbf k)$ and assign each occurrence score $t_i$. For the maximum over nonzero sectors

$$
M_n=\max_{\mathbf k}\left[P_x(T_n(\mathbf k))+\sum_i t_i k_i\right],
$$

[the scored exterior-power theorem](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7523) gives

$$
F=\lim_n M_n/n=\mathbb E\max_{B\ \mathrm{basis}}\sum_{i\in B}(t_i+x_i\cdot Z),
\qquad
0\le nF-M_n\le s\Delta_x\ln(n+1).
$$

Here $Z$ has rotationally invariant law with $\Pr(v\cdot Z>u)=(1+e^u)^{-1}$ for every unit vector $v$. In dimension zero take $Z=0$.

The optimized finite sector may fall short. Two copies of one nonzero column at unit distance with zero scores have $M_1=0$ because each sector is simple. The limit is $\int_0^\infty(1+e^u)^{-1}du=\ln2$.

### Why maximizing over degrees costs little

[Partition the colors](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7524-L7584) into groups of size $n,m$ with prescribed degrees $k_i,l_i$. Regrouping contributes only the constant sign $(-1)^{\sum_{i>j}k_i l_j}$. Thus $M_{n+m}\ge M_n+M_m$. A linear upper bound follows by gathering all inputs at one site. This proves existence of the limit. Conversely, split $jn$ colors into $j$ batches. Each input per batch can have at most $n+1$ degrees, giving at most $(n+1)^{sj}$ tables. A fixed table contributes the product of its batch sectors. Including the sum over all tables gives $M_{jn}\le jM_n+sj\Delta_x\ln(n+1)$. Divide by $j$ and pass to infinity.

The proof reduces to homogeneous systems. Convexity makes $P_{\lambda x}(T)/\lambda$ nondecreasing. Its two endpoint systems sandwich each sector. Once both give the same limit, all intermediate systems do as well.

### Local elimination and diminishing increments

Write $b_i=(x_i,t_i)$, and let $\Phi$ denote the limiting scored value. [Adding a column at the same $b$ in the span of the others there](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7585-L7641) leaves $\Phi$ unchanged. Replace each color generator by the corresponding linear combination, extend by exterior powers and split degrees among the receiving columns. There are polynomially many degree choices for fixed lists, and the total score is preserved.

For two labelled lists whose intersection spans $V$,

$$
\Phi(A\cup B)+\Phi(A\cap B)\le \Phi(A)+\Phi(B).
$$

Place them in $V\oplus V$ and shear $(a,b)\mapsto(a+b,b)$. Common columns recover both $(v,0)$ and $(0,v)$ by local elimination. In a sector where the intersection fills the second copy with $rn$ columns, any additional second component kills the determinant. Thus a $B$-only column $(v,v)$ can be treated as $(v,0)$, leaving precisely union and intersection.

Place each column at all vertices of a convex polytope. Interior copies are free by convexity. [Adding a common segment](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7642-L7691) to all the polytopes increases the value by $r\Phi_1(S)$, with $\Phi_1$ the rank-one functional. The upper bound uses a basis. For the lower bound chain many translates along the segment. The inequality above bounds later increments by the first one. Divide the total displacement cost by the number of translates. Iteration and passage to limits give the corresponding rule for zonotopes and balls.

### Why the direction has logistic projections

For $S=[(0,0),(v,-z)]$ with $\|v\|=1$, degree $a$ at the second point makes the coefficient matrix a signed permutation on $\binom na$ complementary subsets. The maximum term and the log of the sum differ by at most $\ln(n+1)$, so

$$
\Phi_1(S)=\lim_n n^{-1}\max_a\left[\ln\binom na-az\right]=\ln(1+e^{-z}).
$$

[Extending this calculation](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7692-L7788) to an arbitrary convex body $K$ requires a single compatible direction law. On continuous functions on the upper hemisphere set $J(f)=\inf_{h_L\ge f}\Phi_1(L)$. This is sublinear and agrees with $\Phi_1$ on support functions. Take a supporting linear functional at $h_K+h_D$ for the unit ball $D$. Positivity gives a measure $\mu$. The rule for adding the ball forces equality separately on $K,D$. The deficits on centered segments are nonnegative and continuous with zero spherical average, hence zero in every direction.

Writing hemisphere points as $(\xi,\tau)$ gives $\int\tau\,d\mu=1$ and $\int(v\cdot\xi-z\tau)_+d\mu=\ln(1+e^{-z})$. Letting $z$ grow in each signed coordinate direction removes the equator. Push $\tau d\mu$ forward under $\xi/\tau$. The negative right derivative with respect to $z$ gives the logistic tail. All one-dimensional projections together determine the law, so the resulting $Z$ works for every $K$.

An [explicit representation](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7789-L7809) is $Z=(2\sum_{j\ge1}\xi_j/j^2)^{1/2}G$, with independent unit-mean exponentials $\xi_j$ and an independent standard Gaussian vector $G$. Its directional characteristic function is $\prod_{j\ge1}(1+u^2/j^2)^{-1}=\pi u/\sinh(\pi u)$. Drawing separate perturbations for two identical parallel columns would give a spurious gain from maximizing between them and violate local elimination.

### Removing dependent columns by common convexification

A minimum of linear functions is generally concave. [Add one common zonotope](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7810-L7856) to all columns,

$$
Q=\sum_{i<j}[b_i,b_j],\quad h_i(u)=h_Q(u)+b_i\cdot u,\quad
\ell_S(u)=\min_{i\in S} h_i(u).
$$

For the projections inside $S$ ordered $y_1\le\cdots\le y_l$ with $l\ge2$, their pairwise maxima summed plus the minimum have coefficients $1,1,2,\ldots,l-1$. The coefficients are nondecreasing, so rearrangement writes the sum as a maximum of linear forms. All other terms are already support functions. Thus $\ell_S$ is the support function of a polytope $D_S$, nested in reverse inclusion order.

[Process subsets from largest to smallest](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7857-L7898), adding the span $L_S$ of the corresponding columns at $D_S$. Initially supply the entire space at $D_J$. Diminishing increments sandwich the gain between rank-one calculations on a basis of $L_S$ with value

$$
\dim L_S\,\mathbb E[(\ell_S-g)_+(Z,1)] .
$$

One bound uses $g_1=\max_{T\supsetneq S}\ell_T$. The other $g_2$ includes earlier incomparable sets as well. If $\ell_S>g_1$, then $\min(\ell_S,\ell_T)=\ell_{S\cup T}\le g_1$ for every incomparable $T$. Hence $\ell_T\le g_1$. Otherwise both positive parts vanish. The bounds agree direction by direction.

[Sum these increments](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7899-L7933). With $h_*=\min_i h_i$, the directional value is

$$
r h_*+\int_{h_*}^{\max_i h_i}\operatorname{rank}\{v_i:h_i\ge z\}\,dz .
$$

Scan descending weights, retaining a column exactly when the span increases. Above each threshold the retained columns span all those available and no basis can retain more. Thus the integral with its base term gives the maximum basis weight. Every basis uses precisely $r$ columns. Subtracting the common $r h_Q$ under expectation removes the auxiliary zonotope.

For the [shear example](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7482-L7521), the four columns $e_1,e_2,e_1,e_1+e_2$ have only one dependent pair, the first and third. For each shared draw discard the lower of those two weights, then sum the largest two that remain. The optimized limit gives sector-wise upper bounds for the corresponding minors. It does not make every prescribed degree sector asymptotically maximizing.

---

[All chapters](../README.md#reading-order) · [← 11 · Modular flats](modular-flats.md) · [14 · Transfer across places](transfer.md) →
