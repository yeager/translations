import json,pathlib,polib
from curated import LABELS
D=pathlib.Path(__file__).parent
tm=json.loads((D/'tm-consensus.json').read_text())
tm.update({'Zoom to Fit':'Anpassa zoomnivån','Show this help':'Visa den här hjälpen','Pick a color':'Välj en färg'})
for a in ['Right to left','Left to right','Add to Calendar','expected one argument','is greater than','is greater than or equal to','is less than','is less than or equal to']:
 tm.pop(a,None)
tm={a:b for a,b in tm.items() if a not in LABELS}
counts={}
for f in sorted((D/'live-sources').glob('*/*/source.po')):
 p,c=f.parent.parent.name,f.parent.name
 if p in ('openhangar','gameplane','darktable'):continue
 src=polib.pofile(str(f));out=polib.POFile()
 out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for e in src:
  if e.obsolete or e.msgid_plural or e.msgid not in tm:continue
  if any(x in (e.msgctxt or '').lower() for x in ('format','protocol','locale','direction','strftime','placeholder','code','enum')):continue
  out.append(polib.POEntry(msgid=e.msgid,msgctxt=e.msgctxt,msgstr=tm[e.msgid]))
 if len(out):
  d=D/'reviewed-tm'/p;d.mkdir(parents=True,exist_ok=True);out.save(str(d/(c+'.po')));counts[p+'/'+c]=len(out)
(D/'tm-import-counts.json').write_text(json.dumps(counts,indent=2))
print(counts,'total',sum(counts.values()))
