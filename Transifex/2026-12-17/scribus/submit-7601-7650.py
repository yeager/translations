import json,time,requests
from pathlib import Path
P=Path(__file__).parent
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
    if '=' in line and not line.startswith('#'):
        k,v=line.split('=',1);E[k.strip()]=v.strip().strip('"\'')
s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
review=json.loads((P/'line-review-7601-7650.json').read_text()); logs=[]
for row in review['rows']:
    tid=row['translation_id'];sid=row['resource_string_id']
    q=s.get('https://rest.api.transifex.com/resource_strings/'+sid,timeout=60);q.raise_for_status();source=q.json()['data']['attributes'].get('strings') or {}
    if source!=row['source_forms']:raise RuntimeError(f"source drift row {row['row']}: {source!r}")
    url='https://rest.api.transifex.com/resource_translations/'+tid
    q=s.get(url,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes'];live=attrs.get('strings') or {}
    before=row['before_forms'];after=row['after_forms']
    if live not in (before,after):raise RuntimeError(f"target drift row {row['row']}: {live!r}")
    changed=after!=before
    if changed and live==before:
        q=s.patch(url,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':after}}},timeout=60);q.raise_for_status()
    q=s.get(url,timeout=60);q.raise_for_status();back=q.json()['data']['attributes'].get('strings') or {}
    if back!=after:raise RuntimeError(f"readback mismatch row {row['row']}: {back!r}")
    row['transifex_readback_verified']=True
    logs.append({'row':row['row'],'translation_id':tid,'resource_string_id':sid,'source_forms':source,'before_forms':before,'after_forms':after,'status':'saved' if changed and live==before else ('already-saved' if changed else 'verified-unchanged'),'readback_forms':back,'reviewed_flag':attrs.get('reviewed')})
    if row['row']%10==0:print('verified',row['row'],flush=True)
    time.sleep(.05)
(P/'line-review-7601-7650.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(P/'line-review-7601-7650-readback.json').write_text(json.dumps({'project':'Scribus','range':[7601,7650],'verified_rows':len(logs),'changed_rows':[x for x in logs if x['status']!='verified-unchanged'],'readback':logs},ensure_ascii=False,indent=2)+'\n')
curpath=P/'current-rows.json'
cur=json.loads(curpath.read_text());byid={r.get('translation_id'):r for r in cur}
for row in review['rows']:
    if row['translation_id'] in byid:byid[row['translation_id']]['target_forms']=row['after_forms']
curpath.write_text(json.dumps(cur,ensure_ascii=False,indent=2)+'\n')
print('complete',len(logs),'changes',sum(x['status']!='verified-unchanged' for x in logs))
