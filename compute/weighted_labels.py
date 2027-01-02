"""Optimum errors for an unequal shared label under the spectral bounds in chapter 41."""
import argparse
import json
from collections import Counter
from math import comb, gcd

if __package__:
    from .matrix_precision import required_rank
else:
    from matrix_precision import required_rank


def product_counts(weights, copies):
    """Yield squared amplitudes and multiplicities in decreasing order."""
    base = Counter(x*x for x in weights)
    # Two levels include the case with two different letters of equal valuation.
    if len(base) == 2:
        low, high = sorted(base)
        for j in range(copies + 1):
            count = comb(copies, j) * base[low]**j * base[high]**(copies-j)
            yield low**j * high**(copies-j), count
        return
    counts = {1: 1}
    for _ in range(copies):
        new = Counter()
        for a, x in counts.items():
            for b, y in base.items():
                new[a*b] += x*y
        counts = new
    yield from sorted(counts.items(), reverse=True)


def compare(weights, copies, prime, digits, budget=None):
    """Use the finite optimum as the real budget unless a count is specified."""
    if not weights or any(type(x) is not int or x == 0 for x in weights):
        raise ValueError("Supply nonzero integer weights")
    # Diagonal entries already give the local elementary divisors up to order.
    minimum = required_rank([abs(x) for x in weights], prime, copies, digits)
    if budget is None:
        budget = minimum
    full = len(weights)**copies
    if not 0 <= budget <= full:
        raise ValueError("Budget must be between zero and the full label count")
    total = sum(x*x for x in weights)**copies
    left, error2 = budget, total
    if left == full:
        error2 = 0
    elif left:
        for size2, count in product_counts(weights, copies):
            take = min(left, count)
            error2 -= take * size2
            left -= take
            if not left:
                break
    divisor = gcd(error2, total)
    return dict(full=full, minimum_finite_budget=minimum, budget=budget,
                finite_feasible=budget >= minimum, real_error_squared=error2,
                real_relative_error_squared=[error2 // divisor, total // divisor])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("weights", type=json.loads, help="JSON list of nonzero integer amplitudes")
    ap.add_argument("--copies", type=int, default=1)
    ap.add_argument("--local", type=int, nargs=2, required=True, metavar=("PRIME", "DIGITS"))
    ap.add_argument("--budget", type=int, help="Optional integer budget for the real calculation")
    args = ap.parse_args()
    print(json.dumps(compare(args.weights, args.copies, *args.local, args.budget), indent=2))
