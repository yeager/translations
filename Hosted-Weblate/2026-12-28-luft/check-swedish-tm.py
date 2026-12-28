"""Find exact English matches in the installed Swedish translation memories.
The results are suggestions for contextual review, never automatic edits.
"""
from pathlib import Path
from collections import defaultdict, Counter
import csv, gzip, json, os, re, unicodedata
import xml.etree.ElementTree as ET
from fluent.syntax import FluentParser, ast

root = Path(__file__).resolve().parent
directory = Path(os.environ.get("SWEDISH_TM_DIR", "/usr/share/swedish-tm"))
parser = FluentParser()
def norm(s):
    return " ".join(unicodedata.normalize("NFKC",s).casefold().split())
def entries(path):
    return {x.id.name:x for x in parser.parse(path.read_text()).body if isinstance(x,ast.Message)}
def literal(x):
    if not x.value or not all(isinstance(v,ast.TextElement) for v in x.value.elements):
        return None
    return "".join(v.value for v in x.value.elements)
wanted = defaultdict(list)
for f in sorted((root/"original/supplements").glob("*/locales/en/messages.ftl")):
    slug=f.parts[-4]
    en=entries(f);sv=entries(root/f"reviewed/supplements/{slug}/locales/sv/messages.ftl")
    for key,x in en.items():
        e=literal(x);s=literal(sv[key])
        if e and s and len(e.split())>=2:
            wanted[norm(e)].append((slug,key,e,s))
matches=defaultdict(Counter)
files=sorted(directory.glob("*.tmx"))
lang="{http://www.w3.org/XML/1998/namespace}lang"
for f in files:
    body=None
    for event,node in ET.iterparse(f,events=("start","end")):
        if event=="start" and node.tag=="body":
            body=node
        if event!="end" or node.tag!="tu":
            continue
        en=sv=None
        for tuv in node.findall("tuv"):
            seg=tuv.find("seg")
            if seg is None:continue
            val="".join(seg.itertext())
            language=tuv.get(lang,"").lower().split("-")[0]
            if language=="en":en=val
            elif language=="sv":sv=val
        if en and sv and norm(en) in wanted:
            matches[norm(en)][(sv,f.stem)]+=1
        node.clear()
        if body is not None:body.clear()
out=root/"qa/swedish-tm";out.mkdir(parents=True,exist_ok=True)
counts=Counter()
with gzip.open(out/"candidates.tsv.gz","wt",encoding="utf-8",newline="") as stream:
    writer=csv.writer(stream,delimiter="\t")
    writer.writerow(["area","key","English","Luft Swedish","TM Swedish","memory","occurrences","same_as_Luft"])
    for e,items in sorted(wanted.items()):
        for slug,key,source,swedish in items:
            if e not in matches:continue
            counts["entries_with_match"]+=1
            for (candidate,bank),n in matches[e].most_common():
                same=norm(candidate)==norm(swedish)
                counts["matching_variants" if same else "other_variants"]+=1
                writer.writerow([slug,key,source,swedish,candidate,bank,n,str(same).lower()])
summary={"memories":[f.name for f in files],"counts":dict(counts),
         "note":"Exact English text matches from other projects. Context and placeholders can differ."}
(out/"summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(summary,ensure_ascii=False))
