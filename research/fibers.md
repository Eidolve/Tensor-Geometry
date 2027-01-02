# Can one vary a spectral point at fixed geometry?

**Research question** · [Overview](README.md)

**Open in this project.** Let $X$ be a finite set of $k\ge3$ parties over $\mathbb C$. On the spectrum $\mathcal X_k$ define the continuous map

$$
 L(F)=\bigl(\log_2 F(\operatorname{pad}_X\Delta_A(2))\bigr)_{\varnothing\ne A\subseteq X}.
$$

The [literature comparison](../references/spectrum-literature.md) distinguishes a path in $\mathcal X_k$ from a description of $L(F)$. Fix a realizable vector $\delta$ and consider the fiber $L^{-1}(\delta)$. Is it path connected? Start with three parties and a symmetric pair of candidate endpoints. Equality of the normalized full-set value is automatic. Equality on the three pairs is a separate constraint.

## First calculation

Evaluate the interpolation from the connectedness paper on each padded binary label. If any component changes, the proposed path leaves the fiber. If the label values are preserved, establish that the interpolation is defined on the full tensor semiring with continuous evaluation at every tensor. Computing only the three pair values would not establish this.

Pointwise geometric interpolation is not a general shortcut. Suppose $F(T)\ne G(T)$. At parameter $1/2$ the value on $T\oplus 1$ would be $\sqrt{(F(T)+1)(G(T)+1)}$. Additivity would require $\sqrt{F(T)G(T)}+1$. Squaring gives a discrepancy $(\sqrt{F(T)}-\sqrt{G(T)})^2>0$.

Even connectedness of every finite fiber would leave two further problems. Extensions to larger configurations have to agree on their overlaps. The arithmetic construction also imposes a condition on rational tensors. Neither step follows from a theorem about one complex tensor order.

---

[All chapters](../README.md#reading-order) · [← Q2 · Rectangular maps and simultaneous approximation](retained-tensor.md)
