# Tensor Geometry

A research guide to the tensor geometry papers in [OpenAI Math](https://github.com/openai/math). Follow a proof, locate its hypotheses in the original TeX, or compute what the result says for another network.

[Download the offline reader](https://github.com/Eidolve/Tensor-Geometry/raw/refs/heads/main/web/Tensor-Geometry-Reader.html) · [Read from the beginning](notes/one-bit.md) · [Trace five proof routes](PROOFS.md) · [Browse 33 papers](PAPERS.md) · [Look up a theorem](data/README.md) · [Trace a Lean declaration](formal/README.md)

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
```

## Reading order

The chapters reconstruct arguments and work examples. The original manuscripts supply the theorems. The two derivations in the last part apply those results to specified models.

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

## Work with an argument

For example, the correlation theorem uses a random projection. Its proof also invokes an arithmetic estimate. The following commands jump to the statement, show the proof's outgoing references, and locate the use of adelic comparison in the abc paper.

```sh
python3 atlas.py show arithmetic@modular:thm:hyperedge
python3 atlas.py show arithmetic@79
python3 atlas.py cite adelic --from abc --lines
```

[Search and local source access](data/README.md) use Python 3.10 or later and the standard library. The [two calculations](examples/README.md) reproduce a finite enumeration and evaluate a dimension-free expression for squared overlap.

## Read offline

Download [Tensor-Geometry-Reader.html](https://github.com/Eidolve/Tensor-Geometry/raw/refs/heads/main/web/Tensor-Geometry-Reader.html) and open it in a browser with native MathML support. It contains the chapters, diagrams, source maps, paper catalogue and Lean guide. To rebuild it from the Markdown and data files, run the [builder](tools/reader.py) with Python 3.10+, Pandoc and Graphviz installed.

```sh
python3 tools/reader.py
```

Search for **arithmetic@79** to walk from the projection proof to the estimate on two errors. Select **Papers** to follow references in both directions. The opening plot computes the exact exponent as the contracted dimension changes. The reader runs locally. Links to the original manuscripts and Lean source require a connection.

## Scope and attribution

The [catalogue](data/catalog.json) indexes 756 titles in 381 families from the [December 19 OpenAI collection](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/CONTENTS.md). The source maps cover 27 papers in families 379 and 382–386 plus six computational precursors. They locate 10,961 blocks including 1,704 proof environments. This count describes coverage of the index. The chapters explain selected proofs in depth. The other catalogue records provide discovery and bibliographic context.

This is an independent guide. Its mathematical source material comes from OpenAI's original manuscripts, formalization files and accompanying scope notes. The [formal guide](formal/README.md) distinguishes statements in the manuscripts from the corresponding Lean results. Worked consequences and examples are identified in the chapters.
