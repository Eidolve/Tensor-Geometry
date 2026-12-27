"""Price bound for a sum of branches. All wire costs use base-two logarithms."""
import argparse
import math
from fractions import Fraction


def log_squared_overlap(width, target, budgets):
    """Log2 of the upper bound for a shared-label product on a common flat."""
    if width <= 0 or not budgets:
        raise ValueError("Supply a positive width and at least one branch")
    gaps = [(budget - target) / width for budget in budgets]
    peak = max(gaps)
    return min(0.0, peak + math.log2(math.fsum(2.0 ** (x - peak) for x in gaps)))


def triangle(bits):
    """Three full-rank flattenings at one wire per summand."""
    q = 1 << bits
    upper = log_squared_overlap(1.5, 3 * bits, [2 * bits] * 3)
    actual = Fraction(3, q ** 3 * (q ** 2 + 2))
    print("Alphabet", q)
    print("Rank of each cut", q * q)
    print("Uniform squared cosine bound", 2.0 ** upper)
    print("Squared cosine for the displayed tensor", actual)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bits", type=int, nargs="?", default=15)
    args = parser.parse_args()
    triangle(args.bits)

