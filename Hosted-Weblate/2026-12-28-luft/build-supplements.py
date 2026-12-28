from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
import json,re
root=Path(__file__).resolve().parent
parser=FluentParser(with_spans=True)
serializer=FluentSerializer()
def entries(s):
 body=parser.parse(s).body
 assert not any(isinstance(x,ast.Junk) for x in body)
 return {('-' if isinstance(x,ast.Term) else '')+x.id.name:x for x in body if isinstance(x,(ast.Message,ast.Term))}
manifest=json.loads((root/'supplements/manifest.json').read_text())
for slug,path in manifest.items():
 d=root/'supplements'/slug
 src=root/'original/supplements'/slug/'locales/en/messages.ftl'
 dst=root/'reviewed/supplements'/slug/'locales/sv/messages.ftl'
 original=src.read_text()
 baseline=entries((d/'baseline.ftl').read_text())
 additions=entries((d/'additions.ftl').read_text())
 en=entries(original)
 corrections=entries((d/'corrections.ftl').read_text()) if (d/'corrections.ftl').exists() else {}
 assert corrections.keys()<=baseline.keys(),slug
 baseline.update(corrections)
 assert not (baseline.keys()|additions.keys())-en.keys(),slug
 assert not baseline.keys()&additions.keys(),slug
 assert en.keys()==baseline.keys()|additions.keys(),slug
 edits=[]
 for key,e in en.items():
  target=additions.get(key) or baseline[key]
  edits.append((e.span.start,e.span.end,serializer.serialize_entry(target).rstrip('\n')))
 for start,end,value in reversed(edits):original=original[:start]+value+original[end:]
 assert entries(original).keys()==en.keys()
 dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(re.sub(r"(?m)^[ \t]+$", "", original))
 print(slug,len(en),len(additions))
