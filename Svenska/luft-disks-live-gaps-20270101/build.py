from pathlib import Path
import json,csv,copy
from fluent.syntax import FluentParser,FluentSerializer,ast
import polib
root=Path(__file__).resolve().parent
workspace=root.parent
inputs=json.loads((root/'input.json').read_text())
translations={
'luft-disks-in-use':'En app använder den. Stäng det du har öppet från den och försök sedan igen.',
'disks-guard-moving':'En partition på { $drive } håller på att flyttas. Vänta tills flytten är klar.',
'disks-space-using':'Vad tar upp utrymme?',
'disks-editor-open':'Redigera partitioner',
'disks-remove-system':'Ta bort { $name } …',
'disks-free-short':'Ledigt',
'disks-health-sectors':'Defekta sektorer',
'disks-apply-changes':'{ $count ->\n    [one] Tillämpa den här ändringen?\n   *[other] Tillämpa { $count } ändringar?\n}',
'disks-apply-final-moves':'Låt datorn vara på och disken vara ansluten tills arbetet är klart. Det här går inte att ångra.',
'disks-space-view':'Vy',
'disks-space-view-map':'Karta',
'disks-space-view-list':'Lista',
'disks-reclaim-old-downloads':'Gamla hämtade filer',
}
rows=inputs
assert set(translations)=={r['key'] for r in rows}
parser=FluentParser();ser=FluentSerializer();po=polib.POFile()
po.metadata={'Project-Id-Version':'Luft Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','Plural-Forms':'nplurals=2; plural=(n != 1);'}
manifest=[]; text=[];files={}
def signature(n):
 from collections import Counter
 c=Counter()
 def walk(x):
  if isinstance(x,(ast.VariableReference,ast.TermReference,ast.MessageReference)):
   c[type(x).__name__+':'+x.id.name]+=1
  if isinstance(x,ast.BaseNode):
   for k,v in vars(x).items():
    if k!='span':walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 walk(n);return c
for r in rows:
 k=r['key'];source=r['body'];target=k+' = '+translations[k]
 a=parser.parse_entry(k+' '+source);b=parser.parse_entry(target)
 assert isinstance(a,ast.Message) and isinstance(b,ast.Message),(k,a,b)
 # A plural selector may be repeated in a translated branch.
 assert set(signature(a))==set(signature(b)),k
 dst=r['main_file'].replace('/en/','/sv/')
 files.setdefault(dst,[]).append(ser.serialize_entry(b))
 manifest.append({'file':dst,'key':k,'source':source,'translation':ser.serialize_entry(b).strip()})
 po.append(polib.POEntry(msgctxt=dst+':'+k,msgid=source.removeprefix('= ').strip(),msgstr=translations[k]))
 text.append(translations[k])
for path,values in files.items():
 f=root/'additions'/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_text('\n'.join(values))
(root/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(root/'text.txt').write_text('\n'.join(text)+'\n')
po.save(str(root/'review.po'))
print('Prepared',len(rows),'messages in',len(files),'files')
