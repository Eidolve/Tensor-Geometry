# From a gap in the Hamiltonian to a network on the original lattice

The two papers in family 265 tackle a compatibility problem. Bounding entropy separately on every cut leaves open whether one set of local tensors works on all cuts at once. The proof passes through a distributed construction whose intermediate pair resources can have **unbounded Schmidt rank**. A separate argument removes that dependence.

This is an adjacent mathematical use of tensor networks. The spectral gap here separates two energy levels. Strassen's spectrum is a family of monotone homomorphisms. The connection developed at the end is a comparison of what each proof controls. Neither paper invokes the later Euclidean spectral-flat theorem.

## What crosses from the first paper to the second?

The [area theorem](https://github.com/openai/math/blob/main/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/build/sections/00-introduction.tex#L39-L58) treats finite induced square-lattice domains, local dimension $q$, bounded interactions of fixed induced-graph range and a unique unit ground state. The hypothesis is

$$
H-E_0 I\ \ge\ \Delta (I-|\Omega\rangle\langle\Omega|),\qquad \Delta>0 .
$$

For every subset $A$, $S(\rho_A)\le C|\partial A|$ with natural logarithms and the crossing-edge boundary. The constants do not depend on the domain. In particular there is no new assumption about a Hamiltonian obtained by cutting out $A$.

The [PEPS theorem](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/00-introduction.tex#L19-L69) specializes to an open $L\times L$ square with on-site and nearest-neighbor interactions. It obtains one nonzero projected entangled-pair state $\Phi$ on the prescribed edges with

$$
\max_e D_e\le CL^c,\qquad
\min_{\theta}\left\|\Phi/\|\Phi\|-e^{i\theta}\Omega\right\|\le L^{-1}.
$$

An arbitrary complex linear map at each vertex consumes the virtual halves of maximally entangled pairs and emits a physical site. The bound concerns representability. The proof may start with a private copy of $\Omega$ at a party. It gives no efficient scheme for finding those tensors given only the Hamiltonian.

```mermaid
flowchart TD
  A["Full-system gap"] --> B["Sublinear collars and amplification"]
  B --> C["Two ordered tile families"]
  C --> D["Entropy area law"]
  B --> E["Remote information bound"]
  E --> F["Angular separation and splitting"]
  D --> G["Adaptive patch compression"]
  F --> H["Distributed changes of ownership"]
  G --> H
  H --> I["Compress the density"]
  I --> J["Extract one column and route"]
```

The [companion interface](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/08-companion-interface.tex#L1-L60) separates the two uses of the first paper. Knowing only its headline entropy bound would leave the upper branch leading to remote-information control unjustified.

## Why two families suffice

Let $B$ be the complement of $A$. Write $A=D\sqcup A_0\sqcup A_1$, where each $A_f$ is a disjoint ordered collection of tiles $X_i$. Suppose

$$
I\!\left(X_i:B\cup\bigcup_{j<i,\ f_j=f_i}X_j\right)\le\varepsilon_i .
$$

This involves the entire earlier union. Small mutual information with every member individually would be insufficient. Two independent uniform bits give a simple demonstration. Their XOR is independent of either bit individually and fully determined by the pair.

Write $E_f=\sum_{i:f_i=f}\varepsilon_i$. The chain rule gives

$$
S(BA_f)\ge S(A)+\sum_{i:f_i=f}S(X_i)-E_f.
$$

Purity and subadditivity also give $S(BA_f)=S(DA_{1-f})\le S(D)+\sum_{i:f_i=1-f}S(X_i)$. Add the two comparisons. The individual tile entropies disappear, leaving

$$
S(A)\le S(D)+\tfrac12(E_0+E_1).
$$

Here $E_f$ denotes summed errors only. The [cancellation lemma](https://github.com/openai/math/blob/main/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/build/sections/10-geometry.tex#L26-L67) needs no details of the filter used to prove the hypotheses.

The geometry supplies a residual of size $O(|\partial A|)$ and scales $n_i$ with $\sum_i n_i^{-100}=O(|\partial A|)$. A [collar estimate](https://github.com/openai/math/blob/main/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/build/sections/08-scanner.tex#L808-L826) gives sublinear information and bounds the local volume and cut sizes. [Amplification](https://github.com/openai/math/blob/main/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/build/sections/09-amplification.tex#L261-L296) requires a further sublinear enlargement to make information outside the enlargement at most $C_M n^{-M}$. The order and clearance place the exterior and **all** preceding same-family tiles outside the enlarged region simultaneously. Taking $M=100$ gives the [last summation](https://github.com/openai/math/blob/main/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/build/sections/10-geometry.tex#L789-L857).

## How the global gap is used a second time

The PEPS argument applies collar amplification to a full-domain cut. There are then no crossing endpoints for a template to avoid. The [coarse estimate](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/02-information.tex#L90-L145) uniformly controls the information between a bounded collection of rectangles and a set farther than $u^\beta$ away, for some $\beta<1$ and scale $u$.

The [reset lemma](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/02-information.tex#L333-L360) converts $I(R:C)\le b$ into $I(R_0:C_0)\le L^{-p}$ when the two cores have depth at least a sufficiently large multiple of $1+b+\log L$. A constant cost per cell allowed to accumulate throughout the lattice would make this buffer too wide. A [cell bound](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/02-information.tex#L158-L188) and repeated resets in expanding annuli instead give a [tapered separation rule](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/02-information.tex#L635-L661). The distance can become small near a bounded number of junctions, with a logarithmic floor.

If $X$ and $E$ have negligible mutual information and a third party holds their purification, the reduced state is close to $\rho_X\otimes\rho_E$. The [splitting lemma](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/05-frames.tex#L352-L394) uses an isometry of that purifying system to implement an approximate tensor factorization. This is why ownership of the buffer is an explicit hypothesis. Mere separation in a drawing provides no such operation.

At a junction of radius $u=O(\log L)$ a brute force register has dimension $q^{O(\log^2L)}$, potentially superpolynomial. The [patch proposition](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/03-patches.tex#L24-L49) provides an orthogonal projector with error at most $L^{-p}$ on $\Omega$, decomposed into at most $CL^c$ inside choices. Their supports are nested and may have **different radii** between $u$ and $2u$. An inside vector is allowed to be complicated. Only its index must travel. [The distribution protocol](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/06-geometry.tex#L12-L53) arranges changes of ownership so that the lifetime number of nonprivate operations involving each party stays bounded, even though the hierarchy grows.

## How a density calculation avoids a Schmidt-rank cost

The [compression theorem](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/04-compression.tex#L132-L168) assumes polynomially many parties and gates, a bounded lifetime number of interactions per party, contractions, polynomially controlled expansions into allowed local operations, and polynomial physical output dimensions. It permits arbitrarily large private memories and normalized pair resources.

To see the role of the density, let the squared Schmidt coefficients of a ket and bra resource be $\lambda_a$ and $\mu_c$. With fresh standard circular complex Gaussians, estimate a slot coefficient by

$$
(\lambda_a\lambda_b\mu_c\mu_d)^{1/4}
\frac1k\sum_{j=1}^k g^{(j)}_{ac}\overline{g^{(j)}_{bd}} .
$$

The expectation imposes $a=b$ and $c=d$. For each sample the two endpoint factors separate. After centering, the covariance in the four indices is diagonal and the variance is $\sqrt{\lambda_a\lambda_b\mu_c\mu_d}/k$. See the [pairing calculation](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/04-compression.tex#L278-L337).

Summing these variances naively would reintroduce the large private dimensions. The paper instead expands around a subset of $s$ corrected positions. It bounds the contribution of expanding operations incident on the affected parties. The rest acts contractively. In the [decisive norm estimate](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/04-compression.tex#L505-L539), the block operator $O$ is contractive and the endpoint densities have trace one. Hence

$$
\|\widetilde R^{1/4} O R^{1/4}\|_2
\le \|\widetilde R^{1/4}\|_4\,\|O\|_\infty\,\|R^{1/4}\|_4\le1.
$$

The fourth powers recover traces. The factor for the fixed expansion is $k^{-s/2}$. Bounded lifetime participation limits the cost of enumerating choices to $Q(L)^s$ for a polynomial $Q$. For $N$ slots the sum is at most

$$
\left(1+Q(L)/\sqrt{k}\right)^N-1.
$$

Choosing $\sqrt k\ge 8NQ(L)/\epsilon$ suffices for inverse-polynomial $\epsilon$ and keeps $k$ polynomial. The [last realization](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/04-compression.tex#L540-L579) shares a sample label between each pair. No bound on sampled operator norms is required.

## Why one column suffices, even if every amplitude is tiny

The assembly gives $\|\sigma-|\Omega\rangle\langle\Omega|\|_1\le\eta<1$. The approximation $\sigma$ can fail to be Hermitian. Set $E=\sigma-|\Omega\rangle\langle\Omega|$ and $a_z=\langle\Omega|z\rangle$ in a product basis. Then

$$
\sum_z\|E|z\rangle\|^2\le\eta^2,\qquad \sum_z |a_z|^2=1.
$$

For some $a_z\ne0$ the corresponding error is at most $\eta |a_z|$. Divide by $a_z$ and normalize. Triangle inequality gives vector error at most $2\eta$. [Fixing one product column](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/07-assembly.tex#L67-L99) preserves every virtual dimension. Summing over an entangled input vector could add new virtual bonds.

Finally, an anchor at scale $2^j$ lies on a row whose coordinate has two-adic valuation $j-1$ when $j\ge1$. A horizontal grid edge thus sees only one such scale and boundedly many nearby anchors. Columns give the vertical counterpart. The [folding argument](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/07-assembly.tex#L122-L161) adds at most a factor four to congestion. A product of constantly many polynomial bond dimensions is still polynomial.

## A useful comparison for representation learning

Across a cut, a PEPS has Schmidt rank at most $\prod_{e\in\partial A}D_e$. The reverse construction needs compatible encodings, a total error budget and low congestion. The area-law proof supplies one cancellation and the PEPS proof supplies the other ingredients. In [the cut calculation](../derivations/cuts.md), one network and a sum of networks behave differently for another reason. The placement must be shared across all summands before taking their sum. In either direction, the first question for an application is which local choices must coexist in a single representation.

---

[All chapters](../README.md#reading-order) · [← 19 · Correlation with shared labels](correlation.md) · [23 · Packing and circuit bounds](compression.md) →
