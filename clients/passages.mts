/** Local full-text search over a checkout of openai/math. No network or server. */
import { DatabaseSync } from "node:sqlite";
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { join, relative, sep } from "node:path";

type Paper = { id:string; key:string | null; path:string };
const atlas = new URL("../data/research.sqlite", import.meta.url);

function* sources(dir:string): Generator<string> {
  for (const entry of readdirSync(dir, {withFileTypes:true})) {
    const file = join(dir,entry.name);
    if (entry.isDirectory()) yield* sources(file);
    else if (entry.name.endsWith(".tex") && entry.isFile()) yield file;
  }
}

/** Paragraphs preserve phrases split across physical lines. Keep TeX line numbers for navigation. */
export function build(checkout:string, output:string) {
  const db = new DatabaseSync(output), index = new DatabaseSync(atlas,{readOnly:true});
  try {
    const papers = index.prepare("SELECT id,key,path FROM paper ORDER BY id").all() as Paper[];
    db.exec("BEGIN");
    db.exec("CREATE VIRTUAL TABLE passage USING fts5(body,id UNINDEXED,file UNINDEXED,lo UNINDEXED)");
    const add = db.prepare("INSERT INTO passage VALUES(?,?,?,?)");
    let files=0, paragraphs=0;
    const included:string[]=[];
    for(const p of papers){
      const dir=join(checkout,p.path,"build");
      if (!existsSync(dir)) continue;
      const before=files;
      for(const file of sources(dir)){
        const name=relative(dir,file).split(sep).join("/");
        const lines=readFileSync(file,"utf8").split(/\r?\n/);
        files++;
        for(let i=0;i<lines.length;){
          if(!lines[i].trim()){ i++; continue; }
          const start=i;
          while(i<lines.length && lines[i].trim()) i++;
          add.run(lines.slice(start,i).join("\n"),p.id,name,start+1);
          paragraphs++;
        }
      }
      if(files>before) included.push(p.id);
    }
    if(!files) throw new Error("No TeX sources found beneath the supplied checkout");
    db.exec("INSERT INTO passage(passage) VALUES('optimize'); COMMIT");
    return {papers:included.length,catalogue:papers.length,files,paragraphs};
  } finally { db.close(); index.close(); }
}

/** FTS5 query syntax. Resolve the first highlighted token of each hit to its innermost block. */
export function search(file:string, query:string, limit=10) {
  const db = new DatabaseSync(file,{readOnly:true}), index = new DatabaseSync(atlas,{readOnly:true});
  try {
    const paper = index.prepare("SELECT key,path,title FROM paper WHERE id=?");
    const nearest = index.prepare(`SELECT ref,kind FROM location WHERE paper=? AND file=?
       AND ? BETWEEN lo AND hi ORDER BY hi-lo,n DESC LIMIT 1`);
    const hits=db.prepare(`SELECT id,file,lo,highlight(passage,0,char(1),char(2)) AS marked,
       snippet(passage,0,'[',']',' … ',28) AS excerpt FROM passage
       WHERE passage MATCH ? ORDER BY rank LIMIT ?`).all(query,limit);
    return hits.map(hit=>{
      const m=String(hit.marked);
      const line=Number(hit.lo)+m.slice(0,m.indexOf("\x01")).split("\n").length-1;
      const p=paper.get(hit.id)!;
      const block=p.key ? nearest.get(p.key,hit.file,line) : null;
      const url=`https://github.com/openai/math/blob/main/${p.path}/build/${hit.file}#L${line}`;
      return {id:hit.id, title:p.title, ref:block?.ref??null, kind:block?.kind??null,
        file:hit.file,line,excerpt:hit.excerpt,url};
    });
  } finally { db.close(); index.close(); }
}

if(import.meta.main){
  const [op,a,b] = process.argv.slice(2);
  if(!a || !b || !["build","search"].includes(op)) {
    throw new Error("Usage: passages.mts build CHECKOUT NEW_FILE | search FILE FTS_QUERY");
  }
  console.log(JSON.stringify(op==="build"?build(a,b):search(a,b),null,2));
}
