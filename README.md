# Tensor Geometry

An independent guide to tensor geometry in [OpenAI Math](https://github.com/openai/math), maintained by [Shuxing Yang](https://github.com/Eidolve). Trace a proof across papers, open the original TeX where each result is used, or compute a bound for a network of your own.

[Read online](https://eidolve.github.io/Tensor-Geometry/) · [Chapters](#reading-order) · [63 manuscripts](PAPERS.md) · [Proof routes](PROOFS.md) · [Lean](formal/README.md) · [Code and queries](clients/README.md)

**Download** · [Offline reader](https://github.com/Eidolve/Tensor-Geometry/raw/refs/heads/main/web/Tensor-Geometry-Reader.html) · [SQLite edition](https://github.com/Eidolve/Tensor-Geometry/raw/refs/heads/main/data/research.sqlite)

| Start with a question | Work through it |
|---|---|
| How does a tensor estimate enter the Birch and Swinnerton-Dyer formula? | [Arithmetic sections](notes/synthetic.md) → [Selmer maps](notes/comparison.md) → [Two proofs of the coefficient](notes/leading-term.md) |
| Which facts about the spectrum force a Euclidean price? | [Comparison](notes/spectrum.md) → [Rigidity](notes/rigidity.md) → [Existence](notes/flat-existence.md) |
| Can an accurate approximation violate a congruence bound? | [Two errors](notes/arithmetic.md) → [Common frame](notes/modular-flats.md) → [Twelve terminals](notes/two-error-example.md) |
| How do local constraints reach a period orbit? | [Transfer](notes/transfer.md) → [Monodromy](notes/periods.md) → [An elliptic example](notes/period-example.md) |
| When does optimizing a triangle improve on every cut? | [Single network and mixtures](notes/cuts.md) → [C, C++ and Rust calculations](compute/README.md) |
| How tight is the best geometric bound? | [Four-terminal theorem](notes/pairings.md) → [Exact projection](compute/pairings.cpp) |
| How does a gap give one set of local tensors on a square grid? | [Area law and PEPS](notes/peps.md) → [Family 265](PAPERS.md#quantum-many-body-systems) |

## Same distances, different comparisons

Place three terminals at pairwise distance two. Compare a common symbol of size $r$ with an independent $q$-symbol wire on each of the three edges. A local conversion from the former into the latter must pay for six units of wire per bit.

| Geometry to which the price must extend | Price of one common bit | Necessary rank bound from that price |
|---|---:|---:|
| Euclidean plane | Half the perimeter, $3$ | $r\ge q^2$ |
| Homogeneous tripod at its extremal price | Sum of the unit arms less their parallel sum, $8/3$ | $r\ge q^{9/4}$ |

The finite distance table agrees. The difference is what other sites can be added while retaining **one compatible price system**. [Rigidity](notes/rigidity.md) explains why changing the Euclidean triangle never improves the exponent two. [The matrix argument](notes/matrix.md) explains why the inequality on the price of a tripod is only the beginning of the proof.

## How the arguments connect

Arrows track inputs to arguments. A reference in a bibliography can have a different purpose. For the full branching proofs see [the missing dimension](notes/flat-existence.md) and [the period arguments](notes/periods.md).

```mermaid
flowchart TD
  A["Local restrictions and direct sums"] --> B["Spectral comparison"]
  B --> C["Geodesics and convex prices"]
  C --> D["Price on an existing flat"]
  B --> E["Compression if a dimension is missing"]
  E --> F["Existence of ordinary flats"]
  D --> G["Euclidean wire and label costs"]
  F --> G
  C --> H["Tripod prices and matrix multiplication"]
  G --> I["Circuit and Fourier obstructions"]
  G --> J["Ordinary prices in two-error comparison"]
  K["Modular flats in a common frame"] --> J
  J --> L["Stable overlap bounds"]
  J --> M["Transfer across places"]
  M --> N["Adelic comparison and periods"]
  M --> O["Height and read inequalities"]
  C --> P["Joint arithmetic sections"]
  Q["Positive interpolation"] --> R["Arithmetic cohomology"]
  P --> R
  R --> S["Marked volumes"]
  S --> T["BSD leading coefficient"]
  U["Frobenius cancellation"] --> T
```

## Reading order

The chapters reconstruct arguments and work examples. The original manuscripts supply the theorems. Parts V and VI distinguish deductions for particular models from the results invoked in their proofs.

### I · From local maps to a metric

| Chapter | Question |
|---|---|
| [01 · One common bit](notes/one-bit.md) | What survives a change of basis at each site? |
| [02 · Strassen comparison](notes/spectrum.md) | How does strict separation on the whole spectrum produce a restriction? |
| [03 · Euclidean rigidity](notes/rigidity.md) | What forces the squared-distance inequality and then the mean width? |
| [04 · Existence in every dimension](notes/flat-existence.md) | How can a missing cube lead to a program cheaper than its own identity map? |

### II · Models of computation

| Chapter | Question |
|---|---|
| [05 · Six earlier algorithms](notes/precursors.md) | How do extraction and uniformization turn a saving into an algorithm? |
| [06 · The matrix exponent](notes/matrix.md) | Why does a tripod force a proof by alternatives? |
| [07 · Rectangular shapes](notes/rectangles.md) | Why does the penalty above the critical dimension start quadratically? |
| [08 · Circuits and set systems](notes/circuits.md) | Can incompatible decompositions be compared at the same terminals? |
| [09 · Fourier transforms and tapes](notes/fourier.md) | What is the extra price of storing and moving addresses? |

### III · Norm, divisibility and arithmetic

| Chapter | Question |
|---|---|
| [10 · Two kinds of error](notes/arithmetic.md) | How can a real approximation be constrained by a congruence? |
| [11 · Modular flats](notes/modular-flats.md) | Why must all replacements share a coordinate frame? |
| [12 · A twelve-terminal example](notes/two-error-example.md) | What if every cut has enough rank and carries can be arbitrarily large? |
| [13 · Code and basis formulas](notes/formulas.md) | When can a spectral price be calculated from ranks or a maximum-weight basis? |
| [14 · Transfer across places](notes/transfer.md) | How does the field trace preserve a strict saving? |

### IV · What the arithmetic arguments use

| Chapter | Question |
|---|---|
| [15 · Periods and monodromy](notes/periods.md) | How do translated relations constrain a period orbit? |
| [16 · An elliptic period matrix](notes/period-example.md) | Which relation survives adjoining an exterior coordinate? |
| [17 · Heights and integral points](notes/heights.md) | Where does a prime of high multiplicity get charged just once? |
| [18 · Zeros, ranks and cycles](notes/arithmetic-applications.md) | What changes when one knows the pairwise laws but lacks a joint law? |

### V · Using the results

| Chapter | Question |
|---|---|
| [19 · Approximation by a sum of networks](notes/correlation.md) | How do different budgets combine when the target is a product of shared labels? |
| [20 · Two-stream learning and fidelity](notes/learning.md) | Can arbitrary local nonlinear encoders overcome a constraint on interaction? |
| [21 · Cuts and mixtures](notes/cuts.md) | Why does a placement that adds nothing for a single network give an exponentially stronger estimate for a sum? |

### VI · Proofs in context

| Chapter | Question |
|---|---|
| [22 · From an area law to a PEPS](notes/peps.md) | How can one control every boundary without paying for the rank of the intermediate pairs? |
| [23 · Packing and circuit bounds](notes/compression.md) | Which parts of a proof survive a change of computation model? |
| [24 · Earlier arithmetic bounds](notes/precursor-bounds.md) | Which converse, uniformity or orbit estimate closes the next argument? |
| [25 · What citations imply](notes/context.md) | When does one result imply another, and when is an extra hypothesis decisive? |

### VII · Exact expressivity

| Chapter | Question |
|---|---|
| [26 · Two pairings and a missing third](notes/pairings.md) | What is the exact population loss when two branches must emulate a third wiring? |

### VIII · From tensor prices to the BSD formula

[OpenAI Math, family 387](https://github.com/openai/math/blob/main/CONTENTS.md#family-387) extends the [rank and finiteness arguments](notes/arithmetic-applications.md). For the shortest route to the arithmetic formula go to **29**. For the use of convexity on Euclidean tensor placements start at **27**.

| Chapter | Question |
|---|---|
| [27 · Arithmetic sections](notes/synthetic.md) | How can positive interpolation and weighted basis ranks supply one system of sections? |
| [28 · Localization and volume](notes/comparison.md) | Why can a discrepancy persist after comparison at every place? |
| [29 · The leading coefficient](notes/leading-term.md) | How do the two proofs fix the scale and sign that the order of vanishing leaves open? |
| [30 · Frobenius traces](notes/frobenius.md) | Can every local spectrum contain one while the global fixed space is zero? |
| [31 · Artin twists](notes/twists.md) | [What forces a fourth-order zero to split into four simple ones?](https://eidolve.github.io/Tensor-Geometry/#c/twists) |

## A calculation at the boundary of learning and geometry

On three terminals take a target with 15 independent bits per edge. Each branch has 27 bits on one edge and three on each of the other two. Add 512 branches of one orientation and one of each remaining orientation. Every bipartition admits enough capacity, yet the **squared overlap with the target is at most $3/32$**. In the [independent two-stream model](notes/learning.md) this forces relative population loss of at least $29/32$.

[Chapter 21](notes/cuts.md) derives the result by decomposing a Gaussian projection into thresholds. For one branch the normalized deficit is an average of cut deficits. For a sum the placement must be shared across branches, and the exponential is applied before summing. The [native implementations](compute/README.md) evaluate the exact choice and find it again by convex optimization.

For **four terminals**, [two pairings and a missing third](notes/pairings.md) compares the strongest geometric estimate with the true optimum. A bilinear layer tries to produce $yx^\top$ using a scalar interaction times a template plus the product of separate maps in the opposite order. With independent whitened inputs of dimension $q\ge 2$, the exact relative loss is $1-4/q^2$. The [C++ solver](compute/README.md#exact-projection-for-two-pairings) works over the rationals even when two branch spaces intersect.

## Work with an argument

For example, the correlation theorem uses a random projection. Its proof also invokes an arithmetic estimate. The following commands jump to the statement, show the proof's outgoing references, and locate the use of adelic comparison in the abc paper.

```sh
python3 atlas.py show arithmetic@modular:thm:hyperedge
python3 atlas.py show arithmetic@79
python3 atlas.py cite adelic --from abc --lines
node clients/atlas.mts arithmetic@thm:code-cut monodromy@thm:period-orbit
```

With a local copy of the manuscripts, [full-text retrieval](clients/README.md#full-text-retrieval-from-original-tex) joins paragraph matches to their enclosing theorems. The Node command follows documented proof uses from a code bound to a period orbit. [TypeScript and SQL](clients/README.md) expose the same locations as the reader. [Search and local source access](data/README.md) use Python 3.10 or later and the standard library. The [two calculations](examples/README.md) reproduce a finite enumeration and evaluate a dimension-free expression for squared overlap.

A worked example follows [joint convexity](notes/synthetic.md#where-the-old-tensor-geometry-is-used) into the [Birch and Swinnerton-Dyer formula](notes/leading-term.md). [Open the 15 steps in the reader](https://eidolve.github.io/Tensor-Geometry/#proof/euclidean@35/number-bsd@2) or run the query below. Each step records a use, its hypotheses and the passage where it occurs. The two proofs draw on [different inputs](clients/README.md#which-proof-of-bsd-uses-the-elliptic-leading-coefficient).

[![Terminal output showing the first and last uses on the path from joint convexity to the BSD formula](clients/proof-query.png)](clients/README.md#which-proof-of-bsd-uses-the-elliptic-leading-coefficient)

## Read offline

Download [Tensor-Geometry-Reader.html](https://github.com/Eidolve/Tensor-Geometry/raw/refs/heads/main/web/Tensor-Geometry-Reader.html) and open it in a browser with native MathML support. It contains the chapters, diagrams, source maps, paper catalogue and Lean guide. To rebuild it from the Markdown and data files, run the [builder](tools/reader.py) with Python 3.10+, Pandoc and Graphviz installed.

```sh
python3 tools/reader.py
```

Choose **Proof paths** to follow an argument step by step. Search for **arithmetic@79** to walk from the projection proof to the estimate on two errors. Select **Papers** to follow references in both directions. Chapter 31 lets you vary the four orders while keeping their sum fixed. The opening plot computes the exact exponent as the contracted dimension changes. The online edition serves the same file as `index.html` on the `gh-pages` branch. The reader runs locally. Links to the original manuscripts and Lean source require a connection.

## Scope and attribution

The [catalogue](data/catalog.json) indexes 764 titles in 382 families from the [December 25 OpenAI collection](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/CONTENTS.md). The 63 source maps cover 35 manuscripts in families 379 and 382–387, six earlier computational papers, 20 further related works and two papers on gapped quantum systems. The remaining 701 records provide titles and links. The [paper index](PAPERS.md) explains where each mapped manuscript enters the guide.

The maps locate **21,685 blocks**, including **3,807 proofs** and **229 figures**. The [proof graph](data/README.md) describes 325 particular uses of results, 69 of them across manuscripts. Its arrows record selected steps. The 7,048 citation occurrences are searchable separately.

This is an independent guide. Its mathematical source material comes from OpenAI's original manuscripts, formalization files and accompanying scope notes. The [formal guide](formal/README.md) distinguishes statements in the manuscripts from the corresponding Lean results. Worked consequences and examples are identified in the chapters.
