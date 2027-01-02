# How many weighted labels have to survive?

**Repository derivation** · [Overview](README.md)

Consider a source that gives every site the same index, with unequal amplitudes. Can **off-diagonal** correlations lower the approximation error under a bound on logarithmic spectral values? This question joins the [correlation theorem](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2389) of the earlier arithmetic paper to the [local functionals](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1948-L1993) of the arithmetic tensor curve. The calculation below is a consequence derived for this guide. It uses no assertion about zeros of Euler products.

Put one leg at each of $s\ge 2$ distinct Euclidean sites $S$, with width $w>0$. Use natural logarithms throughout. Write

$$
Y=\sum_{i=1}^r c_i e_i^{\otimes s},\qquad c_i\ne 0,\qquad
\phi_H(D)=\exp(H(D)/w).
$$

For the zero tensor put $\phi_H(0)=0$. The constraint is $\phi_H(D)\le R$. On a full diagonal with exactly $R$ nonzero entries, each ordinary system gives $\phi_H(D)=R$ by local rescaling and direct-sum additivity. We allow **arbitrary** approximants $D$ of the same format. A rank bound of $R$ implies this spectral bound. The argument below requires only the spectral bound.

| Place | Which functionals are constrained? | Exact optimum |
|---|---|---|
| Real or complex | All ordinary systems on the whole Euclidean flat over the given scalar field, under the modular-flat hypothesis | For an integer bound $0\le R\le r$, minimum squared Frobenius error is the sum of the $r-R$ smallest squared amplitudes. |
| A finite place of a number field | Any **one** ordinary extension of an admissible functional on rational tensors as in I | For maximum error at most $t\ge 0$, the minimum of $\phi_H(D)$ equals the number of amplitudes with absolute value strictly greater than $t$. |

The difference in the middle column is essential. The first proof does not give the real or complex conclusion for an individually prescribed functional.

## Real or complex coefficients

Assume $r\ge2$ and $0\le R\le r$ is an integer. The one-label case follows by extracting a nonzero entry. Split $D$ into slices $D_i$ at the first site and write $u_i=e_i^{\otimes(s-1)}$. Put

$$
b_i=\frac{|\langle D_i,u_i\rangle|^2}{\|D_i\|^2}
$$

with zero assigned to a zero slice. Each $b_i$ lies in $[0,1]$. Projection of $c_i u_i$ onto the line spanned by $D_i$ gives

$$
\|D-Y\|_F^2\ge\sum_i |c_i|^2(1-b_i).
$$

The key step is to bound **the sum** of the retained fractions by $R$. Rescale slice $i$ by a scalar $z_i$. This is one local diagonal map, hence $H(D')\le H(D)$ for the resulting tensor $D'$ and every ordinary $H$. The target in the next comparison is the *unweighted* label $I_r$. Optimizing its squared cosine by Cauchy–Schwarz gives

$$
\sup_z \frac{|\sum_i z_i D_{i,\ldots,i}|^2}
 {r\sum_i |z_i|^2\|D_i\|^2}
 =\frac1r\sum_i b_i .
$$

Take $z_i=\overline{D_{i,\ldots,i}}/\|D_i\|^2$ on nonzero slices. If all the numerators vanish, the desired bound is immediate. Otherwise the [correlation argument](../notes/correlation.md) applied to this single choice gives

$$
\sum_i b_i=r\gamma^2\le \sup_H\phi_H(D')\le\sup_H\phi_H(D)\le R .
$$

Here the two factors of $w$ cancel because the shared label uses all sites. Sort $|c_i|$ in descending order. To maximize $\sum_i |c_i|^2 b_i$, move any available mass toward earlier indices until the first $R$ positions are full. The resulting lower bound on error is attained by keeping precisely these $R$ diagonal entries. With a strict gap at the boundary the minimizing tensor is unique, since equality also requires equality in each slice projection. For a noninteger bound the fractional optimization still gives a lower bound.

This argument bounds the spectral value of the *approximant*. A flattening proof with a rank constraint on that matrix would establish a different statement.

## Finite places

Fix a place $v$ above $p$ and a local sample in [I, Theorem 3.1](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1948-L1993) over this place. The prescribed prolongation probabilities give positive mass to the chosen restriction on the number field. Work in a Euclidean apartment. For the moment suppose $Z=I_N+E$ with $\|E\|_v<1$. We claim $\phi_H(Z)\ge N$.

Put $\psi_\lambda(A)=\exp(P_\lambda(A)/w)$. Full direct sum followed by addition at every site uses integral maps. Hence $\psi_\lambda$ is subadditive. Scalar normalization gives $\psi_\lambda(I_N)=N$. Since $\|Z\|_v=1$, local domination implies

$$
 N\le\psi_\lambda(Z)+\psi_\lambda(-E)
   \le \phi_H(Z)+\phi_H(E)\|E\|_v^{\lambda/w}.
$$

Hold the two tensors fixed and let $\lambda$ grow. The last term vanishes. A separate geometric functional depending on the scale would not justify this conclusion. The same proof works for a product of independent unweighted labels on subsets of sites, since its local and ordinary values agree by multiplicativity, with the width of each subset in its own factor.

Now let $\|D-Y\|_v\le t$. Project every leg onto $J=\{i:|c_i|_v>t\}$. When $J$ is nonempty divide slice $i$ by $c_i$ on the first leg. **Use the ordinary functional** for this restriction, as division can fail to be integral. The new tensor differs from $I_{|J|}$ by entries of absolute value strictly less than one. The preceding argument gives $\phi_H(D)\ge |J|$. Keeping just $J$ attains the bound, also when $J$ is empty.

The conclusion survives independent changes of basis preserving the norm at each site, unitary or orthogonal at infinity and integral with integral inverse at a finite place. General invertible changes preserve ordinary values but can change approximation error.

## One rational tensor and two incompatible minimizers

Take $Y=e_1^{\otimes s}+p e_2^{\otimes s}$ and require $\phi_H(D)\le1$. The real minimum error is $1$, attained only by the second summand. To achieve $p$-adic error at most $p^{-1}$ one must reproduce the first summand modulo $p$. There is no common minimizer at the real endpoint.

Over $\mathbb Q$ set $u=1/(1+pm)$ for a positive integer $m$. Then

$$
D_m=(u e_1+p(1-u)e_2)\otimes (u e_1+(1-u)e_2)^{\otimes(s-1)} .
$$

This simple tensor has $\phi_H(D)=1$ at every place. As $u\equiv1\bmod p$, the finite constraint holds for every $m$. As $m$ grows the real error tends to one. With **integer** entries the constrained minimum jumps to $p$. Indeed all entries of the difference are multiples of $p$. A norm smaller than $p$ would force exact equality, which costs two. Keeping just the first term gives error $p$. This is where allowing denominators changes the answer in [Chapter 33](matrix-precision.md).

## Fixing the exponential saving

Group all copies at each site. For $Y^{\otimes k}$ the coefficients are products indexed by words of length $k$. Both finite results apply without changing $s$. This also answers the matrix question in Chapter 33 for a **specified** rank exponent, using singular values or local Smith sizes in place of the $|c_i|$.

Take $r>1$, $0\le R<\log r$ and an integer bound $\lfloor e^{kR}\rfloor$. Let $a_v(R)$ denote the limit of minus the log of the minimum **relative** error divided by $k$. At infinity put $p_i=|c_i|^2/\sum_j|c_j|^2$. At a finite place put $d_i=\log(\max_j|c_j|_v/|c_i|_v)$. For probability vectors $q$, let $H(q)$ be Shannon entropy in nats and $D(q\|p)$ relative entropy. Then

$$
 a_\infty(R)=\frac12\min_{H(q)\ge R} D(q\|p),\qquad
 a_v(R)=\min_{H(q)\ge R}\sum_i q_i d_i.
$$

A type $q$ has between $(k+1)^{-r}e^{kH(q)}$ and $e^{kH(q)}$ words, by the multinomial bounds. There are at most $(k+1)^r$ types. Keep every type with $H(q)\le R-\epsilon$. This fits for large $k$. The omitted mass at infinity is bounded above by the number of types times the largest omitted type mass, whose exponential order is $e^{-kD(q\|p)}$. The finite error is the largest omitted word size relative to the largest word overall, namely $e^{-k\sum q_i d_i}$ for its type. These constructions bound the achievable exponents from below, with the factor one half coming from squared error.

Conversely for any $q$ of entropy strictly above $R$, approximate $q$ by types. An exponentially small fraction of such a type fits. The proven optimal truncations must leave almost all of it. This bounds the exponents from above. Continuity gives the closed constraint by mixing with the uniform vector, since $R<\log r$. As $R$ increases to $\log r$ only the uniform vector remains in the limit, recovering the local suprema in Chapter 33. At $R=\log r$ the full tensor fits exactly.

The real variational expression is the fixed-length source coding exponent in [Hayashi, Theorem 2, equation (4)](https://arxiv.org/pdf/quant-ph/0202002), divided by two. The additional step here is proving that the same selection of words remains optimal under the stated spectral bounds, even for off-diagonal approximants.

## Compute on powers without expanding a tensor

[weighted_labels.py](../compute/weighted_labels.py) groups equal squared coefficients with multiplicity for the real calculation. At a finite prime it uses the valuation recurrence from [matrix_precision.py](../compute/matrix_precision.py). For weights $(1,5)$ there are only $k+1$ distinct squared products. Many distinct input weights can make the real calculation much larger.

```sh
python3 compute/weighted_labels.py '[1,5]' --copies 64 --local 5 16
```

The finite minimum is $R=\sum_{j=0}^{15}\binom{64}{j}$. For this **same bound** the optimal real truncation keeps words with at least 49 copies of the second letter. The finite truncation keeps those with at most 15. The supports are disjoint. These formulas apply at any number of distinct sites under the hypotheses above.

---

[All chapters](../README.md#reading-order) · [← 33 · Rank and simultaneous accuracy](matrix-precision.md) · [D4 · Bounded denominators and mode ranks](denominators.md) →
