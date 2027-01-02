"""Exact construction in derivations/retained-block.md, using sparse integer entries."""

from fractions import Fraction
from itertools import product
from math import prod
import argparse


def construct(block, d, directions, m):
    """Return q, the sparse numerator of D, and its exact squared error.

    T = block / d. Coordinates of the retained tensor are numbered from 1.
    The supplied integral directions must have positive total contraction.
    """
    if m < 1 or d < 1:
        raise ValueError("m and d must be positive")
    s = len(directions)
    if s < 2 or any(len(idx) != s or any(j < 1 or j > len(u)
                       for u, j in zip(directions, idx)) for idx in block):
        raise ValueError("The indices must match the mode dimensions")
    c = sum(b * prod(u[j - 1] for u, j in zip(directions, idx))
            for idx, b in block.items())
    if c <= 0:
        raise ValueError("Choose directions with positive total contraction")
    q = 1 + d * c ** (s - 1) * m ** s
    zero = (0,) * s
    numerator = {zero: 1}
    for indices, b in block.items():
        for target in product(*((0, j) for j in indices)):
            if target == zero:
                continue
            k = target.count(0)
            term = b * c ** (s - 1 - k) * m ** (s - k)
            for u, j, out in zip(directions, indices, target):
                if out == 0:
                    term *= u[j - 1]
            numerator[target] = numerator.get(target, 0) + term
    numerator = {key: x for key, x in numerator.items() if x}
    y = {**block, zero: d}
    error = sum((q * y.get(idx, 0) - d * numerator.get(idx, 0)) ** 2
                for idx in y.keys() | numerator.keys())
    return q, numerator, Fraction(error, (q * d) ** 2)


def example(a, b, m):
    block = {(1, 1, 1): 2, (1, 2, 2): 2, (2, 1, 2): 2, (2, 2, 1): 4}
    q, numerator, error = construct(block, 1, ((a, b), (a, b), (b, a)), m)
    return {
        "denominator": q,
        "nonzero numerator entries": len(numerator),
        "odd entries": [k for k, x in numerator.items() if x % 2],
        "squared error": error,
        "scaled excess": q ** (2 / 3) * float(error - 1),
        "limit for optimal directions": 3 * 176 ** (1 / 3),
    }


def two_direction_example(steps):
    """A fixed real tuple with objective 36, approximated by integral columns."""
    if steps < 1:
        raise ValueError("Use a positive number of recurrence steps")
    a, b = 1, 1
    for _ in range(steps):
        a, b = a + 2 * b, a + b
    h = 4 * b
    q = h ** 3 + 1
    # The first two rows are retained, the last two are the new coordinates.
    first = ((h, h), (4 * a, -4 * a), (1, 0), (0, 1))
    third = ((h, h), (2 * a, -2 * a), (1, 0), (0, 1))
    column_pairs = first, first, third
    target = {(0, 0, 0): 2, (0, 1, 1): 2, (1, 0, 1): 2, (1, 1, 0): 4,
              (2, 2, 2): 1, (3, 3, 3): 1}
    numerator = {}
    for idx in product(range(4), repeat=3):
        numerator[idx] = sum(prod(w[j][k] for w, j in zip(column_pairs, idx))
                             for k in range(2))
    error = sum((n - q * target.get(idx, 0)) ** 2 for idx, n in numerator.items())
    return q, numerator, Fraction(error, q * q)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("a", type=int)
    cli.add_argument("b", type=int)
    cli.add_argument("m", type=int)
    for label, value in example(**vars(cli.parse_args())).items():
        print(f"{label} = {value}")
