# Two calculations

## A population error bound without allocating the score array

```sh
python3 examples/overlap.py 15
```

The input is the number of bits per target edge. Three branches on the unit triangle with at most twice that many units of wire cost each have squared overlap at most $3/1024$. For the particular full-cut-rank construction the exact squared cosine is $1/12592977311108635295744$. [Derivation](../derivations/branch-sums.md) · [Translation into risk](../derivations/learning.md)

The function `log_squared_overlap(width, target, budgets)` takes the diagonal width of the output set, the target logarithmic value and a nonempty list of upper bounds on branch logarithmic values. Compute all three on the same flat. The return value is the base-two logarithm of an upper bound on squared overlap.

## A finite case in the Beal manuscript

```sh
c++ -O3 -std=c++17 examples/beal_pairs.cpp -o /tmp/beal_pairs
/tmp/beal_pairs
```

For positive powers below $2^{57}$ with at most one exponent equal to three, two terms must have exponents at least four. Enumerate unordered pairs with replacement from that smaller set. Their sum and nonzero difference cover the possible placements of the third term. A residue filter discards impossible values before exact membership lookup. Common factors are detected by the gcd of the pair.

| Quantity | Computed count |
|---|---:|
| Distinct powers with exponent at least four, including one | 23,299 |
| Distinct powers with exponent at least three, including one | 546,773 |
| Unordered pairs with repetition | 271,433,350 |
| Sums in the larger set | 167 |
| Differences in the larger set | 258 |
| Coprime hits of either type | 0 |

This calculation covers the stated finite range. [Heights and integral points](../notes/heights.md) explains where the range comes from and why the argument treats order three separately.
