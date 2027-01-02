# Is one real functional enough for the correlation bound?

**Research question** · [Overview](README.md)

**Open in this project.** Work over $\mathbb R$ on a fixed Euclidean flat, with distinct sites of positive width. Write $\phi_H=\exp(H/w)$ in natural logarithms. The [source argument](../notes/correlation.md) uses a supremum over ordinary systems. The [weighted calculation](../derivations/weighted-labels.md) applies the same supremum after a local diagonal rescaling. At a finite place a single admissible system suffices by a separate argument with the valuation.

## Exact reduction of the question

For a fixed $H$ ask whether every real array $D$ of format $r\times\cdots\times r$ obeys

$$
 \phi_H(D)\ \ge\ S(D)=\sum_{i:D_i\ne0}
      \frac{|D_{i,\ldots,i}|^2}{\|D_i\|_F^2},
$$

where $D_i$ is a first-leg slice. This is equivalent, for that fixed system and all such arrays, to $\phi_H(D)\ge r\gamma(D,I_r)^2$ for all nonzero arrays. Cauchy–Schwarz gives $r\gamma^2\le S(D)$. Conversely optimize the cosine over local diagonal rescalings, using monotonicity of $\phi_H$. This equivalence alone does not give either inequality for an individual $H$.

## A way to distinguish the possibilities

For three sites first search tensors admitting an exact restriction from a product of independent shared indices with known subset widths. If the resulting bound on $\phi_H(D)$ is uniform in $H$, it cannot distinguish the hypotheses. A useful candidate needs two compatible systems that disagree on a specified tensor, or a bound unique to one system. A flattening rank on a bare set of parties need not extend to that same full flat.

An explicit admissible counterexample must give the placement, the extending functional and a strict violation. Conversely a proof for every $H$ would remove the supremum for the unequal diagonal target in the real argument. Either outcome would specify exactly where the real and finite-place hypotheses diverge.

---

[All chapters](../README.md#reading-order) · [← Q0 · Research map](README.md) · [Q2 · Rectangular maps and simultaneous approximation](retained-tensor.md) →
