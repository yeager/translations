import sys,csv,time,json,pathlib
p=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
url=BASE+'/api/translations/noark/glossary/sv/units/'
def read():
 r=session.get(url,timeout=60);r.raise_for_status()
 j=r.json()
 return j if isinstance(j,list) else j['results']
existing={tuple(u['source']):tuple(u['target']) for u in read()}
rows=list(csv.DictReader((p/'terms.tsv').open(),delimiter='\t'))
results=[]
for row in rows:
 src=(row['nb'],);dst=(row['sv'],)
 if src in existing:
  if existing[src]!=dst: print('Conflict',src,flush=True)
  continue
 r=session.post(url,json={'source':list(src),'target':list(dst)},timeout=60)
 results.append({'source':src[0],'target':dst[0],'status':r.status_code})
 (p/'submission.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 if not r.ok:
  print('Stopped',r.status_code,'Retry-After',r.headers.get('Retry-After'),flush=True);break
 existing[src]=dst
 time.sleep(2)
actual={tuple(u['source']):tuple(u['target']) for u in read()}
print('Verified',sum(actual.get((r['nb'],))==(r['sv'],) for r in rows),'of',len(rows),flush=True)
