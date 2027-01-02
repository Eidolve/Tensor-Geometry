# Tensor Geometry

A guide to the asymptotic spectrum of tensors, Euclidean geometry and arithmetic comparisons, maintained by [Shuxing Yang](https://github.com/Eidolve). The [notation guide](notes/notation.md) connects the formulas to the original terminology in English and Chinese.

| Collection | What it contains | First question |
|---|---|---|
| [Manuscripts](PAPERS.md) · [Proofs](PROOFS.md) · [Lean](formal/README.md) | Original statements, hypotheses and the passages where they are used | [How does a local restriction define a geometry?](notes/spectrum.md) |
| [Literature comparisons](#literature-comparisons) | Results from separate works, compared under explicit assumptions | [What changes with the coefficient field?](references/multiplication.md) |
| [Repository derivations](derivations/README.md) | Calculations and proofs developed here, with their inputs stated | [Which directions must survive approximation?](derivations/weighted-labels.md) |
| [Open research questions](research/README.md) | Proposed problems and the first mathematical distinction to resolve | [Does one real functional suffice?](research/one-functional.md) |

[Offline reader](web/Tensor-Geometry-Reader.html) · [SQLite](data/research.sqlite) · [Code and queries](clients/README.md) · [Published main edition](https://eidolve.github.io/Tensor-Geometry/)

## The mathematical distinction

For fixed parties a spectral point $F$ is multiplicative under tensor product, additive on full direct sums, normalized, and monotone under local linear maps. Its logarithm converts products into sums. Compatibility when new sites are inserted imposes further conditions. Even two configurations with identical pairwise distances can impose different restrictions.

Place three sites at distance two from each other. A common index of size $r$ can produce three independent pairwise indices of size $q$ only if their logarithmic spectral values are in the required order. In the base-two convention the three pairwise contributions sum to $6\log_2 q$.

| Extension of the same three sites | Value for one shared bit | Bound on $r$ |
|---|---:|---:|
| [Euclidean plane](notes/rigidity.md) | Half the perimeter, $3$ | $r\ge q^2$ |
| [Homogeneous tripod at equality](notes/matrix.md) | Sum of unit arms less their parallel sum, $8/3$ | $r\ge q^{9/4}$ |

The distinction between the two domains is explained in [the comparison with spectral semidiversities](references/spectrum-literature.md). The arithmetic construction also specifies how one functional behaves upon reduction at a prime.

## How the arguments connect

The arrows below describe selected uses within the manuscripts. [Individual passages](data/README.md) give the hypotheses. An arrow alone does not supply all inputs to a proof.

```mermaid
flowchart TD
  A["Restriction and direct sum"] --> B["Spectral comparison"]
  B --> C["Joint convexity"]
  B --> D["Existence of Euclidean flats"]
  C --> E["Gaussian width on a flat"]
  D --> E
  E --> F["Circuit bounds"]
  E --> G["Two-error comparison"]
  H["Modular flats"] --> G
  G --> I["Correlation with shared labels"]
  G --> J["Adelic comparison"]
  J --> K["Periods and heights"]
```

The curve construction uses additional arithmetic input. The last equality of volumes in Paper XV invokes the earlier numerical BSD formula. This dependence matters when counting independent arguments.

```mermaid
flowchart TD
  A["Earlier arithmetic product formula"] --> B["Existence of admissible systems"]
  B --> C["A prescribed admissible functional"]
  D["Euclidean projection and congruence"] --> E["Extension and local laws"]
  C --> E
  E --> F["Sections on a marked curve"]
  F --> G["Energy and multiplicities"]
  G --> H["Harmonic time and completed divisors"]
  I["Local actions and Hecke equations"] --> J["Automorphic applications"]
  H --> J
  H --> K["Regularized determinant"]
  K --> L["Volume comparison in XV"]
  M["Earlier numerical BSD formula"] --> L
```

## Reading order

The original chapter numbers remain useful locators. The order below separates source expositions, cross-paper comparisons and deductions. Claims in the source guide are attributed to the linked manuscripts. For verification status start with [OpenAI's release notes](https://github.com/openai/math) and the [scope of the formal statements](formal/README.md).

### Source guide · Notation and comparison

[00 · Definitions and normalizations](notes/notation.md) · [01 · One common bit](notes/one-bit.md) · [02 · Strassen comparison](notes/spectrum.md) · [03 · Euclidean rigidity](notes/rigidity.md) · [04 · Existence in every dimension](notes/flat-existence.md)

### Source guide · Computation

[05 · Six earlier algorithms](notes/precursors.md) · [06 · The matrix exponent](notes/matrix.md) · [07 · Rectangular shapes](notes/rectangles.md) · [08 · Circuits and set systems](notes/circuits.md) · [42 · Depth-five circuits](notes/depth-five.md) · [09 · Fourier transforms and tapes](notes/fourier.md)

### Source guide · Arithmetic and approximation

[10 · Two kinds of error](notes/arithmetic.md) · [11 · Modular flats](notes/modular-flats.md) · [13 · Code and basis formulas](notes/formulas.md) · [14 · Transfer across places](notes/transfer.md) · [15 · Periods and monodromy](notes/periods.md) · [17 · Heights and integral points](notes/heights.md) · [18 · Zeros, ranks and cycles](notes/arithmetic-applications.md) · [19 · Correlation with shared labels](notes/correlation.md)

### Source guide · Related proofs

[22 · From an area law to a PEPS](notes/peps.md) · [23 · Packing and circuit bounds](notes/compression.md) · [24 · Earlier arithmetic bounds](notes/precursor-bounds.md) · [25 · What citations imply](notes/context.md)

### Source guide · Cohomology and BSD

[27 · Arithmetic sections](notes/synthetic.md) · [28 · Localization and volume](notes/comparison.md) · [29 · The leading coefficient](notes/leading-term.md) · [30 · Frobenius traces](notes/frobenius.md) · [31 · Artin twists](notes/twists.md)

### Source guide · The arithmetic tensor curve

[32 · One functional across all places](notes/prices.md) · [34 · From sections to zeros](notes/returns.md) · [35 · A common Hecke eigenfunction](notes/cuspidal.md) · [36 · Recovering a point from a zero](notes/point-forms.md) · [37 · Which extensions come from cycles?](notes/cycles.md) · [38 · Trace identities and transfer](notes/packets.md) · [39 · What survives reduction?](notes/integral.md) · [40 · Changing the prescribed functional](notes/comparison-curves.md)

## Literature comparisons

[L1 · Spectral points and subset geometry](references/spectrum-literature.md) · [L2 · Matrix multiplication identities](references/multiplication.md)

## Repository derivations

[Derivations and assumptions](derivations/README.md) · [Numerical calculations](compute/README.md)

### Derivations · Geometry and approximation

[D1 · A bound from Gaussian partitions](derivations/width-bound.md) · [D2 · The tripod optimization](derivations/tripod-optimization.md) · [12 · A twelve-terminal example](derivations/two-error-example.md) · [16 · An elliptic period matrix](derivations/period-example.md) · [D3 · Sums of networks](derivations/branch-sums.md) · [20 · Two-stream learning and fidelity](derivations/learning.md) · [21 · Cuts and mixtures](derivations/cuts.md) · [26 · Two pairings and a missing third](derivations/pairings.md)

### Derivations · Local accuracy

[33 · Rank and simultaneous accuracy](derivations/matrix-precision.md) · [41 · Shared labels of unequal weight](derivations/weighted-labels.md) · [D4 · Bounded denominators and mode ranks](derivations/denominators.md) · [D5 · One omitted direction](derivations/retained-block.md) · [D6 · Two omitted directions](derivations/two-directions.md)

## Research questions

The [research map](research/README.md) distinguishes proposed questions from statements with proofs. It is separate from the manuscript index.

## Work with an argument

For example, the correlation theorem uses a random projection. Its proof also invokes an arithmetic estimate. The following commands jump to the statement, show the proof's outgoing references, and locate the use of adelic comparison in the abc paper.

```sh
python3 atlas.py show atc-i@theorem:2.2
python3 atlas.py cite atc-i@thm:price --from atc-vii --lines
node clients/atlas.mts atc-i@level:kernel atc-vii@thm:cusps
python3 atlas.py show arithmetic@modular:thm:hyperedge
python3 atlas.py show arithmetic@79
python3 atlas.py cite adelic --from abc --lines
node clients/atlas.mts arithmetic@thm:code-cut monodromy@thm:period-orbit
```

With a local copy of the manuscripts, [full-text retrieval](clients/README.md#full-text-retrieval-from-original-tex) joins paragraph matches to their enclosing theorems. The Node command follows documented proof uses from a code bound to a period orbit. [TypeScript and SQL](clients/README.md) expose the same locations as the reader. [Search and local source access](data/README.md) use Python 3.10 or later and the standard library. The [two calculations](examples/README.md) reproduce a finite enumeration and evaluate a dimension-free expression for squared overlap.

A worked example follows [joint convexity](notes/synthetic.md#where-the-old-tensor-geometry-is-used) into the [Birch and Swinnerton-Dyer formula](notes/leading-term.md). [Open the 15 steps in the reader](https://eidolve.github.io/Tensor-Geometry/#proof/euclidean@35/number-bsd@2) or run the query below. Each step records a use, its hypotheses and the passage where it occurs. The two proofs draw on [different inputs](clients/README.md#which-proof-of-bsd-uses-the-elliptic-leading-coefficient).

[![Terminal output showing the first and last uses on the path from joint convexity to the BSD formula](clients/proof-query.png)](clients/README.md#which-proof-of-bsd-uses-the-elliptic-leading-coefficient)

## Read offline

Download [Tensor-Geometry-Reader.html](web/Tensor-Geometry-Reader.html) and open it in a browser with native MathML support. It contains the chapters, diagrams, source maps, paper catalogue and Lean guide. To rebuild it from the Markdown and data files, run the [builder](tools/reader.py) with Python 3.10+, Pandoc and Graphviz installed.

```sh
python3 tools/reader.py
```

Choose **Proof paths** to follow an argument step by step. Search for **arithmetic@79** to walk from the projection proof to the estimate on two errors. Select **Papers** to follow references in both directions. Chapter 33 varies the required 5-adic precision and computes the two ranks exactly. Chapter 31 lets you vary the four orders while keeping their sum fixed. Choose **Interactive calculations** to vary the contracted dimension in the rectangular formula. The online edition follows the published branch and can differ from this file. The reader runs locally. Links to the original manuscripts and Lean source require a connection.

## Scope and attribution

The [catalogue](data/catalog.json) indexes 821 titles in 386 families from the [December 31 OpenAI collection](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/CONTENTS.md). The 103 source maps cover 27 families, including the 39 manuscripts on the arithmetic tensor curve. The remaining 718 records provide titles and links. The [paper index](PAPERS.md) explains how the guide selects from the 55 manuscripts in the December 31 release.

The maps locate **71,099 blocks**, including **16,461 proofs** and **276 figures**. The [proof graph](data/README.md) describes 428 particular uses of results, 109 of them across manuscripts. The 23,370 citation occurrences are searchable separately. Within family 389, 8,135 of those occurrences identify 9,201 individual statement references by kind and printed number.

OpenAI describes the [source collection](https://github.com/openai/math) as research material at different stages of verification. Some results lack formal proofs. This guide reports the manuscripts’ claims under their stated assumptions. Following a proof path or locating a formal target does not independently establish all its inputs.

This is an independent guide. Its mathematical source material comes from OpenAI's original manuscripts, formalization files and accompanying scope notes. The [formal guide](formal/README.md) distinguishes statements in the manuscripts from the corresponding Lean results. Worked consequences and examples are identified in the chapters.
