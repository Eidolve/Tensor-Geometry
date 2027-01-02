# Open questions for the project

These are proposed investigations. Their general statements have not been proved here. The graph records which calculation motivates a question. It adds no edges to the [manuscript proofs](../PROOFS.md). Each link below states what would decide the question and what would survive a negative answer.

```mermaid
flowchart TD
  A["Correlation for a shared index"] --> B["Weighted diagonal approximation"]
  C["Local domination in Paper I"] --> B
  B --> D["Q1. One real functional?"]
  B --> E["One rational approximant"]
  E --> F["Bounded denominators at fixed rank"]
  F --> G["One omitted direction"]
  G --> K["Two directions with square maps"]
  K --> M["Q2. Rectangular maps?"]
  H["Path connectedness at fixed order"] --> I["Q3. Preserve all subset values?"]
  J["Normalized widths on a flat"] --> I
```

| Priority | Question | First distinction to resolve |
|---|---|---|
| 1 | [Is one real functional enough?](one-functional.md) | A supremum may select a different functional for each tensor. A fixed one must satisfy every slice inequality simultaneously. |
| 2 | [Do rectangular maps attain the real bound?](retained-tensor.md) | [The square case](../derivations/two-directions.md) admits a varying rational block. A right inverse in the rectangular case loses kernel components. |
| 3 | [Are paths compatible with fixed subset values?](fibers.md) | Connectedness of the full spectrum permits the evaluations of shared labels to vary along a path. |

The first question is closest to the gap between the source theorems. The second admits a concrete finite calculation and a direct asymptotic comparison. The third concerns the structure of the parameter space. A finite calculation can refute a proposed route to the third question, but cannot establish a continuous family of global spectral points.

---

[All chapters](../README.md#reading-order) · [Q1 · A single real functional](one-functional.md) →
