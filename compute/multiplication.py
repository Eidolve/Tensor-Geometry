"""Contract the three official 4 by 4 decompositions as exact identities.

Arguments are the roots of the alphatensor and alphaevolve checkouts.
Only array literals in the latter's verification notebook are read.
"""
import argparse
import ast
import json
from pathlib import Path

import numpy as np


def target():
    tensor = np.zeros((16, 16, 16), dtype=np.int64)
    for i in range(4):
        for j in range(4):
            for k in range(4):
                tensor[4*i+j, 4*j+k, 4*k+i] = 1
    return tensor


def complex_factors(path):
    """Return twice each Gaussian half-integer factor, as two integer arrays."""
    cells = json.loads(path.read_text())["cells"]
    for cell in cells:
        src = "".join(cell["source"])
        if cell["cell_type"] != "code" or "decomposition_444 =" not in src:
            continue
        for stmt in ast.parse(src).body:
            if not isinstance(stmt, ast.Assign) or ast.unparse(stmt.targets[0]) != "decomposition_444":
                continue
            values = []
            for call in stmt.value.elts:
                if ast.unparse(call.func) != "np.array":
                    raise ValueError("Expected an array literal")
                values.append(ast.literal_eval(call.args[0]))
            z = 2 * np.asarray(values)
            # Halves and integers of these sizes are exactly representable in binary.
            if z.shape != (3, 16, 48) or np.max(np.abs(z)) > 8:
                raise ValueError("Expected the 48-column Gaussian decomposition")
            re, im = z.real.astype(np.int64), z.imag.astype(np.int64)
            if not np.array_equal(re + 1j*im, z):
                raise ValueError("Expected coefficients in (1/2) Z[i]")
            return re, im
    raise ValueError("Missing decomposition_444 in the rank notebook")


def contract(u, v, w):
    return np.einsum("ia,ja,ka->ijk", u, v, w, dtype=np.int64)


def compare(at, ae):
    t = target()
    rows = []
    for key, label in (("f2", "AlphaTensor over F2"), ("r", "AlphaTensor over Z")):
        with np.load(at / "algorithms" / f"factorizations_{key}.npz", allow_pickle=False) as archive:
            a = archive["4,4,4"]
        if a.shape[:2] != (3, 16) or not np.isin(a, [-1, 0, 1]).all():
            raise ValueError("Expected the small integral coefficient arrays")
        diff = contract(*a) - t
        row = {"identity": label, "terms": a.shape[2]}
        if key == "f2":
            row["mismatches_for_same_integer_lift"] = int(np.count_nonzero(diff))
            diff %= 2
        row["mismatches"] = int(np.count_nonzero(diff))
        rows.append(row)
    (a, b, c), (d, e, f) = complex_factors(
        ae / "matmul_tensor_decompositions" / "verification_rank.ipynb")
    re = contract(a,b,c) - contract(d,e,c) - contract(a,e,f) - contract(d,b,f)
    im = contract(d,b,c) + contract(a,e,c) + contract(a,b,f) - contract(d,e,f)
    rows.append({"identity": "AlphaEvolve over Q(i)", "terms": a.shape[1],
                 "mismatches": int(np.count_nonzero((re != 8*t) | (im != 0)))})
    return rows


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("alphatensor", type=Path)
    cli.add_argument("alphaevolve", type=Path)
    args = cli.parse_args()
    result = compare(args.alphatensor, args.alphaevolve)
    print(json.dumps(result, indent=2))
    if any(r["mismatches"] for r in result):
        raise SystemExit(1)
