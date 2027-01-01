"""Two-site specialization of the prescribed-price problem. See chapter 33.

Input is a nonzero integer matrix (clear denominators for rational entries).
Only the base matrix is diagonalized. All rank and divisibility counts are exact.
"""
import argparse
import json
from collections import Counter
from math import gcd, log, prod

from sympy import Matrix, ZZ, factorint, isprime
from sympy.matrices.normalforms import smith_normal_form


def valuation(d, p):
    n = 0
    while d % p == 0:
        d //= p
        n += 1
    return n


def required_rank(factors, p, copies, digits):
    """Minimum rank giving relative sup error at most p^(-digits) on a tensor power."""
    if copies < 1 or digits < 0 or not isprime(p):
        raise ValueError("Use a prime, a positive power and a nonnegative precision")
    if not factors or min(factors) <= 0:
        raise ValueError("Supply the positive Smith factors")
    if not digits:
        return 0
    exponents = [valuation(d, p) for d in factors]
    floor = min(exponents)
    terms = Counter(e - floor for e in exponents)
    if digits > copies * max(terms):
        return len(factors) ** copies
    # For C=F^k, F C' = k F' C gives a recurrence for successive coefficients.
    constant = terms.pop(0)
    coeffs = [constant ** copies]
    for m in range(1, digits):
        total = sum(((copies + 1) * j - m) * a * coeffs[m - j]
                    for j, a in terms.items() if j <= m)
        coeffs.append(total // (m * constant))
    return sum(coeffs)


def analyze(rows):
    """Return invariant factors, squared norms and the limiting precision in nats."""
    if (not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows)
            or any(type(x) is not int for row in rows for x in row)):
        raise ValueError("Supply a rectangular integer array")
    content = gcd(*(x for row in rows for x in row))
    if content == 0:
        raise ValueError("The projective height requires a nonzero matrix")
    a = Matrix([[x // content for x in row] for row in rows])
    smith = [abs(int(d)) for d in smith_normal_form(a, domain=ZZ).diagonal() if d]
    r = len(smith)
    gram = a * a.T if a.rows <= a.cols else a.T * a
    # Product of nonzero eigenvalues = sum of squares of all maximal minors.
    volume2 = abs(int(gram.charpoly().all_coeffs()[r]))
    norm2 = int(gram.trace())
    divisor = prod(smith)
    exterior2 = volume2 // divisor**2
    real = (log(norm2**r) - log(r**r * volume2)) / (2 * r)
    primes = {int(p): int(e) * log(int(p)) / r for p, e in factorint(divisor).items()}
    return dict(rank=r, smith=smith, norm2=norm2, volume2=volume2,
                primitive_minor_norm2=exterior2, height=log(norm2)/2,
                infinity=real, finite=primes, total=real+sum(primes.values()))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("matrix", type=json.loads, help="JSON array of rows, e.g. '[[1,0],[0,5]]'")
    ap.add_argument("--local", type=int, nargs=3, metavar=("PRIME", "COPIES", "DIGITS"))
    args = ap.parse_args()
    result = analyze(args.matrix)
    if args.local:
        p, k, b = args.local
        result.update(required_rank=required_rank(result["smith"], p, k, b),
                      exact_rank=result["rank"] ** k)
    print(json.dumps(result, indent=2))
