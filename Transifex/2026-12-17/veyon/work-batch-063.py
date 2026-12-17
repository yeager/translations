import json,re
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
live=json.loads((P/'live-rows.json').read_text()); seq=[x for x in live if x['resource'].endswith(':user-manual')]
fix={
151:'Du får då ett meddelande om hur många skärmbilder som har tagits. Du kan visa bilderna i :ref:`panelen för skärmdumpar <ScreenshotsPanel>` och ta bort dem vid behov.',
152:'Övervakning',
153:'Uppsikt',
154:'Datoröversikt',
155:'Gästsession',
156:'Gästanvändare',
157:'Provkonto',
158:'Demo i helskärm',
159:'Fönsterdemo',
160:'Demoläge',
161:'Demonstration',
162:'Presentation',
163:'Skärmsändning',
164:'Skärmlås',
165:'Lås skärmen',
166:'Lås datorer',
167:'Lås inmatningsenheter',
168:'Fjärrstyrning',
169:'Fjärrvisning',
170:'Slå på'}
rows=[]
for i in range(151,171):
 x=seq[i-1]
 rows.append({'row':2703+i-150,'resource_row':i,'resource':x['resource'],'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source_forms'],'old':x['target_forms'],'target':fix[i],'changed':x['target_forms'].get('other')!=fix[i],'basis':'Radvis granskning av engelsk källtext, nyckelordskontext i Veyon-manualen, svenska facktermer och skiljetecken.','row_by_row_reviewed':True})
(P/'review-batch-063.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-063-strings.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
ts='<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'])+'</translation></message>\n' for x in rows)+'</context></TS>\n'
(P/'lint-063.ts').write_text(ts)
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
E={x.split('=',1)[0]:x.split('=',1)[1].strip().strip(chr(34)+chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
S=requests.Session();S.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'});S.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)))
B='https://rest.api.transifex.com';before=[];payload=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);tr.raise_for_status();ta=tr.json()['data']['attributes']
 rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);rr.raise_for_status();sa=rr.json()['data']['attributes']
 source=sa.get('strings') or {};target=ta.get('strings') or {}
 if source!=x['source']:raise RuntimeError('Source/ID mismatch; stopped: '+x['resource_string_id'])
 if target!=x['old'] and target!={'other':x['target']}:raise RuntimeError('Target changed after review; stopped: '+x['translation_id'])
 before.append({'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':source,'target':target,'reviewed_flag':ta.get('reviewed')})
 if target!={'other':x['target']}:payload.append({'id':x['translation_id'],'attributes':{'strings':{'other':x['target']}}})
actions={'patched':len(payload),'preflight':before}
if payload:
 r=S.patch(B+'/resource_translations',json={'data':[{'type':'resource_translations',**x} for x in payload]},timeout=120)
 if r.status_code not in (200,202):raise RuntimeError(f'Bulk PATCH failed: {r.status_code} {r.text[:500]}')
 actions['patch_status']=r.status_code
(P/'review-batch-063-api-actions.json').write_text(json.dumps(actions,ensure_ascii=False,indent=2)+'\n')
read=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);tr.raise_for_status();ta=tr.json()['data']['attributes']
 rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);rr.raise_for_status();sa=rr.json()['data']['attributes']
 got={'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':sa.get('strings') or {},'target':ta.get('strings') or {},'reviewed_flag':ta.get('reviewed')}
 if got['source']!=x['source'] or got['target']!={'other':x['target']}:raise RuntimeError('Readback mismatch: '+x['translation_id'])
 read.append(got)
(P/'review-batch-063-readback.json').write_text(json.dumps({'records':read,'confirmed':len(read),'patched':len(payload)},ensure_ascii=False,indent=2)+'\n')
def endmark(s):
 s=s.rstrip();s=re.sub(r'[`*_~]+$','',s).rstrip();m=re.search(r'([.!?:…]+)["”’»)]*$',s);return m.group(1) if m else ''
checks=[]
for x in rows:
 a=endmark(x['source'].get('other',''));b=endmark(x['target']);ok=(a==b) or (a in ('.','…','...') and b in ('.','…','...'));checks.append({'resource_string_id':x['resource_string_id'],'source_end':a,'target_end':b,'match':ok})
(P/'punctuation-063.json').write_text(json.dumps({'checked':len(checks),'mismatches':[x for x in checks if not x['match']],'records':checks},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'api_patched':len(payload),'readback':len(read),'punctuation_mismatches':sum(not x['match'] for x in checks)},ensure_ascii=False))
