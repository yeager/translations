import json, time, requests
from pathlib import Path
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'})
base='https://rest.api.transifex.com/'
rows=json.loads((D/'batch-0011-current.json').read_text())
# Use previously fetched resource ordering; verify every source against the live API.
archive=Path('/home/yeager/.codex/worktrees/translations-review-publish/Transifex/2026-12-15/wireshark/current-rows.json')
allrows=[x for x in json.loads(archive.read_text()) if x['resource'].endswith(':qt-50')]
out=[]
for i,row in enumerate(allrows[650:700],start=651):
 sid=row['resource_string_id']; tid=row['translation_id']
 r=s.get(base+'resource_strings/'+sid,timeout=45); r.raise_for_status(); src=r.json()['data']['attributes'].get('strings') or {}
 if src != row['source_forms']: raise RuntimeError(f'Source changed at row {i}: {sid}')
 q=s.get(base+'resource_translations/'+tid,timeout=45); q.raise_for_status(); target=q.json()['data']['attributes'].get('strings') or {}
 out.append({'order':i,'resource_string_id':sid,'translation_id':tid,'context':row.get('context') or '', 'source':src,'target':target})
 print(i,src,'=>',target,flush=True)
(D/'batch-0014-current.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
