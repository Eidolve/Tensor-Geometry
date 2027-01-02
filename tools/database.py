"""Build the portable SQLite edition from the paper maps and the proof notes."""
import csv
import json
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
BASE = 'https://github.com/openai/math/blob/main/'
SCHEMA = """
CREATE TABLE paper(
    id TEXT PRIMARY KEY, family INTEGER, title TEXT, topic TEXT, path TEXT, tex TEXT,
    pdf TEXT, key TEXT UNIQUE, route TEXT, catalogue_line INTEGER
);
CREATE TABLE page(
    name TEXT PRIMARY KEY, title TEXT, kind TEXT, path TEXT UNIQUE
) WITHOUT ROWID;
CREATE TABLE chapter(
    paper TEXT REFERENCES paper(key), name TEXT REFERENCES page(name), PRIMARY KEY(paper,name)
);
CREATE TABLE source_file(
    id INTEGER PRIMARY KEY, paper TEXT REFERENCES paper(key), file TEXT, UNIQUE(paper,file)
);
CREATE TABLE passage(
    id INTEGER PRIMARY KEY, source INTEGER REFERENCES source_file, n INTEGER, kind TEXT,
    title TEXT, lo INTEGER, hi INTEGER, UNIQUE(source,n)
);
CREATE VIEW block AS
    SELECT t.id, f.paper, t.n, t.kind, t.title, f.file, t.lo, t.hi
    FROM passage t JOIN source_file f ON f.id=t.source;
CREATE TABLE locator(ref TEXT PRIMARY KEY, block INTEGER REFERENCES passage) WITHOUT ROWID;
CREATE TABLE mention(
    citing INTEGER REFERENCES passage, cited INTEGER REFERENCES passage,
    PRIMARY KEY(citing,cited)
) WITHOUT ROWID;
CREATE INDEX reverse_mention ON mention(cited,citing);
CREATE TABLE citation(
    id INTEGER PRIMARY KEY, paper TEXT REFERENCES paper(key), cited TEXT REFERENCES paper(id),
    file TEXT, line INTEGER, qualifier TEXT
);
CREATE INDEX citation_pair ON citation(cited,paper);
CREATE TABLE named_citation(
    occurrence INTEGER REFERENCES citation(id), target INTEGER REFERENCES passage,
    PRIMARY KEY(occurrence,target)
) WITHOUT ROWID;
CREATE INDEX named_target ON named_citation(target);
CREATE TABLE proof_use(
    source INTEGER REFERENCES passage, target INTEGER REFERENCES passage,
    application TEXT, condition TEXT, paper TEXT REFERENCES paper(key), file TEXT, line INTEGER,
    PRIMARY KEY(source,target,paper,file,line)
) WITHOUT ROWID;
CREATE INDEX use_by_target ON proof_use(target);
CREATE TABLE lean(module TEXT, role TEXT, name TEXT, url TEXT, PRIMARY KEY(module,role,url)) WITHOUT ROWID;
CREATE TABLE lean_family(module TEXT, family INTEGER, PRIMARY KEY(module,family)) WITHOUT ROWID;
CREATE VIEW location AS
    SELECT b.*, b.paper||'@'||b.n AS ref,
           'https://github.com/openai/math/blob/main/'||p.tex||'/'||
           b.file||'#L'||b.lo||'-L'||b.hi AS url
    FROM block b JOIN paper p ON b.paper=p.key;
CREATE VIEW step AS
    SELECT s.ref AS source,t.ref AS target,u.application,u.condition,
           'https://github.com/openai/math/blob/main/'||p.tex||'/'||
           u.file||'#L'||u.line AS passage
    FROM proof_use u JOIN location s ON s.id=u.source JOIN location t ON t.id=u.target
    JOIN paper p ON p.key=u.paper;
"""


def reading_order():
    """Keep chapter links stable when an essay moves between collections."""
    with (ROOT / 'web/contents.tsv').open() as f:
        for row in csv.DictReader(f, delimiter='\t'):
            path = Path(row['path'])
            row['kind'] = path.parent.name
            row['name'] = row['kind'] if path.stem == 'README' else path.stem
            yield row


def read_graph():
    """Resolve human labels once. The reader and SQL use the same one-based locations."""
    cat = json.loads((DATA / 'catalog.json').read_text())
    maps, aliases = {}, {}
    for p in cat:
        if 'key' not in p:
            continue
        key = p['key']
        maps[key] = json.loads((DATA / 'source' / f'{key}.json').read_text())
        for n, r in enumerate(maps[key]['entries'], 1):
            for tag in [str(n), *r[5]]:
                alias = f'{key}@{tag}'
                if alias in aliases:
                    raise ValueError(f'Ambiguous source label {alias}')
                aliases[alias] = f'{key}@{n}'
    edges = []
    for name in ('euclidean', 'arithmetic', 'companions', 'cohomology', 'curve'):
        with (DATA / f'{name}.tsv').open() as f:
            for e in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
                edges.append([aliases[e['source']], aliases[e['target']], e['use'],
                              e['condition'], e['paper'], e['file'], int(e['line'])])
    return cat, maps, aliases, edges


def lean(db):
    for row in (ROOT / 'formal/README.md').read_text().splitlines():
        if not row.startswith('| ') or 'ComparatorChallenges/' not in row:
            continue
        module = row.split('|')[1].strip()
        for family in re.findall(r'lean/docs/([0-9]+)\.md', row):
            db.execute('INSERT INTO lean_family VALUES (?,?)', (module, int(family)))
        for name, url in re.findall(r'\[([^\]]+)\]\((https://[^)]+)\)', row):
            if '/docs/' in url:
                continue
            role = 'statement' if '/ComparatorChallenges/' in url else 'declaration'
            db.execute('INSERT INTO lean VALUES (?,?,?,?)', (module, role, name.strip('`'), url))


def populate(db):
    cat, maps, aliases, edges = read_graph()
    db.executescript('PRAGMA foreign_keys=ON;\n' + SCHEMA)
    db.executemany('INSERT INTO paper VALUES (?,?,?,?,?,?,?,?,?,?)',
                   ((p['id'], p['family'], p['title'], p['topic'], p['path'], p['tex'], BASE+p['path']+'/'+p['pdf'],
                     p.get('key'), p.get('route'), p['line']) for p in cat))
    db.executemany('INSERT INTO page VALUES (?,?,?,?)',
                   ((r['name'], r['title'], r['kind'], r['path']) for r in reading_order()))
    db.executemany('INSERT INTO chapter VALUES (?,?)',
                   ((p['key'], ch) for p in cat for ch in p.get('chapters', [])))
    numbers, files = {}, {}
    for k, data in maps.items():
        for n, (kind, title, file, lo, hi, tags, refs) in enumerate(data['entries'], 1):
            i = len(numbers) + 1
            numbers[f'{k}@{n}'] = i
            if (k, file) not in files:
                files[k, file] = len(files) + 1
                db.execute('INSERT INTO source_file VALUES (?,?,?)', (files[k, file], k, file))
            db.execute('INSERT INTO passage VALUES (?,?,?,?,?,?,?)',
                       (i, files[k, file], n, kind, title, lo, hi))

        db.executemany('INSERT INTO mention VALUES (?,?)',
                       ((numbers[f'{k}@{n}'], numbers[f'{k}@{j+1}'])
                        for n,r in enumerate(data['entries'], 1) for j in r[6]))
    keys = {p['id']: p['key'] for p in cat if 'key' in p}
    occurrences = [(k, r) for k, data in maps.items() for r in data['citations']]
    db.executemany('INSERT INTO citation VALUES (?,?,?,?,?,?)',
                   ((i, k, *r[:4]) for i, (k, r) in enumerate(occurrences, 1)))
    db.executemany('INSERT INTO named_citation VALUES (?,?)',
                   ((i, numbers[f'{keys[r[0]]}@{n}']) for i, (_, r) in enumerate(occurrences, 1)
                    if len(r) == 5 for n in r[4]))
    db.executemany('INSERT INTO locator VALUES (?,?)', ((a, numbers[b]) for a,b in aliases.items()))
    db.executemany('INSERT INTO proof_use VALUES (?,?,?,?,?,?,?)',
                   ((numbers[s],numbers[t],*rest) for s,t,*rest in edges))
    lean(db)
    db.commit()


if __name__ == '__main__':
    with sqlite3.connect(':memory:') as db:
        populate(db)
        db.execute("VACUUM")
        with sqlite3.connect(DATA / 'research.sqlite') as out:
            db.backup(out)
        for table in ('paper', 'block', 'locator', 'mention', 'citation', 'named_citation', 'step', 'lean'):
            print(table, db.execute('SELECT count(*) FROM '+table).fetchone()[0])
