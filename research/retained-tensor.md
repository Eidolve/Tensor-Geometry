# Do rectangular maps attain the real variational bound?

**Research question** · [Overview](README.md)

**Open in this project.** Consider two omitted directions at order at least three. The [variational bounds](../derivations/two-directions.md) put the scaled excess between $C_{\mathbb R}$ and $C_{\mathbb Q}$. Equality with the real bound is proved there when every retained dimension is two, even in an example with no feasible rational tuple. What happens if at least one $r_i$ exceeds two?

## Where the square argument stops

The proof with square matrices writes the entire retained tensor as the image of an integral binary tensor $Z$ under real inverse maps. Rounding scaled copies of those maps changes the retained block by an arbitrarily small multiple of $Q^{-1/s}$. For rectangular $U_i$ a right inverse reconstructs only a projection of $T$. The discarded kernel components can have order-one norm and can change the blocks with a single new position.

## A specific comparison

Take three modes of dimensions $(3,2,2)$, $p=2$. Start with the [binary example](../derivations/two-directions.md#an-example-with-no-rational-tuple) and add $2e_3\otimes e_1\otimes e_2$. In the first flattening the new row overlaps the old second row. Their Gram block is $\left(\begin{smallmatrix}20&4\\4&4\end{smallmatrix}\right)$, whose smallest eigenvalue exceeds one. The other two Gram matrices acquire nonnegative diagonal increments. Projection away from the new row preserves a feasible real map to $\Delta_2$.

Compare two possibilities. A nearly optimal tuple might admit integral approximations of its kernel and its right inverse with a common scale. Alternatively the mixed blocks might force a positive excess over the real objective. A failed rounding rule alone would not establish a gap. A negative result must bound all rational arrays, including those with a varying retained block. A positive result needs simultaneous control of both the retained error and the congruence of the mixed blocks.

---

[All chapters](../README.md#reading-order) · [← Q1 · A single real functional](one-functional.md) · [Q3 · Paths at fixed geometry](fibers.md) →
