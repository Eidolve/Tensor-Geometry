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
       'remark|definition|assumption|construction|concept|hypothesis|finitepencils|rankconjecture|proof|'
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
                               path=path, pdf=pdf, line=line_no,
                               tex=path if family == 389 else path + '/build')
    with (DATA/'focus.tsv').open() as f:
        for p in csv.DictReader(f, delimiter='\t'):
            code = f"{int(p['family']):03d}.{p['paper']}"
            papers[code].update(key=p['key'], route=p['route'], chapters=p['chapters'].split())
    return list(papers.values())


def compact(s):
    s = re.sub(r'\\texorpdfstring\s*\{(?:[^{}]|\{[^{}]*\})*\}\s*\{([^{}]*)\}', r'\1', s)
    s = re.sub(r'\\(?:textbf|emph|textit|text|mathcal|mathrm|protect|texorpdfstring|ensuremath|mathsf|operatorname)\b', '', s)
    return ' '.join(s.translate(str.maketrans('~', ' ', r'{}$\%')).split())


# Bibliographies in the curve series use working titles that predate the
# published directories. Other entries identify their volume by number.
CURVE_NAMES = {
    'I': 'The-arithmetic-tensor-curve-and-the-zeros-of-Euler-products',
    'III': 'Local-symmetries-of-the-arithmetic-tensor-curve',
    'IV': 'Completed-Euler-products-and-short-time-intersections-on-the-arithmetic-tensor-curve',
    'V': 'Weight-monodromy-and-Frobenius-semisimplicity-from-one-coefficient-prime',
    'VI': 'Geometric-reciprocity-on-the-arithmetic-tensor-curve',
    'VII.A': 'Lattice-modifications-and-spaces-of-sections-on-the-arithmetic-tensor-curve',
    'VII.B': 'Specialization-of-section-maps-on-the-arithmetic-tensor-curve',
    'VII': 'The-grand-Riemann-hypothesis-and-the-generalized-Ramanujan-conjecture',
    'VIII': 'Langlands-reciprocity-and-functoriality-for-general-linear-groups-over-number-fields',
    'IX': 'Logarithmic-connections-on-the-arithmetic-tensor-curve',
    'X.A': 'Simple-connectivity-of-the-Weil-kernel-of-the-arithmetic-tensor-curve',
    'X': 'The-canonical-Langlands-group-and-its-local-maps',
    'XI': 'Selmer-groups-and-the-multiplicity-of-a-central-zero',
    'XII': 'Central-orders-and-Bloch-Kato-Selmer-groups',
    'XIV': 'Heights-and-harmonic-forms-on-the-arithmetic-tensor-curve',
    'XV': 'Leading-terms-and-arithmetic-volumes-for-abelian-varieties',
    'XV.A': 'Signed-special-values-of-Artin-L-functions',
    'XV.B': 'Individual-periods-and-signed-leading-terms',
    'XVI': 'Selmer-classes-on-the-original-variety',
    'XVI.A': 'The-least-higher-Chow-degree-of-an-extension',
    'XVI.C': 'Higher-cycles-on-products-of-elliptic-curves',
    'XVII': 'Abelian-varieties-in-the-Fontaine-Mazur-conjecture',
    'XIX': 'Nonlinear-Poisson-summation-and-transfer-on-automorphic-forms',
}
COUNTED = {'theorem', 'definition', 'lemma', 'proposition', 'corollary',
           'notation', 'example', 'remark', 'hypothesis'}


def curve_numbers(entries):
    """The 39 preambles share one section-local counter for these environments."""
    section = number = 0
    for row in entries:
        if row[0] == 'section':
            section += 1
            number = 0
        elif row[0] in COUNTED:
            number += 1
            row[5].append(f'{row[0]}:{section}.{number}')


def library_keys(files, ids, curve=False):
    keys = {}
    for path, src in files.items():
        pat = r'@\w+\s*\{\s*([^\s,]+),' if path.endswith('.bib') else BIBITEM
        bits = re.split(pat, src)
        for key, entry in zip(bits[1::2], bits[2::2]):
            if curve:
                article = re.search(r'\\articleid\{([^}]+)\}', entry)
                volume = re.search(r'arithmetic tensor curve,\s*(?:Paper[\s~]+)?([IVX]+(?:\.[A-D])?)(?=[,~\s])',
                                   ' '.join(entry.split()), re.I)
                if article:
                    target = 'preprints/' + article[1]
                elif volume and 'OpenAI' in entry:
                    target = 'curve/' + volume[1]
                else:
                    target = LINK.search(entry)
                    target = target[1] if target else None
                if target in ids:
                    keys[key] = ids[target]
                continue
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
    if paper['family'] == 389:
        # Preserve every newline when dropping the short table-of-contents title.
        heading = re.compile(r'(\\(?:sub)*section\*?)\[([^\]]+)\]')
        files = {name: heading.sub(lambda m: m[1] + '\n' * m[2].count('\n'), src)
                 for name, src in files.items()}
    keys = library_keys(files, ids, paper['family'] == 389)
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
    if paper['family'] == 389:
        curve_numbers(entries)
    cites.sort(key=lambda x: (x[1], x[2]))
    return payload


def array(rows):
    return '[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in rows) + '\n]'


# A named citation gives a location, even if it only compares two results.
# Resolve explicit singular references. Never expand ranges or infer a proof use.
PRINTED = re.compile(r'\b(' + '|'.join(sorted(COUNTED)) + r')\s*(\d+\.\d+)(?![\d.]|\w)', re.I)


def link_statements(maps):
    targets = {}
    for code, data in maps.items():
        for n, row in enumerate(data['entries'], 1):
            if row[0] in COUNTED:
                targets[code, row[5][-1]] = n
    for data in maps.values():
        for citation in data['citations']:
            refs = []
            for kind, num in PRINTED.findall(citation[3]):
                target = targets.get((citation[0], kind.lower() + ':' + num))
                if target and target not in refs:
                    refs.append(target)
            if refs:
                citation.append(refs)


def build(root):
    cat = catalogue((root / 'CONTENTS.md').read_text())
    ids = {p['path']: p['id'] for p in cat}
    for p in cat:
        if p['family'] == 389:
            volume = Path(p['path']).name
            ids['curve/' + volume] = p['id']
            if volume in CURVE_NAMES:
                ids['preprints/' + CURVE_NAMES[volume] + '-December-30-2026'] = p['id']
    (DATA / 'catalog.json').write_text(array(cat) + '\n')
    (DATA / 'source').mkdir(exist_ok=True)
    maps = {}
    for p in cat:
        if 'key' not in p:
            continue
        maps[p['id']] = extract(root / p['tex'], p, ids)
    link_statements({k: v for k, v in maps.items() if k.startswith('389.')})
    for p in cat:
        if p['id'] not in maps:
            continue
        data = maps[p['id']]
        path = DATA / 'source' / (p['key'] + '.json')
        path.write_text('{\n"entries":' + array(data['entries']) + ',\n"citations":' + array(data['citations']) + '\n}\n')
        print(p['id'], p['key'], len(data['entries']), len(data['citations']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout', type=Path, help='Root directory of openai/math')
    build(parser.parse_args().checkout)

