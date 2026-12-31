import sys,pathlib,json,polib,time
r=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(r.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
pairs=[
 ('hypha','hypha-core','weblate-identical-sv-review-20261231/hypha-hypha-core/submitted.po'),
 ('pypa','warehouse','weblate-identical-sv-review-20261231/pypa-warehouse/submitted.po'),
 ('po4a','po4a-doc','sv-number-semantic-audit-20261231/submitted.po')]
out={}
for p,c,f in pairs:
 for attempt in range(5):
  q=session.get(BASE+f'/api/translations/{p}/{c}/sv/file/',timeout=90)
  if q.status_code!=429:break
  time.sleep(min(300,max(1,int(q.headers.get('Retry-After','60')))))
 q.raise_for_status()
 (r/(p+'.po')).write_bytes(q.content)
 old=polib.pofile(str(r.parent/f));new=polib.pofile(q.content.decode())
 def index(po):
  return {(e.msgctxt or '',e.msgid): (e.msgstr,tuple(sorted(e.msgstr_plural.items())),e.fuzzy) for e in po if e.msgid and not e.obsolete}
 a,b=index(old),index(new)
 out[p]={'added':[],'removed':[],'changed':[]}
 for k in sorted(a.keys()|b.keys()):
  if k not in a:out[p]['added'].append({'context':k[0],'source':k[1],'after':b[k]})
  elif k not in b:out[p]['removed'].append({'context':k[0],'source':k[1],'before':a[k]})
  elif a[k]!=b[k]:out[p]['changed'].append({'context':k[0],'source':k[1],'before':a[k],'after':b[k]})
 print(p,{k:len(v) for k,v in out[p].items()},flush=True)
(r/'delta.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
