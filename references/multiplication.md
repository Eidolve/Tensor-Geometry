# A decomposition, a bound and an exponent

**Literature comparison** · [Overview](../README.md#literature-comparisons)

Let $M_n=\sum_{i,j,k=1}^n e_{ij}\otimes e_{jk}\otimes e_{ki}$. A list of $r$ columns with $\sum_s u_s\otimes v_s\otimes w_s=M_n$ proves $R_K(M_n)\le r$ over its coefficient field $K$. It does not establish minimality. Recursing on one identity gives an exponent at most $\log_n r$ for that construction. A bound on $\omega_K$ can also use a sequence of constructions unrelated to a single fixed decomposition.

## Three original coefficient arrays

| Original release | Terms for $M_4$ | Coefficients used in the calculation | Mismatched entries out of 4,096 |
|---|---:|---|---:|
| [AlphaTensor, binary array](https://github.com/google-deepmind/alphatensor/blob/1949163da3bef7e3eb268a3ac015fd1c2dbfc767/algorithms/factorizations_f2.npz) | 47 | $\mathbb F_2$ | 0 |
| [AlphaTensor, integral array](https://github.com/google-deepmind/alphatensor/blob/1949163da3bef7e3eb268a3ac015fd1c2dbfc767/algorithms/factorizations_r.npz) | 49 | $\mathbb Z$ | 0 |
| [AlphaEvolve, rank notebook](https://github.com/google-deepmind/alphaevolve/blob/c42694909d50f92cb01c2d50916f022b1c7e74d1/matmul_tensor_decompositions/verification_rank.ipynb) | 48 | $\mathbb Q(i)$ | 0 |

These counts are a recomputation in this repository. They refer to the three specified constructions. The [AlphaTensor article](https://doi.org/10.1038/s41586-022-05172-4) and [AlphaEvolve report](https://arxiv.org/abs/2506.13131) describe the search methods. The arrays above are the inputs to the calculation.

The output leg uses the index $(k,i)$, so the three factors represent the trilinear form $\operatorname{tr}(ABC)$. For each row form every coefficient by summing products in the three columns with the same index. There are $16^3$ entries of which exactly $4^3$ should be one. In the third row double each factor, multiply in the Gaussian integers, then compare with $8M_4$ in the real part and zero in the imaginary part. Conjugating an input would change the polynomial.

**Why the field cannot be suppressed.** Interpret the first row's zeros and ones literally as integers and repeat the contraction. Exactly **465** entries now disagree. Their differences are even. This rules out that particular lift, leaving other choices of coefficients entirely open. The third construction needs division by two and a square root of minus one. The displayed integral construction specializes to every field.

The [calculation](../compute/multiplication.py) reads the two NumPy archives and only the coefficient literals in the rank notebook. Run with Python and NumPy, using the local roots of the two linked upstream projects.

```sh
python3 compute/multiplication.py /path/to/alphatensor /path/to/alphaevolve
```

## How the asymptotic claims differ

- [Dupont et al.](https://arxiv.org/abs/2608.16884) give the upper bound $\omega<2.371177$ by optimizing an analysis of combination loss in the laser method. Their [parameter verification](https://github.com/google-deepmind/alphaevolve/tree/main/omega) concerns the inequalities in that analysis. The 48-term identity on its own only gives $\log_4 48\approx2.79248$ by direct recursion.
- [OpenAI, family 379](../notes/matrix.md) states $\omega_K=9/4$ in its formal arithmetic model. In the overlap of their domains a smaller proposed exponent is compatible with the preceding upper bound. No fixed-size identity in this table establishes the claimed equality. Read the [formal scope](https://github.com/openai/math/blob/main/lean/docs/379.md) alongside the manuscript.
- [OpenAI, family 135](../notes/depth-five.md) proves a lower bound in its manuscript for a growing product at fixed homogeneous depth. Its use of rank is different again.

See [the spectral formulation](spectrum-literature.md) for the distinction between a three-point spectral functional and its extension to an entire flat.

---

[All chapters](../README.md#reading-order) · [← L1 · Spectral points and subset geometry](spectrum-literature.md)
