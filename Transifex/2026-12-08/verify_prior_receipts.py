import csv,json,re
from collections import defaultdict
from pathlib import Path
import requests
ROOT=Path('translations/Transifex/2026-12-08');SRC=Path('translations-ha164/Transifex/2026-12-07')
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
with (ROOT/'project-scope.csv').open(encoding='utf-8-sig',newline='') as f:scope={r['project_id']:r for r in csv.DictReader(f)}
groups=defaultdict(dict);sources=defaultdict(lambda:defaultdict(set));conflicts=[]
for path in sorted(SRC.glob('*-review-receipt.json')):
 try:receipt=json.loads(path.read_text(encoding='utf-8'))
 except Exception:continue
 pid=receipt.get('project_id');sr=scope.get(pid)
 if not sr or sr.get('scope')!='in scope' or int(sr.get('manual_reviewed_this_run') or 0)>0:continue
 for row in receipt.get('rows',[]):
  tid=row.get('id');resource=row.get('resource') or (tid.split(':s:',1)[0] if tid else None)
  if not tid or not resource:continue
  target=row.get('target')
  old=groups[pid].get(tid)
  if old and old['target']!=target:conflicts.append({'project_id':pid,'id':tid,'targets':[old['target'],target],'receipt':path.name});continue
  groups[pid][tid]={'id':tid,'resource':resource,'source':row.get('source'),'target':target,'receipt':path.name}
  if row.get('source') is not None:sources[pid][resource].add(tid)
def fetch(endpoint,params):
 url='https://rest.api.transifex.com/'+endpoint;out=[]
 while url:
  r=requests.get(url,headers=H,params=params,timeout=60)
  if not r.ok:raise RuntimeError(f'{endpoint}: HTTP {r.status_code}: {r.text[:300]}')
  d=r.json();out.extend(d.get('data',[]));url=d.get('links',{}).get('next');params=None
 return out
results=[]
for pid,items in sorted(groups.items(),key=lambda z:scope[z[0]]['project'].casefold()):
 byresource=defaultdict(list)
 for row in items.values():byresource[row['resource']].append(row)
 current={};srcmap={};error=None
 try:
  for rid in byresource:
   for t in fetch('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'}):current[t['id']]=t
   for s in fetch('resource_strings',{'filter[resource]':rid}):srcmap[s['id']]=s
 except Exception as e:error=str(e)
 counts=defaultdict(int);rowsout=[]
 for row in items.values():
  t=current.get(row['id']);s=srcmap.get(row['id'].split(':l:',1)[0]);actual_t=None;actual_s=None;flag=None
  if t:
   st=t.get('attributes',{}).get('strings') or {};actual_t=st.get('other') if isinstance(st,dict) else st;flag=t.get('attributes',{}).get('reviewed')
  if s:
   sv=s.get('attributes',{}).get('strings') or {};actual_s=sv.get('other') if isinstance(sv,dict) else sv
  source_ok=(row['source'] is None or actual_s==row['source'])
  target_ok=(actual_t==row['target'])
  state='verified' if t and s and source_ok and target_ok else 'source-changed' if t and s and not source_ok else 'target-changed' if t and s else 'missing'
  counts[state]+=1
  rowsout.append({**row,'current_source':actual_s,'current_target':actual_t,'reviewed_flag':flag,'verification':state})
 results.append({'project':scope[pid]['project'],'project_id':pid,'receipt_rows':len(items),'exact_current_rows':counts['verified'],'source_changed':counts['source-changed'],'target_changed':counts['target-changed'],'missing':counts['missing'],'api_error':error,'rows':rowsout})
summary={'projects_checked':len(results),'receipt_rows':sum(x['receipt_rows'] for x in results),'exact_current_rows':sum(x['exact_current_rows'] for x in results),'source_changed':sum(x['source_changed'] for x in results),'target_changed':sum(x['target_changed'] for x in results),'missing':sum(x['missing'] for x in results),'api_errors':sum(bool(x['api_error']) for x in results),'receipt_conflicts':conflicts,'projects':results}
(ROOT/'prior-receipt-verification.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k!='projects'},ensure_ascii=False))
for x in results:print(x['project'],x['exact_current_rows'],'/',x['receipt_rows'],'exact', 'changed='+str(x['source_changed']+x['target_changed']),'missing='+str(x['missing']),('ERROR '+x['api_error']) if x['api_error'] else '')
