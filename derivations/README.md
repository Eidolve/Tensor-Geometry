# What follows from the stated assumptions?

These arguments and calculations are part of the guide. A link in the second column identifies the input to the calculation. Each deduction inherits the assumptions on that input. No claim of priority is intended.

## Rank, accuracy and coefficient fields

| Calculation | Starting point | What is established here |
|---|---|---|
| [Simultaneous local precision](matrix-precision.md) | [Paper I, local matrix law](../notes/prices.md) and elementary divisors | The required rank at varying non-Archimedean accuracy is read off from the invariant factors. A real Gram matrix alone can miss it. |
| [Unequal shared labels](weighted-labels.md) | [Correlation](../notes/correlation.md) at infinity and local domination at a finite place | In the specified full family of inequalities a coordinate truncation is optimal. The preferred coordinates can differ between places. |
| [Bounded denominators](denominators.md) | A real singular-value gap, congruence modulo a prime and a common rational denominator | The leading term in the constrained squared error is the same for any fixed number of retained directions in the stated diagonal family. This argument uses only elementary approximation and multilinear algebra. |
| [One omitted direction](retained-block.md) | An arbitrary rational retained block with full mode ranks, a singular-value gap and divisibility at one prime | A multilinear maximum after normalizing the mode Gram matrices gives the exact leading constant. |
| [Two omitted directions](two-directions.md) | The same hypotheses at order at least three, with two extra coordinates in each mode | Square maps attain the real variational bound even in an example with no rational tuple for a fixed block. |

## Geometry and computation

| Calculation | Starting point | What is established here |
|---|---|---|
| [Gaussian partitions](width-bound.md) | [A bound for Gaussian first moments](../notes/context.md) | A width bound in terms of the sum of squared distances, including an equality case. |
| [A tripod](tripod-optimization.md) | [Rectangular exponents](../notes/rectangles.md) | The constrained maximization and the transition from a dominant arm to a finite positive maximizer. |
| [Twelve terminals](two-error-example.md) | [The two-error theorem](../notes/arithmetic.md) | A numerical obstruction for a regular polygon, with an explicit distinction between ordinary error and carries. |
| [Sums of networks](branch-sums.md) | [Simultaneous correlation bound](../notes/correlation.md) | A squared overlap bound in terms of a sum of exponentials, allowing different wire dimensions in each branch. |
| [Cuts and mixtures](cuts.md) | The preceding sum bound and the representation of Euclidean distances by cuts | The order of averaging and summation can change a bound. Three sites allow an explicit optimization. |
| [Two pairings](pairings.md) | Orthogonal projection onto two spaces and a cross Gram matrix | Compute an exact overlap and compare it with the geometric estimate for the same output order. |
| [Two streams](learning.md) | Product input law and [the sum bound](branch-sums.md) | Projection onto input features preserves a network constraint for an unnormalized score array. |

## Arithmetic example

[An elliptic period matrix](period-example.md) works out what happens when an exterior coordinate is added to the four matrix entries. The arithmetic conclusion uses [the cited period result](../notes/periods.md) and the absence of geometric complex multiplication.

[Return to the guide](../README.md#reading-order) · [Reproduce calculations](../compute/README.md)
