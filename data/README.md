# Reading the source maps

The complete [official catalogue](https://github.com/openai/math/blob/main/CONTENTS.md) has a different purpose from the focused source maps. The catalogue records each title, family, PDF, TeX directory and line in the original list. Family numbers are assigned by OpenAI. The suffix in `379.1` is the paper's ordinal within the family in that list. The short keys in [focus.tsv](focus.tsv) are local reading aids.

## Which way does an arrow point?

| Relation | Direction | What a reader can infer |
|---|---|---|
| `mention` | Enclosing block → referenced block | A TeX command names a label in the same paper. The label resolves to the innermost indexed owner. |
| `citation` | Citing paper → cited paper | A particular passage cites another paper. The 23,370 hits involve 692 ordered pairs. Six hits point to catalogue-only paper 242.1. |
| `named_citation` | Occurrence → block | A specific theorem, lemma or other statement is identified by kind and printed number. 9,201 links come from 8,135 occurrences in family 389. |
| `proof_use` | Input → result using it | A specific step uses the input under a stated condition. Both endpoints and the actual passage are available. |

The proof graph covers 428 selected uses involving 103 papers. Each row gives an application and its local condition. A path can require other inputs at every step. The five source tables cover [geometry and computation](euclidean.tsv), [arithmetic](arithmetic.tsv), [companion arguments](companions.tsv), [cohomology and leading terms](cohomology.tsv) and [the arithmetic tensor curve](curve.tsv). Query them together through the [SQLite and TypeScript interfaces](../clients/README.md). The sources use TeX labels where possible. Numerical locations follow the order of the current map.

The `page` table identifies each essay by name, collection and file path. The `chapter` relation links a paper to an exposition or a worked consequence. Only cited manuscript passages can be endpoints of `proof_use`. The research map lives in [its own directory](../research/README.md).

```sql
SELECT p.kind, p.title, p.path FROM chapter AS c
JOIN page AS p ON p.name=c.name WHERE c.paper='atc-i' ORDER BY p.kind, p.title;
```

## Trace an argument

Run from the root of this repository with Python 3.10 or later. All metadata queries work offline with the standard library.

```sh
python3 atlas.py papers --all "elliptic curves"
python3 atlas.py find "strict spectral comparison"
python3 atlas.py show euclidean@lem:spectral-comparison
python3 atlas.py show euclidean@21
python3 atlas.py find --in arithmetic --kind figure
python3 atlas.py cite adelic --from abc --lines
python3 atlas.py show sac-iii@pf:finite
python3 atlas.py cite sac-iii --from sac-iv
python3 atlas.py stats
```

A statement, its proof and an equation in that proof can each have a separate entry. A printed row number is one-based. Use a TeX label when available. For example, the hypothesis on modular flats occurs in [this statement](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2389). The construction by random signs starts in the [proof](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2393-L2417). The proof has an additional dependency on the two-error theorem.

## Read original blocks locally

Point the command at a checkout of [openai/math](https://github.com/openai/math). A checkout with only the selected source directories and the original CONTENTS.md suffices. No manuscript bodies are redistributed in the index.

```sh
python3 atlas.py show arithmetic@modular:thm:hyperedge --root /path/to/math
python3 atlas.py show arithmetic@79 --root /path/to/math
python3 tools/index_sources.py /path/to/math
```

The first two commands display source. The last regenerates the catalogue and per-paper JSON files. The reader edition follows the December 31 release of the [official collection](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/CONTENTS.md). Main-branch links track the public source. A later edit may move line numbers.

## Find an unlabelled argument

The source index is useful when you know a theorem name. If you remember a phrase from the middle of a proof, search the TeX itself. The default covers the 103 source maps. Use a catalogue ID to search any one manuscript. With `--all` the command visits all available source directories and reports both the number found and the total selected. It works with a partial checkout.

```sh
python3 atlas.py text "modular approximation of shared labels" --in arithmetic --root /path/to/math
python3 atlas.py text "spectral flat" --all --root /path/to/math
```

Search is case insensitive and crosses line breaks. Macros, comments and spaces inside TeX commands are still visible. A missing literal phrase does not exclude an argument written with different notation.

## Structure

| File | Contents |
|---|---|
| [catalog.json](catalog.json) | One object per manuscript, linking the catalogue to the focus keys |
| [focus.tsv](focus.tsv) | Paper selection, routes and chapter links |
| [cohomology.tsv](cohomology.tsv) | Selected proof uses in the construction of arithmetic sections, BSD and individual twists |
| [curve.tsv](curve.tsv) | Selected arguments connecting Euclidean prices, section costs, completed divisors, reciprocity and volumes |
| [source/](source) | One JSON document per focused paper |

Each entry is the array `[kind, title, file, first_line, last_line, labels, references]`. File paths are relative to the directory given by `tex` in the catalogue. Lines are inclusive and one-based. References are zero-based indices into the same entry array. Untitled blocks are identified by their labels or locations. The extractor follows literal TeX input commands, strips comments, skips preamble declarations and resolves recognized label references. References in a numbered equation can also occur in the enclosing proof. Words such as “by the preceding argument” do not create an edge. An immediately following proof is shown for navigation only.

A citation starts with `[target_id, citing_file, line, locator]`. An optional fifth field lists **one-based** positions of recognized statements in the target manuscript. For family 389 the extractor follows the section counter and the shared theorem counter, including definitions, remarks and hypotheses when numbered. It resolves a printed reference only when its kind and number agree. Bare section numbers, ranges and implicit continuations can leave targets unspecified. A numbered locator such as `atc-i@theorem:2.2` refers to the same block as `atc-i@thm:price`.

```sh
python3 atlas.py show atc-i@theorem:2.2 --root /path/to/math
python3 atlas.py cite atc-i@thm:price --from atc-vii --lines
```

The first command works even when the source file is too large for a web preview. Family 389 keeps the TeX beside each PDF in a separate volume directory. Earlier manuscripts generally use a `build/` subdirectory.

Repeated references in different passages give separate rows. The extractor resolves bibliography keys linked to the OpenAI collection, explicit cross-paper links in the rank paper and named adelic references in the monodromy paper. Some references are comparative or historical. Importing a theorem requires checking the cited paragraph.

For example, the introduction of the monodromy paper [points to consequences](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L210-L222). The Schanuel paper [cites a result from monodromy](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L180-L194). The two arrows in the citation graph have different logical roles.

