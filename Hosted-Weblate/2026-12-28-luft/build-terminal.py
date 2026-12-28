from pathlib import Path
from fluent.syntax import FluentParser,ast
base=Path(__file__).resolve().parent
parser=FluentParser(with_spans=True)
for path,table in [
 ('apps/system/terminal/locales/en/terminal.ftl','terminal.tsv'),
 ('apps/system/terminal/desktop/locales/en/desktop.ftl','terminal-desktop.tsv')]:
 s=(base/'original'/path).read_text()
 mapping=dict(line.split('|',1) for line in (base/table).read_text().splitlines())
 edits=[]
 for e in parser.parse(s).body:
  if isinstance(e,ast.Junk):raise ValueError(e.content)
  if isinstance(e,(ast.Message,ast.Term)):
   key=('-' if isinstance(e,ast.Term) else '')+e.id.name
   value=mapping.pop(key).replace('\\n','\n')
   edits.append((e.span.start,e.span.end,key+' = '+value))
 assert not mapping,mapping
 for start,end,v in reversed(edits):s=s[:start]+v+s[end:]
 assert not any(isinstance(e,ast.Junk) for e in parser.parse(s).body)
 out=base/'reviewed'/path.replace('/locales/en/','/locales/sv/')
 out.parent.mkdir(parents=True,exist_ok=True);out.write_text(s)
 print(len(edits),out)
