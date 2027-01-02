# How to use a theorem

A result that bounds an exponent, a statement that identifies a functional and a recipe for constructing an algorithm answer different questions. Begin with the object you actually control. Each locator opens an exact block of the original manuscript. Use the same name in the reader to follow its references.

For a machine-readable path with the passage and hypothesis at each step, use [the proof graph](clients/README.md). A shortest path shows how one ingredient reaches a result. Other assumptions enter along the way.

## 1. A proposed local conversion

For $Y$ to yield $X$, every compatible functional must give $H(X)\le H(Y)$. One strict reverse inequality therefore disproves the conversion, including on every tensor power. Proving feasibility requires different quantifiers.

| Operation | Source | What this permits |
|---|---|---|
| Compare with strict slack at all points | [euclidean@20](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L172-L176) | For nonzero tensors, a single integer $K$ gives $X^{\otimes m}\preceq K Y^{\otimes m}$ for **every** $m\ge1$. The $K$ copies are a direct sum. The lemma does not assert $K=1$. |
| Add another site | [euclidean@26](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L289-L312) | Insert a site splitting one distance as prescribed. For a weighted star the minimizing site can depend on the entire width profile. |
| Move the sites together | [euclidean@35](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L502-L512) | Bound the value of an intermediate placement by interpolating the endpoint values. The interpolation parameter must be synchronized. |
| Compute a common-label value | [euclidean@65](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L166) | Replace the diagonal by its mean width on a Euclidean flat. A product of independent shared letters can then be evaluated term by term. |

**Check the converse.** On three Euclidean sites the entire family of these tests gives the same value to the matrix tensor and the matched diagonal. In [the matrix problem](notes/matrix.md) one needs a different space of simultaneous extensions. [matrix@88](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/boundary.tex#L15-L32) supplies a bound and a way of propagating contact. Attaining the required value is an additional step.

## 2. Existence and uniqueness have different proofs

There are two ways a geometric argument could break. The desired space might fail to exist. Alternatively its distances might allow several values even for the same common symbol.

| Part of the argument | Where to enter | Question to answer there |
|---|---|---|
| Rigidity on an existing space | [euclidean@42](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L21-L38) · [euclidean@51](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L176-L179) · [euclidean@62](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L47-L58) | How does one tensor with two cuts of small weight constrain distances? Which extra property belongs specifically to a shared label? |
| Assume a largest dimension | [euclidean@88](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L77-L82) · [euclidean@90](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L186-L202) | Which two resources follow from excluding a cube? Track routing cost and information from a long probe separately. |
| Combine the savings | [euclidean@105](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L14-L23) · [euclidean@145](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L314-L340) · [euclidean@160](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L16-L31) | Can the approximate device be used the required number of times while retaining a strict saving? |
| Return to the original sites | [euclidean@167](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/descent.tex#L11-L21) · [euclidean@7](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L174-L177) | Why can the simulated map be compared to an identity on exactly the original external legs? |
| Select an invariant system | [euclidean@70](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L12-L20) | An isometry-invariant choice exists. This does not determine the value of every tensor uniquely. |

[Follow both branches of the contradiction](notes/flat-existence.md).

## 3. The target is approximate or the coefficients are noisy

**First choose the metric of the error.** Rank on a cut, a full tensor norm, divisibility and normalized overlap give different statements. The operator in the recovery proof is selected by the symmetry of the target.

| Available information | Where to enter | Necessary extra structure |
|---|---|---|
| Norm plus a congruence on one bipartition | [arithmetic@11](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L457-L473) | An identity block after grouping equal indices. This calculation can be done before constructing a modular flat. |
| Norm plus divisibility on all entries | [arithmetic@50](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1279-L1281) · [arithmetic@70](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2064) | One modular flat, a grid for the approximant, a product of copied labels, and a positive weight left after charging both errors. |
| A nonzero coefficient angle | [arithmetic@78](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2389) · [arithmetic@79](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2393-L2418) | Random local symmetries must keep the target and eliminate all orthogonal coefficients in expectation. The second locator is the proof. |
| A finite abelian code or a scored exterior construction | [arithmetic@196](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7023-L7039) · [arithmetic@217](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7462-L7477) | Read the input to the two explicit formulas before replacing the object by a generic rank bound. |

The key change of order is to bound the approximant from above **for all ordinary functionals** before comparing to a target cost. [Work the twelve-terminal calculation](derivations/two-error-example.md) or [pass to population risk](derivations/learning.md).

## 4. Information at different places

A loss in one completion alone is easy to create by rescaling. For an arithmetic contradiction it must survive all the changes of scale needed to return to the common ground field.

| Mathematical transition | Where to enter | What must survive |
|---|---|---|
| Local saving to rational contradiction | [arithmetic@159](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5931-L5956) · [arithmetic@171](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6207-L6240) | The denominator loss, norm error and divisibility of the correction must fit simultaneously. Select the theorem for the relevant place. |
| Several measurements on one tensor | [simultaneous@6](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L239) · [simultaneous@24](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L998-L1012) | Replacing a single comparison by several individually optimized comparisons could change the witness. |
| From tensors to periods | [adelic@5](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L414) · [adelic@154](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L7229-L7260) · [monodromy@76](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3210-L3223) | Track the arithmetic object transported, the linear relations on its rows and the orbit on which they must persist. |
| From primes to heights | [absolute@13](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L844-L853) · [abc@2](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L128-L137) · [vojta@217](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5952-L5964) | A prime appearing once in a truncated counting function can have a large local multiplicity. The cost estimate has to account for that difference. |

[Calculate an exterior coordinate](derivations/period-example.md) or [compare the two height arguments](notes/heights.md). The rows identify places to enter the proofs. They do not assert that all entries in one row are logical consequences of the preceding row.

## 5. A computational saving

Compare two transformations on the **same input format and in the same cost model**. A saving on a subsequence can be a valid result without giving a uniform procedure for arbitrary lengths.

| Desired output | Where to enter | Distinction that matters |
|---|---|---|
| A square or rectangular arithmetic exponent | [upper@2](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L45-L49) · [matrix@2](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex#L12-L15) · [Lean result](notes/rectangles.md) | An upper construction, a lower bound and the later exact shape formula have different roles. |
| An exact Fourier circuit | [finite-win@4](https://github.com/openai/math/blob/main/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/01-introduction.tex#L46-L54) · [dft@4](https://github.com/openai/math/blob/main/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/introduction.tex#L85-L91) · [fourier@2](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/intro.tex#L25-L36) | An isolated saving, a uniform construction and an exponent describe three stages. |
| An integer product on tapes | [tapes@2](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/intro.tex#L16-L20) · [tapes@3](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/intro.tex#L29-L34) | The upper construction is unconditional. The deterministic worst-case lower bound assumes variable-count Weak ETH and exact multiplication. |
| A circuit separation | [hierarchy@2](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/intro.tex#L40-L63) · [permanent@2](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/intro.tex#L22-L32) | Inspect the field, witness variables, the use of limits and which polynomial is being computed. |

[Original papers by question](PAPERS.md) · [Chapter order](README.md#reading-order) · [Source map commands](data/README.md)

## 6. The constant in a leading germ

[Chapter 27](notes/synthetic.md) starts from the tensor calculation. [Chapter 29](notes/leading-term.md) works backwards from the coefficient. In the [reader](README.md#read-offline) select **Geometry → BSD**, **Residue proof** or **Milne → Sato–Tate** to follow individual steps. Start from the two proof blocks in VII to keep the hypotheses of each argument separate.

| Operation | Source | What this permits |
|---|---|---|
| Convexity before homogeneity | [sac-i@890](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L31230-L31273) | Use homogeneous upper and lower pressure bounds on a Euclidean page. |
| Transport to finite coefficients | [sac-i@1018](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L36212-L36230) | Normalize the joint grid estimate on one rectangle. |
| Compact comparison | [sac-ii@464](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L13663-L13671) | Take the cohomological degree strictly below the number of active axes for direct equality. |
| A marked finite volume | [sac-iii@988](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex#L36698-L36719) | Keep the integral index in the negative Lie line. |
| Relative normalization | [number-bsd@6](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L314-L419) | Eliminate the geometric isogeny discrepancy and continue from the positive ray. |
| Normalization by zeta residue | [number-bsd@10](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L434-L507) | Remove one split torus for each free point. This path uses the harmonicity theorem of V without its elliptic calibration. |
| The sign | [number-bsd@12](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L527-L534) | Choose the positive branch by summing the Euler logarithm. |
| An individual character | [twists@97](https://github.com/openai/math/blob/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/build/main.tex#L2630-L2640) | Separate each order by following a projector on the point space and in the local polynomials. |

For the two routes, the [source table](data/cohomology.tsv) gives the line of application in addition to the two endpoints. [Chapter 30](notes/frobenius.md) separates the smooth trace input from the stronger Sato–Tate theorem. [Chapter 31](notes/twists.md) gives the limit of a calculation using only intermediate fields.

## 7. One functional and many places

A functional can be chosen before the number field and the local measurements. This changes the order of the quantifiers in an existence proof. It is central to [the new construction](notes/prices.md). The [proof uses](data/curve.tsv) include the following routes.

| What has to be shown | Decisive input | What still has to be supplied |
|---|---|---|
| An admissible functional exists | [I, §2](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1206-L1206) specializes an earlier product formula, then rescales until a factor of $2^a$ costs exactly $1/3$. | For an arbitrary prescribed functional the [dyadic condition](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1149-L1160) has to hold. Congruence invariance alone is insufficient. |
| The quadratic cost counts forms | [I, integrality](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L17950-L17962) gets integer multiplicities from copy ranks. [II](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/II/paper.tex#L17659-L17672) supplies attainment. | The [determinant](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L810-L823) fixes a normalization. To use it on an automorphic representation one still has to identify a coefficient with matching local factors. |
| The same function satisfies all the Hecke equations | Independent modifications in [VII.A](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.A/paper.tex#L298-L344) and controlled specialization in [VII.B](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.B/paper.tex#L262-L328) address different steps in [VII](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L884-L894). | The recognized coefficient has to match even at places that the initial trace calculation groups together. |
| A numerical volume equals a determinant | [XV](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.tex#L1335-L1358) brings the two calculations together using the earlier [BSD result](notes/leading-term.md). | Reading the equality backwards as another proof of that input would be circular. [Point forms](notes/point-forms.md) explain the additional geometric information. |

```sh
node clients/atlas.mts euclidean@35 atc-i@thm:main
node clients/atlas.mts atc-i@level:kernel atc-vii@thm:cusps
node clients/atlas.mts number-bsd@2 atc-xv@thm:volume
```

Now change the question. Which outputs survive a change of functional? [X](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/X/paper.tex#L197-L210) compares groups, [XV](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.tex#L1366-L1382) compares stationary point forms and [XXIX](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex#L76372-L76395) characterizes exact agreement of a stronger comparison by growth conditions. Each asks for more than a shared list of zeros. See [Chapter 40](notes/comparison-curves.md).
