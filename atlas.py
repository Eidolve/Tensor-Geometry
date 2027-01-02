#!/usr/bin/env python3
"""Navigate papers, source labels, citations and local TeX without an external service."""
import argparse
import bisect
import re
import json
from collections import Counter
from pathlib import Path

HOME = Path(__file__).resolve().parent
DATA = HOME / "data"
UPSTREAM = "https://github.com/openai/math/blob/main/"
CATALOG = json.loads((DATA / "catalog.json").read_text())
BY_ID = {p["id"]: p for p in CATALOG}
FOCUS = {p["key"]: p for p in CATALOG if "key" in p}


def source(p):
    return json.loads((DATA / "source" / (p["key"] + ".json")).read_text())


def src(p, name, start, end=None):
    return f"{UPSTREAM}{p['tex']}/{name}#L{start}" + (f"-L{end}" if end else "")


def identity(p):
    return f"{p['id']}  {p.get('key', '')}  {p['title']}"


def resolve(key):
    p = FOCUS.get(key, BY_ID.get(key))
    if p is None:
        raise SystemExit(f"Unknown paper {key!r}. Use 'papers' for names and IDs.")
    return p


def matches(text, term):
    return all(x in text.casefold() for x in term.casefold().split())


def label(row):
    return row[1] or " ".join(row[5]) or f"{row[2]} L{row[3]}"


def locator(key, num, row):
    return f"{key}@{num+1}  {row[0]}  {label(row)}  {' '.join(row[5]) if row[1] else ''}".strip()


def selected(scope):
    if not scope:
        return FOCUS.values()
    p = resolve(scope)
    if "key" not in p:
        raise SystemExit("This title is in the catalogue only. Use 'papers --all'.")
    return [p]


def read_entry(token):
    key, _, ref = token.partition("@")
    p, = selected(key)
    if not ref:
        raise SystemExit("Select an entry, e.g. euclidean@lem:spectral-comparison")
    rows = source(p)["entries"]
    if ref.isdigit():
        if 0 < int(ref) <= len(rows):
            return p, rows, int(ref)-1
    else:
        for n, row in enumerate(rows):
            if ref in row[5]:
                return p, rows, n
    raise SystemExit(f"No source label or one-based row {ref!r} in {key}")


def show(token, root):
    p, rows, i = read_entry(token)
    row = rows[i]
    name, lo, hi = row[2:5]
    print(identity(p))
    print(locator(p["key"], i, row))
    print(src(p, name, lo, hi))
    for j in row[6]:
        print("  quotes label in", locator(p["key"], j, rows[j]))
    for j, r in enumerate(rows):
        if i in r[6]:
            print("  cited from", locator(p["key"], j, r))
    if i+1 < len(rows) and rows[i+1][0] == "proof" and rows[i+1][2] == name:
        print("  next proof environment", locator(p["key"], i+1, rows[i+1]))
    if root:
        buf = (root / p["tex"] / name).read_text().splitlines()
        for k in range(lo-1, hi):
            print(f"{k+1:6d}  {buf[k]}")


def passages(root, phrase, scope, all_papers):
    """Find a phrase across TeX line breaks, without copying manuscripts into the index."""
    words = phrase.split()
    if not words:
        raise SystemExit("Supply a phrase to look up.")
    needle = re.compile(r'\s+'.join(map(re.escape, words)), re.I)
    papers = [resolve(scope)] if scope else CATALOG if all_papers else FOCUS.values()
    count = hits = 0
    for p in papers:
        folder = root / p['tex']
        paths = sorted(folder.rglob('*.tex'))
        if not paths:
            continue
        count += 1
        for path in paths:
            name = path.relative_to(folder).as_posix()
            text = path.read_text()
            offsets = [m.start() for m in re.finditer('\n', text)]
            for m in needle.finditer(text):
                first = bisect.bisect_left(offsets, m.start()) + 1
                last = bisect.bisect_left(offsets, m.end()-1) + 1
                before = offsets[first-2]+1 if first > 1 else 0
                after = offsets[last-1] if last <= len(offsets) else len(text)
                fragment = text[max(before, m.start()-110):min(after, m.end()+110)]
                print(p.get('key', p['id']), src(p, name, first, last))
                print(" ", ' '.join(fragment.split()))
                hits += 1
    print(f"{hits} occurrences across {count} available source directories out of {len(papers)} selected.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="command", required=True)
    papers = sub.add_parser("papers", help="Look up a phrase, paper key or family number")
    papers.add_argument("phrase", nargs="?", default="")
    papers.add_argument("--all", action="store_true", help="Include catalogue-only titles")
    find = sub.add_parser("find", help="Search titles, files and labels of source environments")
    find.add_argument("phrase", nargs="?", default="")
    find.add_argument("--in", dest="scope", metavar="PAPER")
    find.add_argument("--kind", help="For example, theorem, lemma, proof, equation, figure")
    entry = sub.add_parser("show", help="Locate an entry and follow references in either direction")
    entry.add_argument("token", help="key@label or key@one-based-row")
    entry.add_argument("--root", type=Path, help="Read the TeX block from an openai/math checkout")
    citations = sub.add_parser("cite", help="Look up citations to a paper or a specific numbered result")
    citations.add_argument("target", help="Paper key or catalogue ID")
    citations.add_argument("--from", dest="citing", metavar="PAPER")
    citations.add_argument("--lines", action="store_true")
    seek = sub.add_parser("text", help="Locate a literal phrase in local TeX, including unlabelled arguments")
    seek.add_argument("phrase")
    seek.add_argument("--root", type=Path, required=True, help="An openai/math checkout")
    area = seek.add_mutually_exclusive_group()
    area.add_argument("--in", dest="scope", metavar="PAPER")
    area.add_argument("--all", action="store_true", help="Search every available catalogue paper")
    sub.add_parser("stats", help="Count indexed environments and references")
    args = ap.parse_args()
    if args.command == "text":
        passages(args.root, args.phrase, args.scope, args.all)
    elif args.command == "papers":
        for p in CATALOG if args.all else FOCUS.values():
            if matches(identity(p) + " " + p["topic"], args.phrase):
                print(identity(p), UPSTREAM+p["path"]+"/"+p["pdf"], sep="\n  ")
    elif args.command == "find":
        for p in selected(args.scope):
            for n, row in enumerate(source(p)["entries"]):
                text = locator(p["key"], n, row)
                if matches(text + " " + row[2], args.phrase) and (not args.kind or row[0] == args.kind):
                    print(text, src(p, *row[2:5]), sep="\n  ")
    elif args.command == "show":
        show(args.token, args.root)
    elif args.command == "cite":
        key, sep, _ = args.target.partition('@')
        target = resolve(key)
        number = read_entry(args.target)[2] + 1 if sep else None
        if number and target["family"] != 389:
            raise SystemExit("Statement-level citation lookup covers family 389. Use the paper key alone.")
        for p in selected(args.citing):
            hits = [r for r in source(p)["citations"] if r[0] == target["id"]
                    and (not number or (len(r) == 5 and number in r[4]))]
            if hits:
                print(f"{p['key']} -> {target.get('key',target['id'])}   {len(hits)} occurrences")
                if args.lines:
                    for _, file, i, note, *_ in hits:
                        print(" ", src(p, file, i), note)
    else:
        data = [source(p) for p in FOCUS.values()]
        kinds = Counter(r[0] for x in data for r in x["entries"])
        print(len(CATALOG), "titles in", len({p["family"] for p in CATALOG}), "families")
        print(len(FOCUS), "source maps with", sum(kinds.values()), "entries")
        print(sum(len(r[6]) for x in data for r in x["entries"]), "internal references")
        print(sum(len(x["citations"]) for x in data), "citation occurrences")
        for k in sorted(kinds):
            print(f"  {k:18} {kinds[k]}")


if __name__ == "__main__":
    main()
