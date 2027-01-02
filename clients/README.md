# Query a proof or compute a bound

The [SQLite edition](../data/research.sqlite) and the [offline reader](../web/Tensor-Geometry-Reader.html) both contain the paper maps and the documented proof steps. Each works on its own. Run the commands below from the repository root.

| Question | Entry point | Result |
|---|---|---|
| Which theorem uses this estimate? | [TypeScript](atlas.mts) or SQL | Incoming ingredients, consequences, conditions and source lines |
| Which paragraph contains this phrase? | [Local text index](passages.mts) | Ranked TeX paragraphs, source links and the enclosing block where known |
| What is the original statement? | [Python](../atlas.py) | One TeX environment and the local references in both directions |
| How much rank is needed modulo a prime power? | [Python and SymPy](../compute/matrix_precision.py) | Exact finite-power ranks and limiting local precision rates |
| What does a given planar placement cost? | [C11](../compute/geometry.h) and [C++17](../compute/example.cpp) | Normalized width, logarithmic value and overlap bound |
| How well can two competing pairings reproduce a third? | [C++17 with GMP](../compute/pairings.cpp) | Exact least-squares optimum for fixed rational first factors |
| What is the strongest placement for three terminals? | [Rust](../compute/triangle.rs) | A minimizing triangle, upper bound and numerical optimality gap |

## Which papers explicitly cite the theorem for a prescribed functional?

A named reference can identify a theorem even if the author uses it only as background. A proof step supplies a separate description of how an input enters.

```sh
python3 atlas.py cite atc-i@theorem:2.2 --from atc-vii --lines
node clients/atlas.mts euclidean@35 atc-i@thm:main
```

The first command resolves a printed number. To find every indexed occurrence naming that theorem, join the same statement through its TeX label.

```sql
SELECT c.paper, c.qualifier, p.tex || '/' || c.file || '#L' || c.line AS passage
FROM locator l
JOIN named_citation n ON n.target = l.block
JOIN citation c ON c.id = n.occurrence
JOIN paper p ON p.key = c.paper
WHERE l.ref = 'atc-i@thm:price'
ORDER BY c.paper, c.line;
```

## A result with several inputs

Use Node.js 24. Both TypeScript entry points run directly using the built-in SQLite module. With one argument the first command prints a theorem and its immediate neighbors. With two arguments the program returns a shortest chain of documented uses as JSON.

```sh
node clients/atlas.mts peps@thm:main
node clients/atlas.mts area@thm:area peps@thm:main
node clients/atlas.mts arithmetic@thm:code-cut monodromy@thm:period-orbit
```

The middle query has five steps. Follow it from the area bound to the entropy input, then ask for the other inputs to `peps@144`. A second argument enters through a different estimate on buffers. Both are needed in the [construction](../notes/peps.md). A missing path returns `null`. An empty path means the two locations coincide.

```ts
import { Atlas } from "./clients/atlas.mts";

const atlas = new Atlas();
try {
  const {inputs} = atlas.adjacent("peps@144");
  for (const step of inputs) {
    const ingredient = atlas.get(step.source);
    console.log(ingredient.url, step.condition, step.passage);
  }
} finally {
  atlas.close();
}
```

A passage link points to the *application*. The input's own URL points to the statement being applied. The reader uses these same two links. TeX labels such as `area@thm:area` remain useful if adding an earlier entry changes a row number.

## SQL from any language

Open `data/research.sqlite` read-only. This query starts at the buffer estimate, follows one proof use and gives the statement and the line where the estimate is applied.

```sql
SELECT a.ref, a.title, s.target, s.application, s.condition,
       a.url AS statement, s.passage
FROM locator AS l
JOIN location AS a ON a.id = l.block
JOIN step AS s ON s.source = a.ref
WHERE l.ref = 'area@prop:collar'
ORDER BY s.target;
```

Use `paper.id` for the full catalogue and `paper.key` for mapped works. `location` provides block-level source links. `step` joins both ends of a proof use. `mention` and `citation` run in the opposite direction, from the referring block or paper to the cited one. See the [relation definitions](../data/README.md). For the formalization, join `lean_family` to `lean` on `module` to reach the corresponding statement and declaration links. A family link does not identify a particular informal theorem with a Lean declaration.

## Which proof of BSD uses the elliptic leading coefficient?

```sh
node clients/atlas.mts euclidean@35 number-bsd@6
node clients/atlas.mts sac-ii@ad:product number-bsd@10
node clients/atlas.mts strong-bsd@main:domain number-bsd@10
node clients/atlas.mts number-bsd@thm:bsd
```

The first command follows a tensor estimate into the geometric isogeny proof. The next two enter the proof by zeta residues through the product formula and through harmonicity. The last lists the ingredients at the main statement. The two proof blocks have different inputs. [Chapter 29](../notes/leading-term.md) reconstructs both. To see precisely where the statement in V is used, query `strong-bsd@8` for harmonicity or `strong-bsd@2` for the elliptic formula.

## Full-text retrieval from original TeX

Point the builder at an [OpenAI Math](https://github.com/openai/math) checkout and choose a **new local file**. A partial checkout works. The command reports the number of available manuscripts, files and paragraphs. It considers all 821 catalogue entries, including the titles outside the proof maps. The local database contains the supplied TeX and stays on your machine.

```sh
node clients/passages.mts build /path/to/math /tmp/passages.sqlite
node clients/passages.mts search /tmp/passages.sqlite '"modular approximation of shared labels"'
node clients/passages.mts search /tmp/passages.sqlite 'NEAR("mean width" "price", 30)'
```

For the December 31 collection the full build here indexed 821 manuscripts, 8,185 TeX files and 430,866 paragraphs. This is a text search across the catalogue. The detailed maps cover 103 manuscripts. Original TeX labels and author terms such as `price` are useful search keys even when the [guide](../notes/notation.md) uses a mathematical description.

The first search locates `arithmetic@70` at line 2030 of `main.tex`. Search uses SQLite FTS5 over blank-line-delimited paragraphs, including source commands and comments. Whitespace and punctuation separate terms. The line points to the first highlighted token in each matching paragraph. The innermost indexed block at that line supplies `ref`. A null reference leaves the file and line usable. For a literal phrase including TeX punctuation use `atlas.py text`.

```sh
python3 atlas.py show arithmetic@70 --root /path/to/math
python3 atlas.py text --all --root /path/to/math 'shared labels'
```

## Reproduce the network calculation

Follow the [native build commands](../compute/README.md). The C interface borrows arrays from the caller. The Rust program accepts arbitrary groups of triangle budgets on standard input. It computes a log sum and a tangent-plane lower estimate without materializing the individual networks. The [derivation](../derivations/cuts.md) explains why the same placement has to work for every branch.

## Rebuild from the source tables

The prebuilt database needs no Python installation. To rebuild it, run `python3 tools/database.py` from the repository root. The [schema and builder](../tools/database.py) use only the standard library. When changing the selection of papers, first [rebuild the source maps](../data/README.md#read-original-blocks-locally) from the matching checkout. The [reader builder](../tools/reader.py) consumes the same tables directly. The [reading order](../web/contents.tsv) supplies paths and collection names to both builders. Only the source tables supply edges of the proof graph.
