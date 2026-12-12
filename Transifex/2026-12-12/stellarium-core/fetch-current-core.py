import json,time
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'});B='https://rest.api.transifex.com';rid='o:stellarium:p:stellarium:r:po-stellarium-stellarium-pot--master'
def all(path,params):
 u=B+'/'+path;out=[]
 while u:
  r=s.get(u,params=params,timeout=90)
  if r.status_code==429:time.sleep(3);continue
  r.raise_for_status();j=r.json();out+=j['data'];u=j.get('links',{}).get('next');params=None
 return out
ss=all('resource_strings',{'filter[resource]':rid});ts=all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv','include':'resource_string'});by={z['id']:z for z in ss};rows=[]
for t in ts:
 a=t['attributes']
 if a.get('reviewed'):continue
 sid=t['relationships']['resource_string']['data']['id'];src=by[sid]['attributes'];sf=src.get('strings') or {};tf=a.get('strings') or {}
 rows.append({'translation_id':t['id'],'string_id':sid,'resource_id':rid,'source_forms':sf,'target_forms':tf,'source':sf.get('other') or next(iter(sf.values()),''),'target':tf.get('other') or '','context':src.get('developer_comment') or src.get('context') or '', 'occurrences':src.get('occurrences'),'reviewed':a.get('reviewed'),'proofread':a.get('proofread'),'pluralized':src.get('pluralized',False)})
(D/'unreviewed-core-live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'stats-core-live.json').write_text(json.dumps({'source_rows':len(ss),'translation_rows':len(ts),'reviewed':sum(bool(t['attributes'].get('reviewed')) for t in ts),'unreviewed':len(rows),'untranslated':sum(not any(v.strip() for v in x['target_forms'].values()) for x in rows)},ensure_ascii=False,indent=2)+'\n')
print((D/'stats-core-live.json').read_text())
