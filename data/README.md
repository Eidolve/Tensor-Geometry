# Reading the source maps

The complete [official catalogue](https://github.com/openai/math/blob/main/CONTENTS.md) has a different purpose from the focused source maps. The catalogue records each title, family, PDF, build directory and line in the original list. Family numbers are assigned by OpenAI. The suffix in `379.1` is the paper's ordinal within the family in that list. The short keys in [focus.tsv](focus.tsv) are local reading aids.

## Trace an argument

Run from the root of this repository with Python 3.10 or later. All metadata queries work offline with the standard library.

```sh
python3 atlas.py papers --all "elliptic curves"
python3 atlas.py find "strict spectral comparison"
python3 atlas.py show euclidean@lem:spectral-comparison
python3 atlas.py show euclidean@21
python3 atlas.py find --in arithmetic --kind figure
python3 atlas.py cite adelic --from abc --lines
python3 atlas.py stats
```

A statement, its proof and an equation in that proof can each have a separate entry. A printed row number is one-based. Use a TeX label when available. For example, the hypothesis on modular flats occurs in [this statement](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2389). The construction by random signs starts in the [proof](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2393-L2417). The proof has an additional dependency on the two-error theorem.

## Read original blocks locally

Point the command at a checkout of [openai/math](https://github.com/openai/math). A checkout with only the selected build directories and the original CONTENTS.md suffices. No manuscript bodies are redistributed in the index.

```sh
python3 atlas.py show arithmetic@modular:thm:hyperedge --root /path/to/math
python3 atlas.py show arithmetic@79 --root /path/to/math
python3 tools/index_sources.py /path/to/math
```

The first two commands display source. The last regenerates the catalogue and per-paper JSON files. The reader edition follows the December 19 release of the [official collection](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/CONTENTS.md). Main-branch links track the public source. A later edit may move line numbers.

## Find an unlabelled argument

The source index is useful when you know a theorem name. If you remember a phrase from the middle of a proof, search the TeX itself. The default covers the 33 source maps. Use a catalogue ID to search any one manuscript. With `--all` the command visits all available build directories and reports both the number found and the total selected. It works with a partial checkout.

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
| [source/](source) | One JSON document per focused paper |

Each entry is the array `[kind, title, file, first_line, last_line, labels, references]`. File paths are relative to the original build directory. Lines are inclusive and one-based. References are zero-based indices into the same entry array. Untitled blocks are identified by their labels or locations. The extractor follows literal TeX input commands, strips comments, skips preamble declarations and resolves recognized label references. References in a numbered equation can also occur in the enclosing proof. Words such as “by the preceding argument” do not create an edge. An immediately following proof is shown for navigation only.

A citation is `[target_id, citing_file, line, locator]`. It records a reference occurrence, including repeated citations in different passages. The extractor resolves bibliography keys linked to the OpenAI collection, explicit cross-paper links in the rank paper and named adelic references in the monodromy paper. Some references are comparative or historical. Importing a theorem requires checking the cited paragraph.

For example, the introduction of the monodromy paper [points to consequences](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L210-L222). The Schanuel paper [cites a result from monodromy](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L180-L194). The two arrows in the citation graph have different logical roles.

