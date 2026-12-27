/** Read the same proof relations as the offline guide, without a server. */
import { DatabaseSync } from "node:sqlite";

export type Passage = {
  ref: string; kind: string; title: string; url: string;
  paper: string; file: string; lo: number; hi: number;
};
export type Step = {
  source: string; target: string; application: string; condition: string; passage: string;
};

export class Atlas {
  private db: DatabaseSync;
  constructor(file: string | URL = new URL("../data/research.sqlite", import.meta.url)) {
    this.db = new DatabaseSync(file, { readOnly: true });
  }
  close() { this.db.close(); }

  get(ref: string): Passage {
    const row = this.db.prepare(`SELECT b.ref, b.kind, b.title, b.url, b.paper, b.file, b.lo, b.hi
      FROM locator AS l JOIN location AS b ON b.id=l.block WHERE l.ref=?`).get(ref);
    if (!row) throw new Error("Unknown location " + ref);
    return row as Passage;
  }

  adjacent(ref: string) {
    const block = this.get(ref);
    const incoming = this.db.prepare("SELECT * FROM step WHERE target=? ORDER BY source").all(block.ref);
    const outgoing = this.db.prepare("SELECT * FROM step WHERE source=? ORDER BY target").all(block.ref);
    return {block, inputs: incoming as Step[], uses: outgoing as Step[]};
  }

  /** Shortest directed route through documented uses alone. null means none indexed. */
  route(from: string, to: string): Step[] | null {
    const src = this.get(from).ref, dst = this.get(to).ref;
    const queue = [src], prev = new Map<string, Step>();
    const next = this.db.prepare("SELECT * FROM step WHERE source=? ORDER BY target,passage");
    for (const v of queue) {
      if (v === dst) {
        const path: Step[] = [];
        for (let at=dst; at!==src; ) {
          const edge = prev.get(at)!;
          path.push(edge);
          at = edge.source;
        }
        return path.reverse();
      }
      for (const edge of next.all(v) as Step[]) {
        if (edge.target === src || prev.has(edge.target)) continue;
        prev.set(edge.target,edge);
        queue.push(edge.target);
      }
    }
    return null;
  }
}

if (import.meta.main) {
  const [from,to] = process.argv.slice(2);
  if (!from) throw new Error("Usage: node clients/atlas.mts key@label [key@label]");
  const atlas = new Atlas();
  try {
    console.log(JSON.stringify(to ? atlas.route(from,to) : atlas.adjacent(from),null,2));
  } finally { atlas.close(); }
}
