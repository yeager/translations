"""Check Fluent HTML overlay tags and named elements against English."""
from pathlib import Path
from collections import Counter
import csv, json, re
from fluent.syntax import FluentParser, FluentSerializer, ast

root=Path(__file__).resolve().parent
parser=FluentParser()
serializer=FluentSerializer()
tag=re.compile(r"<(/?)([A-Za-z][\w-]*)(\s[^<>]*?)?\s*/?>")
attr=re.compile(r"""([\w:-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""")
def entries(path):
    result={}
    for x in parser.parse(path.read_text()).body:
        if isinstance(x,(ast.Message,ast.Term)):
            x.comment=None
            result[("-" if isinstance(x,ast.Term) else "")+x.id.name]=serializer.serialize_entry(x)
    return result
def signature(text):
    result=Counter()
    for close,name,rest in tag.findall(text):
        attrs=[]
        for key,a,b,c in attr.findall(rest):
            value=a or b or c
            attrs.append((key,value if key in ("data-l10n-name","href","src") else ""))
        result[(close,name.lower(),tuple(sorted(attrs)))]+=1
    return result
issues=[];count=0;tagged=0
for f in sorted((root/"original/supplements").glob("*/locales/en/messages.ftl")):
    slug=f.parts[-4];en=entries(f);sv=entries(root/f"reviewed/supplements/{slug}/locales/sv/messages.ftl")
    for k,e in en.items():
        count+=1;a=signature(e);b=signature(sv[k])
        if a or b:tagged+=1
        if a!=b:issues.append([slug,k,e.strip(),sv[k].strip(),str(a-b),str(b-a)])
out=root/"qa/markup";out.mkdir(parents=True,exist_ok=True)
with (out/"differences.tsv").open("w",encoding="utf-8",newline="") as stream:
    w=csv.writer(stream,delimiter="\t",lineterminator="\n");w.writerow(["area","key","English","Swedish","missing","extra"]);w.writerows(issues)
summary={"entries":count,"entries_with_tags":tagged,"differences":len(issues),
         "note":"Checks tag names, attribute names, named elements and link targets. Word order may change."}
(out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps(summary))
raise SystemExit(bool(issues))
