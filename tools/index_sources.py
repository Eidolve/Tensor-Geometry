"""Rebuild the OpenAI Math catalogue and reference locators from a local checkout."""
import argparse
import bisect
import csv
import html
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'
ENV = ('theorem|mainthm|maintheorem|schwarz|headline|lemma|proposition|corollary|claim|example|'
       'remark|definition|assumption|construction|concept|rankconjecture|proof|'
       'equation|align|alignat|subequations|gather|multline|figure|table|notation|convention')
TOKEN = re.compile(
    r'\\input\{(?P<input>[^}]+)\}|'
    r'\\(?P<head>(?:sub)*section|part|chapter)\*?\{(?P<title>(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}|'
    r'\\begin\{(?P<env>' + ENV + r')\}')
REF = re.compile(r'\\(?:[Cc]ref|ref|eqref|autoref|pageref|nameref|vref|figref)\*?\{([^{}]+)\}')
LABEL = re.compile(r'\\label\{([^{}]+)\}')
BIBITEM = r'\\(?:bibitem|refitem)\s*(?:\[[^\]]*\])?\{([^}]+)\}'
CITE = re.compile(r'\\[Cc]ite\w*\*?\s*((?:\[[^\]]*\]\s*)*)\{([^{}]+)\}')
LINK = re.compile(r'github.com/openai/math/blob/main/(preprints/[^/}\s]+)/')


def plain_title(title):
    title = re.sub(r'<sup>(.+?)</sup>', r'^(\1)', title)
    title = re.sub(r'<sub>(.+?)</sub>', r'_(\1)', title)
    return html.unescape(re.sub('</?i>', '', title)).strip()


def catalogue(contents):
    lines = contents.splitlines()
    counts = Counter()
    papers = {}
    for line_no, line in enumerate(lines, 1):
        m = re.search(r'\*\*(\d{3})\. (.*?)\*\*', line)
        if m:
            family, topic = int(m[1]), m[2]
        m = re.match(r'&emsp;\[(.*?)\]\((preprints/.*/[^/]+?\.pdf)\)', line)
        if m:
            counts[family] += 1
            path, pdf = m[2].rsplit('/', 1)
            key = f'{family:03d}.{counts[family]}'
            papers[key] = dict(id=key, title=plain_title(m[1]), family=family, topic=plain_title(topic),
                               path=path, pdf=pdf, line=line_no)
    with (DATA/'focus.tsv').open() as f:
        for p in csv.DictReader(f, delimiter='\t'):
            code = f"{int(p['family']):03d}.{p['paper']}"
            papers[code].update(key=p['key'], route=p['route'], chapters=p['chapters'].split())
    return list(papers.values())


def compact(s):
    s = re.sub(r'\\texorpdfstring\s*\{(?:[^{}]|\{[^{}]*\})*\}\s*\{([^{}]*)\}', r'\1', s)
    s = re.sub(r'\\(?:textbf|emph|textit|text|mathcal|mathrm|protect|texorpdfstring|ensuremath|mathsf|operatorname)\b', '', s)
    return ' '.join(s.translate(str.maketrans('~', ' ', r'{}$\%')).split())


def library_keys(files, ids):
    keys = {}
    for path, src in files.items():
        pat = r'@\w+\s*\{\s*([^\s,]+),' if path.endswith('.bib') else BIBITEM
        bits = re.split(pat, src)
        for key, entry in zip(bits[1::2], bits[2::2]):
            for path in LINK.findall(entry):
                if path in ids:
                    keys[key] = ids[path]
    return keys


def citations(s, source, keys):
    for m in CITE.finditer(s):
        for key in m[2].split(','):
            if key.strip() in keys:
                yield m.start(), keys[key.strip()], ' '.join(m[1].replace('~', ' ').split())
    for m in re.finditer(r'\\hyperlink\{cite\.([^}]+)\}\{([^{}]+)\}', s):
        if m[1] in keys:
            yield m.start(), keys[m[1]], m[2]
    if source == 'monodromy':
        for m in re.finditer(r'\\Adelic(?:Ref|Eq)\{([^{}#]+)\}\{([^{}]+)\}', s):
            yield m.start(), '382.2', m[2]


def environment_ends(text):
    """Match each opening to its own end, even inside another proof."""
    levels = defaultdict(list)
    ends = {}
    for m in re.finditer(r'\\(begin|end)\{(' + ENV + r')\}', text):
        cmd, name = m.groups()
        if cmd == 'begin':
            levels[name].append(m.start())
        elif levels[name]:
            ends[levels[name].pop()] = m.start()
    return ends


def extract(base, paper, ids):
    files = {p.relative_to(base).as_posix(): re.sub(r'(?<!\\)%[^\n]*', '', p.read_text())
             for p in sorted(base.rglob('*')) if p.suffix in ('.tex', '.bib')}
    # The Artin paper uses short environment names. Normalize the delimiters
    # before pairing or assigning nested labels, keeping every line break.
    if paper['key'] == 'artin':
        aliases = dict(thm='theorem', prop='proposition', cor='corollary', rem='remark')
        files = {name: re.sub(r'(\\(?:begin|end)\{)(thm|prop|cor|rem)\}',
                              lambda m: m[1] + aliases[m[2]] + '}', src)
                 for name, src in files.items()}
    keys = library_keys(files, ids)
    entries, cites, visits = [], [], set()
    payload = {'entries': entries, 'citations': cites}

    entry = next(f for f, s in files.items() if r'\begin{document}' in s)
    base_dir = Path(entry).parent

    def visit(name):
        if name in visits:
            return
        visits.add(name)
        s = files[name]
        lines = [m.start() for m in re.finditer('\n', s)]
        def line(pos):
            return 1 + bisect.bisect_left(lines, pos)

        if r'\begin{document}' in s:
            pos = s.index(r'\begin{document}')
            s = ' ' * pos + s[pos:]
        for pos, target, locator in citations(s, paper['key'], keys):
            cites.append([target, name, line(pos), locator])
        ends = environment_ends(s)
        for t in TOKEN.finditer(s):
            if t['input']:
                sub = t['input']
                visit((base_dir / (sub if sub.endswith('.tex') else sub+'.tex')).as_posix())
                continue
            kind = t['env'] or t['head']
            start = t.start()
            if t['head']:
                title = compact(t['title'])
                label = re.match(r'\s*\\label\{([^}]+)\}', s[t.end():t.end()+240])
                entries.append([kind, title, name, line(start), line(t.end()),
                                [label[1]] if label else [], []])
                continue
            end = ends[start]
            body = s[t.end():end]
            title = re.match(r'\s*\[((?:[^\[\]]|\[[^\]]*\]){1,260})\]', body)
            scope = body
            if kind not in ('equation','align','multline','figure','table'):
                scope = re.sub(r'\\begin\{(equation|align|alignat|subequations|gather|multline|figure|table)\}.*?\\end\{\1\}', '', body, flags=re.S)
            labels = list(dict.fromkeys(LABEL.findall(scope)))
            refs = [v.strip() for names in REF.findall(body) for v in names.split(',')]
            entries.append([kind, compact(title[1]) if title else '', name, line(start),
                            line(end), labels, refs])

    visit(entry)
    label_map = {label: j for j, row in enumerate(entries) for label in row[5]}
    # Outer proofs can contain labelled results. The last opening enclosing a
    # given label is its most specific owner. Lookup and references must agree.
    for j, row in enumerate(entries):
        row[5] = [label for label in row[5] if label_map[label] == j]
        row[6] = list(dict.fromkeys(label_map[t] for t in row[6] if t in label_map and label_map[t] != j))
    cites.sort(key=lambda x: (x[1], x[2]))
    return payload


def array(rows):
    return '[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in rows) + '\n]'


def build(root):
    cat = catalogue((root / 'CONTENTS.md').read_text())
    ids = {p['path']: p['id'] for p in cat}
    (DATA / 'catalog.json').write_text(array(cat) + '\n')
    (DATA / 'source').mkdir(exist_ok=True)
    for p in cat:
        if 'key' not in p:
            continue
        data = extract(root / p['path'] / 'build', p, ids)
        path = DATA / 'source' / (p['key'] + '.json')
        path.write_text('{\n"entries":' + array(data['entries']) + ',\n"citations":' + array(data['citations']) + '\n}\n')
        print(p['id'], p['key'], len(data['entries']), len(data['citations']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout', type=Path, help='Root directory of openai/math')
    build(parser.parse_args().checkout)

