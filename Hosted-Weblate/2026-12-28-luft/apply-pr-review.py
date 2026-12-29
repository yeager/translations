"""Apply explicitly reviewed corrections to existing Swedish PR messages."""
from pathlib import Path
from fluent.syntax import FluentParser,ast
import argparse,json,csv
p=argparse.ArgumentParser()
p.add_argument('checkout',type=Path)
args=p.parse_args()
root=Path(__file__).resolve().parent
parser=FluentParser()
manifest=json.loads((root/'supplements/manifest.json').read_text())
selected=[line.split() for line in (root/'qa/pr-selected-corrections.txt').read_text().splitlines() if line.strip()]
def entries(text):
    return {('-' if isinstance(n,ast.Term) else '')+n.id.name:n for n in parser.parse(text).body if isinstance(n,(ast.Message,ast.Term))}
updates={}
for area,key in selected:
    target=args.checkout/manifest[area].replace('/en/','/sv/')
    source=(root/'reviewed/supplements'/area/'locales/sv/messages.ftl').read_text()
    n=entries(source)[key]
    replacement=source[n.id.span.start:n.span.end]
    if area=='settings-pages' and key=='settings-page-pen':
        replacement=replacement.replace('högerhänt, vänsterhänt','hänthet, högerhänt, vänsterhänt')
    updates.setdefault(target,[]).append((key,replacement))
for path,changes in updates.items():
    text=path.read_text()
    current=entries(text)
    edits=[]
    for key,replacement in changes:
        n=current[key]
        edits.append((n.id.span.start,n.span.end,replacement))
    for start,end,replacement in sorted(edits,reverse=True):
        text=text[:start]+replacement+text[end:]
    path.write_text(text)
print('Reviewed corrections:',len(selected),'files:',len(updates))
