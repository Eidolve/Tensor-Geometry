# Transferring a spectral deficit across places

[Arithmetic tensor geometry, Part IV](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5558-L5593) asks how small a representation of the same algebraic tensor can be at different places. At a distinguished complex embedding it almost copies labels. Elsewhere it admits an unusually accurate approximation with a smaller logarithmic value. A field trace brings these two statements into a single vector space. Divisibility controls one error of the [two-error inequality](arithmetic.md), ordinary norm controls the other.

The order of the proof matters. We first isolate the contradiction needed over the rationals. We then construct the relevant rational tensor in two different ways. Finally we derive a deficit in the logarithmic value from a restriction on memory access. That last calculation can be read independently.

## A uniform bound that survives a change of radix

All logarithms here are binary. Let $J$ grow, use $\mathrm{poly}$ for fixed polynomial bounds in $J$, and take $P$ superpolynomial with $\log P\le\mathrm{poly}$. The target $X$ is a nonempty product of shared labels $D_{R_j}(d_j)$ on sites $S$, with $1\le\Delta(S)\le3$ and polynomial log entry count. Write $\mathcal P$ for the supremum of logarithmic values over the compatible whole-plane functionals. Three [rules of calculation](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5611-L5675) will do most of the work.

$$
\begin{aligned}
w=\mathcal P(X)&=\sum_j\Delta(R_j)\log d_j,\\
\mathcal P(V^{\otimes k})&=k\mathcal P(V),\\
\mathcal P\left(\sum_i V_i\right)&\le
\Delta(S)\log\sum_i 2^{\mathcal P(V_i)/\Delta(S)}.
\end{aligned}
$$

The first equality holds because every functional gives the same answer on those factors. The second uses the same maximization problem at every copy. For unequal factors only subadditivity is needed. For the last inequality take a block direct sum and fold its blocks onto the common sites.

A convenient consequence concerns a Laurent family whose lowest nonzero coefficient is $V_0$. Suppose all nonzero parameter values have value at most $u$, and the exponent range has length $D$. In the $k$th power the lowest coefficient is $V_0^{\otimes k}$. Shift to a polynomial and interpolate from $kD+1$ nonzero points. The last two rules give

$$
\mathcal P(V_0)\le u+\frac{\Delta(S)\log(kD+1)}{k}.
$$

Take $k\to\infty$ for this fixed family. Even very large degrees cost nothing in the limiting inequality.

A [polynomial certificate](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5676-L5719) writes $V=\Phi(z)$ with integer polynomial entries of bounded degree and bounded log coefficient mass, both polynomial in $J$. The parameters at this evaluation have $\log^+|z_i|\le 2^{\mathrm{poly}}$. The critical quantifier is

$$
\mathcal P(\Phi(z'))\le u\qquad\text{for every complex parameter tuple }z'.
$$

An individual evaluation could have a small value because of accidental cancellation. The proof will replace the radix in *all* binary expansions by an indeterminate. This explains why a circuit's shared parameters have to encode its dependence restrictions across the whole family.

### The forbidden rational decomposition

The [modular lemma](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5721-L5824) takes $1/\mathrm{poly}\le g=o(1)$, $q=\lfloor P^{1/10}\rfloor$ and $t=\lceil J^B\rceil$. Assume for every fixed positive integer $B$ and sufficiently large $J$ a decomposition

$$
X^{\otimes t}=Z+G+L,\qquad G\in 2^q\mathbb Z^{D_X^t},\qquad
\|L\|_F=J^{-\omega(1)}
$$

where $D_X$ counts entries. In $Z$, each of $m$ scaled products has $t$ certified factors with summed bounds at most $t(w-g/2)$. Assume $\log m\le tg/100+\mathrm{poly}+O(\log t)$ under the paper's uniform size conventions, with fixed exponents independent of $B$. Here $J^{-\omega(1)}$ decays faster than every inverse polynomial.

There are two distinct precision requirements. To approximate $Z$ sufficiently closely one may initially need extremely long binary expansions. To use the arithmetic inequality the denominators must be short relative to $q$. The following change of radix separates the requirements.

1. Take real parts by adjoining conjugate terms. Round the real and imaginary parameters in conjugate pairs using $s=\lceil2^{J^C}\rceil$ binary places with $C$ sufficiently large and fixed independently of $B$. For degree $d$, coefficient mass $2^h$ and parameter magnitude at most $2^M$, telescoping each monomial bounds an entry error by $2^{h+1-s}d\,2^{d(M+1)}$. This also absorbs the cost of passing to Frobenius norm.
2. Replace the common radix by $z$. The resulting Laurent tensor $W(z)$ has integer coefficients, exponents in $[-ds,ds]$, and coefficient norms at most $D_X^{t/2}2^h(O(s))^d$. Every monomial contributes at most $(O(s))^d$ products of digits. The log of this norm bound is polynomial in $J,t$.
3. Discard powers below $-b$ for $b=\lceil P^{1/20}\rceil$ and evaluate at $2$. The discarded tail costs at most the coefficient norm bound times $2^{-b}$. The new $Z_0$ and its residual $L_0=X^{\otimes t}-G-Z_0$ have denominator dividing $2^b$. Both $b/q$ and $\|L_0\|_F$ are superpolynomially small.

Truncation followed by evaluation is a linear functional of the coefficients. Interpolate it from at most $2ds+1$ values of the *untruncated* family. The spectral cost of this interpolation and the two-error lower bound now disagree.

$$
\begin{aligned}
tw-O(1)&\le \mathcal P(Z_0)\\
&\le t(w-g/2)+3\big(\log m+\log(4ds+2)\big)\\
&\le tw-\tfrac{47}{100}tg+\mathrm{poly}+O(\log t).
\end{aligned}
$$

Choose $B$ large enough that $tg$ dominates the fixed losses. This order of choices is why the powers of $J$ in the hypotheses must be uniform.

## One multiplier for all places

Let $r=[K:\mathbb Q]$ and $d_v=[K_v:\mathbb Q_{v_0}]/r$. Assume the logarithms of the degree and root discriminant are polynomially bounded. Put $h_v(A)=\log\max(1,\max_i |A_i|_v)$. Joint size adds the maximum archimedean $h_v$ to the weighted sum at finite places. Entries with a common denominator ideal contribute only one denominator term.

The [covering lemma](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5826-L5919) gives a field element in prescribed local balls of radii $2^{r_v}$ when

$$
\sum_v d_v r_v\ge\log(r|\operatorname{disc}K|^{1/r}).
$$

Finite radii belong to the value groups and the usual integral conditions hold almost everywhere. Finite balls specify a coset of a fractional ideal. Scale the archimedean lattice by the inverse radii. Under the trace pairing the dual ideal, the product formula and arithmetic–geometric mean give a shortest dual length at least $\sqrt r\,2^{\sum_vd_vr_v}/|\operatorname{disc}K|^{1/r}$. Lattice transference bounds the original covering radius by one. The bound is independent of the centers. In particular, lifting an extremely large local scalar need not increase the cost of approximation.

### When accuracy comes from other embeddings

[Archimedean transfer](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5931-L5967) rules out the following simultaneous conditions for a tensor $T$ of size at most $H$, with $P\le H\le 2^{\mathrm{poly}}$.

- Every complex embedding of $T$ has a certificate of bound $w+1$.
- At a distinguished embedding $\iota$ the distance to $X$ is at most $2^{-P^{1/5}}$ in Frobenius norm.
- At other archimedean places of total weight $\rho$, tensors certified at $w-g$ approximate $T$ to $Q$ bits, where $Q\le2^{\mathrm{poly}}$ and $\rho Q\ge H/g^4$.

The theorem also allows an integral target $Y\equiv X\bmod 2^q$ with bound $w+1$, norm at most $2^{H_0}$ for $P\le H_0\le H$, and error at most $2^{-H_0/g^4}$.

To see why, put $k=\lfloor g^2t\rfloor$. For the direct target take $U=T^{\otimes t}$. For the congruent target [retain only the first terms](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5968-L6029) of

$$
U=\sum_{j=0}^k [z^j]\big(T+z(Y-T)\big)^{\otimes t}.
$$

Each omitted term contains more than $g^2t$ small differences at the special embedding. At a selected place write $\sigma(T)=V+E$ and retain at most $k$ further error factors among the untouched copies. The resulting $Z_\sigma$ differs from $\sigma(U)$ by at most $2^{3tH-g^2tQ}$. Expand the differences in the retained terms. At most $2k$ factors need the loose bound, so the cost is at most $t(w-g)+2k(1+g)\le t(w-g/2)$. The logarithm of the number of terms is $O(tg^2\log(1/g))=o(tg)$.

[Choose $\xi$](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6030-L6072) in $2^q$ times the denominator ideal of $U$. Allow magnitude $2^{g^2tQ/3}$ at selected places and radius $2^{-4tH}$ elsewhere at infinity. Center the special ball at $1/e_\iota$, with $e_\iota=1$ for a real embedding and $2$ for a complex pair. Center the others at zero. The weighted sum of log radii is at least

$$
-q-5tH+\rho g^2tQ/3\ge -q-5tH+tH/(3g^2).
$$

The covering lemma applies. The trace of $\xi U$ is divisible by $2^q$. Its special contribution is close to $Y^{\otimes t}$, the selected contributions are close to scaled $Z_\sigma$, and the rest are negligible. Move the selected terms across the equality and subtract the integral multiple $Y^{\otimes t}-X^{\otimes t}$. This yields precisely the forbidden decomposition.

### When accuracy comes from a finite prime

[Finite transfer](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6207-L6244) uses $P\le H\le P\,\mathrm{poly}$, $Q/P$ superpolynomial and $\log Q\le\mathrm{poly}$. At places $\Sigma$ over a specified finite place with total weight at least inverse polynomial, require $h_v(T)\le H$ and $\|T-F_v(\theta_v)\|_v\le2^{-Q}$ in the entrywise maximum norm. Here $F_v$ has degree at most $P$ and joint coefficient size at most $Q\,\mathrm{poly}$. The $\theta_v$ realize the same point in the paper's [fixed algebraic parameter space](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6116-L6172).

For each $v$ and each complex embedding, approximations of bound $w-g$ must exist to $QJ^C$ bits on every sheet over a set of at least half the base polydisc measure. This holds for arbitrarily large fixed $C$ and sufficiently large $J$ depending on $C$. The set may vary, while the families and bounds remain fixed. At the special embedding use the direct target.

Now the multiplier may grow to $2^{Q/3}$ at the selected finite places. The trace approximates $X^{\otimes t}$, but may have denominators there. The ultrametric bound gives

$$
\|\xi U-\xi F_v(\theta_v)^{\otimes t}\|_v
\le 2^{Q/3-Q+(t-1)H}\le 2^{-q}\le |2^q|_v.
$$

[Clear denominators](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6245-L6343) in a fixed chart where $F(a,b)=0$ is monic in $b$ with invertible discriminant and $d(a)\ne0$. Reduce powers of $b$ to write

$$
d(a)^D F_v^{\otimes t}=\sum_\mu c_\mu\mu(a,b),\qquad D=O(Pt).
$$

Leave the coefficient tensors $c_\mu$ alone. Lift each scalar $\xi(\mu/d^D)(\theta_v)$ to $u_\mu\in K$ to the precision set by $2^q$ times the denominator ideal of $c_\mu$, prescribing zero at the other finite places with the corresponding precision. Then $M_v=\sum_\mu u_\mu c_\mu$ repairs just the designated place and

$$
G=\operatorname{Tr}_{K/\mathbb Q}\left(\xi U-\sum_{v\in\Sigma}M_v\right)
\in 2^q\mathbb Z^{D_X^t}.
$$

To bound the value of $M_v$ at infinity, [interpolate the coefficients](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6344-L6399) first in $b$ using the distinct roots over fixed $a$, then on the positive-measure set of base points. For $b^2=a\ne0$ the remainder $A(a)+bB(a)$ gives $A$ by averaging the two values and $B$ by dividing their difference by $2b$. A single sheet lacks that second equation. In general compact root separation controls the Vandermonde inverse. [Positive-measure interpolation](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6173-L6201) keeps the log multipliers at $O(Pt\log(Pt))$ with $(Pt)^{O(1)}$ terms. Each product costs at most $t(w-g)$. For fixed $B$ choose $C$ so the total error bound $2^{-QJ^C+Q\,\mathrm{poly}\,(1+t)^{O(1)}}$ is negligible. This finishes the same contradiction.

A single flattening can replace planar functionals in the [archimedean](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6073-L6115) and [finite](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6400-L6446) arguments if one cut already separates the two families. The plane becomes useful when different labels benefit from different routes.

## Where the strict saving comes from

The [circuit](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6448-L6518) keeps the endpoints of a matrix product and copies designated coordinates during computation. For a fixed string of outputs the circuit and target slices are

$$
\begin{aligned}
V_{\mathbf y}&=L_{\mathrm{out}}P_r(y_r)M_r\cdots P_1(y_1)M_1L_{\mathrm{in}},\\
X_{\mathbf y}e_{h,\mathbf x}&=\mathbf1_{\mathbf x=\mathbf y}e_{h,\mathbf x}.
\end{aligned}
$$

Summing slices loses the central information. A machine that always outputs one fixed string with identity matrix on that slice also sums to the identity.

The [two-phase lemma](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6519-L6592) measures dimensions in bits. The $N$-bit memory consists of controllers $C,D$, followers $E,F$ made of $m$ cyclic scalars in total, and auxiliary coordinates including the outputs and an optional slot $k$. Each read preserves the four labels and acts on the auxiliary space.

| Phase | Allowed dependence of the auxiliary matrix | Slot |
|---|---|---|
| A | $k,E+\mu(k,C),F+\nu(k,C,D)$ with fixed masks throughout A | Preserved |
| B | $C,E$ | May be mixed |

Set $s=J^\epsilon$ for fixed $\epsilon>0$. There are at most $s^5$ outputs, with payloads $b_A,b_B$, and endpoint size in $[N-s^{-60},N]$. Under the source's norm and polynomial dimension-log bounds, assume polynomially bounded prime factors of label cardinalities, each combined step a read plus relative rank at most $s^{-3000}$, and

$$
\begin{aligned}
n_{\mathrm{aux}}&\le N/s^2,\quad n_D\ge N/s,\quad n_F\le M n_D,\quad (1+m)\log J=o(n_D),\\
b_A&\ge n_E+n_F-cn_D,\qquad b_A+b_B\ge N-cn_D .
\end{aligned}
$$

For fixed $M\ge1$ and sufficiently small $c=c(M)>0$ the circuit admits a uniform bound $w-s^{-52}$.

### First-order savings against second-order penalties

Place the endpoints at $(0,0),(1,0)$ and output clusters near $a=1/3,b=2/3$ on $y=\eta(1-x)$, where $\eta^2=s^{-50}/N$. A path through $x$ has length

$$
\sqrt{x^2+\eta^2(1-x)^2}+(1-x)\sqrt{1+\eta^2}
=1+2\eta^2h(x)+O(\eta^4),\qquad h(x)=\frac{1-x}{4x}.
$$

The three-site value averages this with the unit chord. Thus [the target](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6666-L6693) costs $w=N+\eta^2(h_A b_A+h_B b_B)+o(\eta^2n_D)$ with $h_A=1/2,h_B=1/8$.

Route half of each label along the chord. The remaining halves visit the points where needed. Undo the translation of $F$ at $R=(b-\delta,\eta(b-\delta)/2)$ on the segment from the origin to the start of B. Undo that of $E$ at the start of B. These resets act as identities in the original basis. The [detours](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6593-L6665) are A then B for $E$, A then $R$ for $F$, $R$ then B for $C$, and $R$ alone for $D$. The auxiliary space visits all three.

Moving $R$ costs $F$ only $O(\eta^2\delta^2)$ per bit since length is stationary for an interior point on a straight segment. For $D$, write $x=b-\delta$. Its excess per bit is

$$
\frac{\sqrt{x^2+(\eta x/2)^2}+\sqrt{(1-x)^2+(\eta x/2)^2}-1}{2}
=\eta^2\left(\frac18-\frac{9\delta}{16}+O(\delta^2)\right)+O(\eta^4).
$$

The derivative of $x/[16(1-x)]$ at $2/3$ is $9/16$. Thus [the saving](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6694-L6741) relative to weighted wire length $L$ satisfies

$$
\begin{aligned}
(w-L)/\eta^2\ge{}&(h_A-h_B)(b_A-n_E-n_F)+h_B(b_A+b_B-N)\\
&+\tfrac9{16}\delta n_D-O(\delta^2(n_D+n_F))-O_\delta(n_{\mathrm{aux}})+o(n_D).
\end{aligned}
$$

The first line is at least $-h_Acn_D$. Choose $\delta$ small depending on $M$ and then $c$ small depending on $\delta$. The gain has order at least $\eta^2 n_D\ge s^{-51}$.

### How can half the digits serve a full read?

[In the unshifted construction](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6784-L6819), send $v$ along the chord. At step $\ell$ the detouring digit is $z=u+\ell v$. For a candidate next digit $z'$ let $j=z'-z$, $i=z-\ell j$. Apply the matrix for $(i,j)$ weighted by $t^{j^2}$. Change basis by

$$
S_\ell e_{u,v}=t^{-\gamma_\ell(z,v)}e_{z,v},\qquad \gamma_\ell(z,v)=-2vz+\ell v^2.
$$

In $S_{\ell+1}^{-1}A_tS_\ell$ the exponent becomes $j^2-2v(z'-z)+v^2=(j-v)^2$. Only $j=v$, hence $i=u$, survives as $t\to0$. The changes of basis telescope. This proves a degeneration bound. It gives no numerical stability guarantee for finite precision.

[With translations](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6838-L6938) write a scalar as $u+Uv$ and its translate as $u'+Uv'$. Let $r_0=u'-u$ and $d_1=v'-v$, with the low-digit carry determining which translated interval applies. Use $\gamma=-2v'z+\ell(v')^2+2vr_0$ and arrange $\ell=0$ at reset. Then $z=u+r_0$ and the exponent change is

$$
-2vu-\big(-2(v+d_1)z+2vr_0\big)=2d_1z.
$$

Cancel it by $t^{-2d_1z}$. Partition $v$ into $H$ buckets and send the bucket number on the detour. Each carry case has at most one ambiguous bucket. The exceptional fractions are at most $2/H$ at reset and $O((1+s^5)V/U)$ at reads for high digit range $V$. The prime-factor bound permits polynomially large $U/V,H$ at a total imbalance $O((m+2)\log J)=o(n_D)$. Small scalars travel entirely on the detour.

For exceptional input columns $\Pi$, write $D_t=S_{\mathrm{out}}^{-1}A_t S_{\mathrm{in}}$. [Add](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6820-L6837)

$$
S_{\mathrm{out}}\big(K+(A-D_t)\Pi\big)S_{\mathrm{in}}^{-1}
$$

with $K$ the original correction. This gives $D_t(1-\Pi)+A\Pi+K$ after decoding and costs rank at most $\operatorname{rank}K+\operatorname{rank}\Pi$. [Controller encoding](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6939-L6967) uses an independent parameter. Transforming the existing correction as one block keeps its rank from multiplying by the candidate count.

### Localize the sum before contracting

[Cut a vertical strip](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6742-L6783) of width $\tau=s^{-11}$ at each step, keeping boundary indices free. All wires together cost at least $N\tau$ in the strip. Place a factorization of a correction of rank at most $2^N s^{-2000}$ at the two trisection points. The middle third saves $2000\tau\log s/3$ and the vertical displacement costs $O(N\eta^2/\tau)$. This leaves at least $600\tau\log s$ saving. Boundary width $\Delta\le2\tau$ makes the surcharge for adding that correction at most

$$
\Delta\log(1+2^{-600\tau\log(s)/\Delta})=O(\tau s^{-300}).
$$

Over $O(s^5)$ strips this is $O(s^{-306})$, far below the geometric gain. Bounding each sum by its largest term plus $\Delta$ would lose the proof.

[The final certificate](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6968-L6986) shares variables across repeated read blocks, factors each correction through its rank and allows arbitrary endpoint matrices. All assignments preserve the restrictions. The degree is at most $2r+2$ for $r$ outputs and log coefficient mass is $O((r+1)(N+1))$. Neither degeneration parameter enters the certificate. The circuit supplies the spectral hypothesis of transfer. An arithmetic application must still supply the size, accuracy, and place weights.

---

[All chapters](../README.md#reading-order) · [← 13 · Code and basis formulas](formulas.md) · [15 · Periods and monodromy](periods.md) →
