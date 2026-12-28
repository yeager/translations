"""Run Swedish style and anglicism checks on Fluent text, keeping line references."""
from pathlib import Path
import csv,gzip,json,subprocess,tempfile
from fluent.syntax import FluentParser,ast

root=Path(__file__).resolve().parent
parser=FluentParser()
def parts(node):
    if isinstance(node,ast.TextElement):
        yield node.value
    elif isinstance(node,ast.BaseNode):
        for k,v in vars(node).items():
            if k not in ("span","comment"):yield from parts(v)
    elif isinstance(node,list):
        for v in node:yield from parts(v)
out=root/"qa/svlang-rules";out.mkdir(parents=True,exist_ok=True)
lines=[];refs=[]
for f in sorted((root/"reviewed/supplements").glob("*/locales/sv/messages.ftl")):
    slug=f.parts[-4]
    for x in parser.parse(f.read_text()).body:
        if not isinstance(x,(ast.Message,ast.Term)):continue
        for part in parts(x):
            for line in part.splitlines():
                line=line.strip()
                if not line:continue
                lines.append(line);refs.append((slug,("-" if isinstance(x,ast.Term) else "")+x.id.name))
with (out/"line-map.tsv").open("w",encoding="utf-8",newline="") as stream:
    w=csv.writer(stream,delimiter="\t",lineterminator="\n");w.writerow(["line","area","key"])
    for i,(slug,key) in enumerate(refs,1):w.writerow([i,slug,key])
summary={"text_lines":len(lines)}
with tempfile.TemporaryDirectory() as td:
    path=Path(td)/"sv.txt";path.write_text("\n".join(lines)+"\n")
    for rule in ("skrivregler","svengelska"):
        cmd=["svlang","--json",rule,"--file",str(path)]
        if rule=="skrivregler":cmd.append("--enable-interpunktion")
        result=subprocess.run(cmd,capture_output=True,text=True)
        try:
            data=json.loads(result.stdout)
        except json.JSONDecodeError:
            raise RuntimeError(result.stderr or result.stdout)
        data["file"]="sv.txt"
        with gzip.GzipFile(filename=str(out/(rule+".json.gz")),mode="wb",mtime=0) as compressed:
            compressed.write(json.dumps(data,ensure_ascii=False,indent=2).encode())
        summary[rule]={"count":data.get("count"),"exit_code":result.returncode}
(out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps(summary))
