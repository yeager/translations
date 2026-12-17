import json
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
P=Path(__file__).parent
sources={
 '&Quit':'&Avsluta',
 'Computer group tree':'Träd för datorgrupper',
 'Please specify the command to display help for.':'Ange för vilket kommando hjälpen ska visas.',
 'Please specify the command to display help for!':'Ange för vilket kommando hjälpen ska visas!'
}
allp=json.loads((P/'reviewed-rows-all.json').read_text());live=json.loads((P/'live-rows.json').read_text());liveids={x['resource_string_id']:x for x in live};rows=[]
for x in allp:
 if x['resource'].endswith((':veyon_4_10',':veyon_4_11')) and x['source'].get('other') in sources:
  ctx=liveids.get(x['resource_string_id'],{}).get('context','')
  # The source maps are unambiguous in these UI contexts.
  rows.append({'resource':x['resource'],'context':ctx,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source'],'target':{'other':sources[x['source']['other']]},'old_record_target':x['reviewed_target']})
assert rows, 'No matching shared rows'
(P/'shared-terminology-corrections.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
from xml.sax.saxutils import escape
(P/'shared-terminology-corrections.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon shared terminology</name>\n'+''.join('<message><source>'+escape(x['source']['other'])+'</source><translation>'+escape(x['target']['other'])+'</translation></message>\n' for x in rows)+'</context></TS>\n')
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')};S=requests.Session();S.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'});S.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)));B='https://rest.api.transifex.com';before=[];payload=[]
for x in rows:
 t=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);t.raise_for_status();ta=t.json()['data']['attributes'];s=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);s.raise_for_status();sa=s.json()['data']['attributes'];got={'source':sa.get('strings') or {},'target':ta.get('strings') or {},'reviewed_flag':ta.get('reviewed')};assert got['source']==x['source'],x['translation_id'];x['api_before']=got['target'];before.append({'translation_id':x['translation_id'],'resource_string_id':x['resource_string_id'],'source':got['source'],'target':got['target']})
 if got['target']!={'other':x['target']['other']}:payload.append({'id':x['translation_id'],'attributes':{'strings':x['target']}})
for x in payload:
 r=S.patch(B+'/resource_translations/'+x['id'],headers={'Content-Type':'application/vnd.api+json'},json={'data':{'type':'resource_translations','id':x['id'],'attributes':x['attributes']}},timeout=60)
 if r.status_code not in (200,202):raise RuntimeError(f'{r.status_code} {r.text[:500]}')
S.headers['Accept']='application/vnd.api+json';read=[]
for x in rows:
 t=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);t.raise_for_status();ta=t.json()['data']['attributes'];got=ta.get('strings') or {};assert got==x['target'],x['translation_id'];read.append({'translation_id':x['translation_id'],'resource_string_id':x['resource_string_id'],'target':got})
(P/'shared-terminology-corrections-api.json').write_text(json.dumps({'preflight':before,'patched':len(payload),'readback':read,'confirmed':len(read)},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'rows':len(rows),'patched':len(payload),'readback':len(read)}))
