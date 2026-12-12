import json, pathlib, requests, os
D=pathlib.Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
r=s.get('https://rest.api.transifex.com/resource_translations',params={'filter[resource]':'o:nextcloud:p:nextcloud:r:recognize','filter[language]':'l:sv'},timeout=90);r.raise_for_status(); entries=r.json()['data']
rows=[]
for tr in entries:
 if tr['attributes'].get('strings') is None:
  sid=tr['relationships']['resource_string']['data']['id']; q=s.get('https://rest.api.transifex.com/resource_strings/'+sid,timeout=60);q.raise_for_status(); a=q.json()['data']['attributes']
  rows.append({'id':tr['id'],'key_id':sid,'source':a['key'],'context':a.get('context',''),'comment':a.get('developer_comment',''),'occurrences':a.get('occurrences',''),'tags':a.get('tags',[])})
assert len(rows)==6, len(rows)
(D/'recognize-source.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Fetched',len(rows),'untranslated strings')
for x in rows: print(x['id'],repr(x['source'][:180]))
