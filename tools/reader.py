"""Assemble a self-contained reader from the GitHub edition, TeX index and diagrams."""
import argparse
import concurrent.futures
import json
import re
import subprocess
import textwrap
from database import read_graph
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GIT = "https://github.com/Eidolve/Tensor-Geometry/blob/main/"
LINK = re.compile(r'\[([0-9]{2}) · ([^\]]+)\]\((notes/[\w-]+\.md)\)')
NODE = r'(\w+)(?:\["([^"]+)"\])?'
EDGE = re.compile(NODE + r' -->\s*(?:\|"([^"]+)"\| )?' + NODE)


def diagram(source):
    """Render the labelled directed edges used by the chapters as native SVG."""
    dot = ['digraph g {', 'graph [bgcolor="transparent" nodesep=.22 ranksep=.46 pad=.12]',
           'node [fontname="Arial" shape=box fontsize=12 color="#abc6bd" style="rounded,filled" fillcolor="#f0f6f4" fontcolor="#114942" margin=".14,.1"]',
           'edge [fontname="Arial" fontsize=10 color="#71918e" fontcolor="#476362" arrowsize=.65]']
    for line in source.splitlines()[1:]:
        if not line.strip():
            continue
        a, first, label, b, second = EDGE.fullmatch(line.strip()).groups()
        for name, word in ((a, first), (b, second)):
            if word:
                dot.append(f'{name} [label={json.dumps(textwrap.fill(word, 23), ensure_ascii=False)}]')
        dot.append(f'{a} -> {b} [label={json.dumps(label or "")}]')
    raw = subprocess.check_output(['dot', '-Tsvg'], input='\n'.join(dot + ['}']), text=True)
    return '<div class="graph">' + raw[raw.index('<svg '):].strip() + '</div>'


def render(item):
    num, title, path, section = item
    p = ROOT / path
    key = p.stem if path.startswith('notes/') else 'formal'
    text = p.read_text().split('\n---\n\n[All chapters]')[0]
    graphs = []

    def marker(m):
        graphs.append(diagram(m[1]))
        return f'<div>FIG{len(graphs)}</div>'

    text = re.sub(r'\x60{3}mermaid\n(.*?)\x60{3}', marker, text, flags=re.S)
    body = subprocess.check_output(['pandoc', '-f', 'markdown+tex_math_dollars-smart',
                                    '-t', 'html5', '--mathml', '--wrap=none'], input=text, text=True)
    for j, svg in enumerate(graphs, 1):
        body = re.sub(rf'<div>\s*FIG{j}\s*</div>', lambda _: svg, body)
    def links(m):
        href = m[1]
        if href.startswith('https://'):
            return f'target="_blank" rel="noopener" href="{href}"'
        if href.startswith('#'):
            return f'href="#c/{key}/{href[1:]}"'
        path, sep, anchor = href.partition('#')
        dest = (p.parent / path).resolve().relative_to(ROOT)
        if dest.parent.name == 'notes' and dest.suffix == '.md':
            suffix = '/' + anchor if sep else ''
            return f'href="#c/{dest.stem}{suffix}"'
        if dest.as_posix() == 'formal/README.md':
            return f'href="#c/formal{"/" + anchor if sep else ""}"'
        return f'href="{GIT}{dest.as_posix()}{sep}{anchor}" target="_blank" rel="noopener"'
    body = re.sub(r'href="([^"]+)"', links, body)
    body = re.sub(r'<math display="inline".*?</math>', lambda m: '<span class="math inline">'+m[0]+'</span>', body, flags=re.S)
    body = body.replace('<table','<div class="grid"><table').replace('</table>','</table></div>')
    return dict(id=key, n=num, title=title, section=section, html=body)


def build(output):
    items = []
    for line in (ROOT/'README.md').read_text().splitlines():
        if line.startswith('### '):
            section = line[4:]
        if m := LINK.search(line):
            items.append((*m.groups(), section))
    items.append(('L', 'Lean declarations', 'formal/README.md', 'Reference'))
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        chapters = list(pool.map(render, items))
    catalogue, sources, _, edges = read_graph()
    payload = dict(chapters=chapters, papers=catalogue, source=sources, edges=edges)
    template = (ROOT/'web/template.html').read_text()
    data = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    output.write_text(template.replace('/*LIBRARY*/', data))
    print(f'{output} · {len(items)-1} chapters · {len(sources)} source maps · {len(catalogue)} catalogue entries')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, nargs='?', default=ROOT/'web/Tensor-Geometry-Reader.html')
    build(parser.parse_args().output)
