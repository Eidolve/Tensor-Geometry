# Which extensions come from cycles?

An upper triangular action on $C\oplus B\oplus A$ has diagonal blocks $g_C,g_B,g_A$ and strict upper blocks $x(g),y(g),z(g)$ in positions $12,23,13$. Multiplication forces

$$
z(gh)=g_C z(h)+x(g)y(h)+z(g)h_A.
$$

All power traces omit these three blocks. Even after separately identifying the two adjacent extension classes one must still realize the mixed term. This is why the passage from [semisimple coefficients](cuspidal.md) to geometric origin requires new arguments.

## Three questions with different quantifiers

**Support on a fixed variety.** For smooth projective $X/K$, [XVI](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI/paper.tex#L225-L247) considers the discrete Selmer problem in degree $2m-1$ and twist $m$. For sufficiently large primes and all finite extensions $E/K$, support in codimension at least $m-1$ is available. Requiring at least $m$ selects the image of the indicated span of ordinary Abel–Jacobi classes on $X_E$. [The finite-precision construction](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI/paper.tex#L306-L314) works over a cyclotomic tower with a trivialization at one good fiber. Descent has to impose the local conditions again.

**Least degree if the supporting variety can vary.** Work with a nonsplit extension of the unit by a negative-weight coefficient $U$ in rational geometric realizations. Write $U'$ for the smallest subobject modulo which it splits. A pushout from a class in $\mathrm{CH}^b(Z,j)$ factors through a map from $H^{2b-j-1}(Z)(b)$ to $U$. Its image contains $U'$. For smooth $Z$ the source weights are at least $(2b-j-1)-2b=-j-1$. If the lowest weight of $U'$ is $-d$, then $j\ge d-1$. [XVI.A](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.A/paper.tex#L226-L237) attains the bound. For a class supported entirely in weight $-1$, adding a weight $-6$ summand on which it splits leaves the answer zero. Computing from the lowest weight of $U$ would give five. [Proposition 5.3](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.A/paper.tex#L1788-L1797) shows how much a semisimple quotient can miss.

**Which data realize an extension?** [XVI.B](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.B/paper.tex#L507-L517) detects a simultaneous tensor group from one coefficient prime. The [positive-twist result](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.B/paper.tex#L6531-L6555) compares extensions of the unit by the specified subquotients of relative homologies after extending scalars. [XVI.C](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.C/paper.tex#L233-L247) fixes $E\times E'$ over $\mathbb Q$ and obtains a surjection from $\mathrm{CH}^2(E\times E',1)\otimes\mathbb Q_\ell$ to the geometric cohomology group of $H^2(2)$. In the $H_1(E)\otimes H_1(E')$ part the weight is $-2$, consistent with the minimum $j=1$. Keeping that surface fixed is additional content.

## From one extension to many

[XVI.D](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVI.D/paper.tex#L213-L228) allows a geometric representation of $G_{\mathbb Q}$ over a finite extension of $\mathbb Q_\ell$ whose simple factors are Tate twists of elliptic homologies over $\mathbb Q$. The result realizes a subquotient **after** extending scalars. This distinction permits choices of extension coordinates over the local field. The mixed block above explains why iterating a statement about two factors without controlling the intervening relations would fail.

[XVII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVII/paper.tex#L211-L222) goes back to the simple factors. Over a number field an irreducible geometric representation with the specified Hodge–Tate weights $\{0,1\}$ comes from a summand of the rational Tate module of a simple abelian variety, unique up to isogeny over that field. The [general-weight statement](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XVII/paper.tex#L340-L346) instead examines tensor generation via cocharacters. The hypotheses on the factors in XVI.D and those on a single representation in XVII should be kept separate.

---

[All chapters](../README.md#reading-order) · [← 36 · Recovering a point from a zero](point-forms.md) · [38 · Trace identities and transfer →](packets.md)
