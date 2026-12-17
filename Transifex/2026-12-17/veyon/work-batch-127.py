import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;live=json.loads((P/'live-rows.json').read_text());seq=[x for x in live if x['resource'].endswith(':veyon_4_10')]
fix={1121:'Inaktivera tangentbordsenheter',1122:'Inaktivera musenheter',1123:'Hantering av störande fönster',1124:'Ingen',1125:'Åtgärda fönsterattribut',1126:'Avsluta den relaterade processen',1127:'Stäng sessionen',1128:'Intern bildskärm',1129:'Insticksmodul som implementerar abstrakta funktioner för Windows-plattformen',1130:'Tjänsten ”%1” är redan installerad.',1131:'Det gick inte att installera tjänsten ”%1” (fel %2).',1132:'Det gick inte att ändra konfigurationen för återställningsåtgärder för tjänsten ”%1” (fel %2).',1133:'Tjänsten ”%1” har installerats.',1134:'Det gick inte att avinstallera tjänsten ”%1” (fel %2).',1135:'Tjänsten ”%1” har avinstallerats.',1136:'Det gick inte att ändra starttypen för tjänsten ”%1” (fel %2).',1137:'Tjänsten ”%1” kunde inte hittas.',1138:'Inbyggd konfiguration av x11vnc-servern',1139:'Anpassade x11vnc-parametrar:',1140:'Använd inte X Damage-tillägget'}
rows=[]
for i in range(1121,1141):
 x=seq[i-1];rows.append({'row':3973+i-1120,'resource_row':i,'resource':x['resource'],'context':x.get('context',''),'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source_forms'],'old':x['target_forms'],'target':fix[i],'changed':x['target_forms'].get('other')!=fix[i],'basis':'Radvis granskning av Veyon Masters konfigurations- och datorplatsinställningar; korrigerar terminologi, falsk vän och UI-syntax.'})
(P/'review-batch-127.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-127-strings.txt').write_text('\n'.join(x['target'] for x in rows)+'\n');(P/'lint-127.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'])+'</translation></message>\n' for x in rows)+'</context></TS>\n')
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
E={x.split('=',1)[0]:x.split('=',1)[1].strip().strip(chr(34)+chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')};S=requests.Session();S.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'});S.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)));B='https://rest.api.transifex.com';before=[];payload=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);tr.raise_for_status();ta=tr.json()['data']['attributes'];rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);rr.raise_for_status();sa=rr.json()['data']['attributes'];source=sa.get('strings') or {};target=ta.get('strings') or {}
 if source!=x['source']:raise RuntimeError('Source/ID mismatch: '+x['resource_string_id'])
 if target!=x['old'] and target!={'other':x['target']} and not (x['resource_row']==828 and target=={'other':'Sessionsmetadata'}) and not (x['resource_row']==832 and target=={'other':'Hashvärde för sessionsmetadata'}):raise RuntimeError('Target changed after review: '+x['translation_id'])
 before.append({'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':source,'target':target,'reviewed_flag':ta.get('reviewed')})
 if target!={'other':x['target']}:payload.append({'id':x['translation_id'],'attributes':{'strings':{'other':x['target']}}})
actions={'patched':len(payload),'preflight':before}
if payload:
 r=S.patch(B+'/resource_translations',json={'data':[{'type':'resource_translations',**x} for x in payload]},timeout=127)
 if r.status_code not in (200,202):raise RuntimeError(f'Bulk PATCH failed: {r.status_code} {r.text[:500]}')
 actions['patch_status']=r.status_code
(P/'review-batch-127-api-actions.json').write_text(json.dumps(actions,ensure_ascii=False,indent=2)+'\n');read=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);tr.raise_for_status();ta=tr.json()['data']['attributes'];rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);rr.raise_for_status();got={'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':rr.json()['data']['attributes'].get('strings') or {},'target':ta.get('strings') or {},'reviewed_flag':ta.get('reviewed')}
 if got['source']!=x['source'] or got['target']!={'other':x['target']}:raise RuntimeError('Readback mismatch: '+x['translation_id'])
 read.append(got)
(P/'review-batch-127-readback.json').write_text(json.dumps({'records':read,'confirmed':len(read),'patched':len(payload)},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'api_patched':len(payload),'readback':len(read)}))
