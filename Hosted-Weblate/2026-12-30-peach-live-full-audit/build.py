import json,re,polib,collections
from pathlib import Path
root=Path(__file__).resolve().parent
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k if p else k)
 elif isinstance(x,str):yield p,x
out=polib.POFile();out.metadata={'Project-Id-Version':'Peach live Swedish audit','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
summary={};unmapped=[];plural=[]
for c in ['catalog','manage','server','dev']:
 en=dict(flat(json.loads((root.parent/f'peach-sv-review/original/{c}/en.json').read_text())))
 live=polib.pofile(f'/tmp/peach-{c}-latest.po')
 counts=collections.Counter()
 for e in live:
  if e.obsolete:continue
  k=e.msgctxt
  if k in en:source=en[k]
  elif k and k+'_other' in en:
   source=en[k+'_other'];plural.append({'component':c,'key':k,'one':en.get(k+'_one'),'other':source,'target':e.msgstr})
  else:unmapped.append({'component':c,'key':k,'source':e.msgid});counts['unmapped']+=1;continue
  out.append(polib.POEntry(msgctxt=c+'.'+k,msgid=source,msgstr=e.msgstr))
  counts['mapped']+=1
  if not e.msgstr:counts['empty']+=1
  if e.fuzzy:counts['fuzzy']+=1
 summary[c]=counts
out.save(str(root/'catalog.po'))
(root/'text.txt').write_text('\n'.join(e.msgstr for e in out)+'\n')
for name,data in [('summary',summary),('unmapped',unmapped),('plural-keys',plural)]:
 (root/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary), 'plural keys',len(plural),'unmapped',len(unmapped))
