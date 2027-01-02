# What changes when coefficients are reduced?

For the two-term integral complex $\mathbb Z\xrightarrow{p}\mathbb Z$, tensoring by $\mathbb Q$ makes the differential invertible. Reducing the complex modulo $p$ makes it zero. In the latter case both degrees have a class. Taking cohomology first and tensoring the groups with $\mathbb F_p$ recovers only the cokernel. The other class is the contribution of $\operatorname{Tor}_1$. This is why the integral branch keeps the maps, including the boundary and changes of level.

## Local information and global gluing

[XXV](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXV/paper.tex#L265-L289) compares smooth $p$-power torsion representations of a marked inner form using a derived transform. On a completed residual profile a coherent sheaf together with its endomorphism order retains the integral packet. The [lifting result](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXV/paper.tex#L414-L428) records the obstruction from torsion in ordinary fibers. An isomorphism after inverting $p$ would remove precisely this information.

[XXVI](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVI/paper.tex#L290276-L290303) supplies the global diagram for general linear groups. One takes local transforms, dualizes in the prescribed convention, pulls back to the global parameter space and pairs them there. The comparison retains ordinary and compactly supported cochains, the map between them and the Hecke action. The [rank-one case](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVI/paper.tex#L319-L335) already shows why signs matter. An inconsistent real sign kills the spaces even if the finite data look compatible.

For a number field of signature $(r_1,r_2)$ the relevant lowest degree in the [balanced, absolutely irreducible residual setting](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVI/paper.tex#L5835-L5876) is

$$
a_n=r_1\left\lfloor n^2/4\right\rfloor+r_2\binom n2 .
$$

At $n=3$ this gives two over $\mathbb Q$ and three over an imaginary quadratic field. Every joint eigencharacter of a commuting family appearing higher already appears at the specified first degree under the theorem's conditions. Equality of the sets of eigencharacters would not imply equal multiplicities, or imply that there are no higher classes.

## Ordering a pair of roots

In [XXVII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVII/paper.tex#L742-L776) the group at $p$ acts on a completed space. Ordering local eigenvalues can distinguish two refinements of a single global system. At $2$ the polynomial for Ramanujan's $\Delta$ is

$$
 X^2+24X+2^{11}.
$$

The lower Newton polygon through $(0,11),(1,3),(2,0)$ has slopes $-8,-3$. Thus the two root valuations are $8,3$. Neither is one of the filtration jumps $0,11$. If $A,B$ are the roots, $U_2(\Delta-B\Delta(2z))=A(\Delta-B\Delta(2z))$ follows by substituting $A+B=-24$, $AB=2^{11}$ into the oldspace action. Exchanging them gives the other eigenline. Both forms share the eigenvalues away from $2$.

An ordering can define a triangulation even when neither line is a Galois subrepresentation. For [branch dimensions](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVII/paper.tex#L8024-L8041), counting equations gives one direction. A joint genericity statement for restriction maps, related to [XXIX](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex#L57896-L57910), supplies the opposite one in the odd geometric case. The [classical cuspidal specialization](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVII/paper.tex#L9669-L9685) includes the scalar-unit convention of the eigenvariety.

## Shimura towers

[XXVIII, Theorem 9.3](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXVIII/paper.tex#L4396-L4421) expresses the shifted and twisted compactly supported complex modulo $p$ as a derived pairing on the parameter stack. In the paper's notation this has the form

$$
 R\Gamma_c(Y_J,k)[m](m)\simeq
 R\operatorname{Hom}_X(\Psi P_J,V\otimes\mathcal L),\qquad m=\dim Y_J .
$$

Here $P_J$ records the level, and a finite-order line accounts for the twist in the comparison. Varying level on the left must be matched by the maps between the tests on the right. The theorem concerns a diagram. Equality of alternating trace sums alone would permit simultaneous extra classes in consecutive degrees, as the opening complex illustrates.

---

[All chapters](../README.md#reading-order) · [← 38 · Trace identities and transfer](packets.md) · [40 · Changing the prescribed functional](comparison-curves.md) →
