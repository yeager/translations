import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;live=json.loads((P/'live-rows.json').read_text());seq=[x for x in live if x['resource'].endswith(':veyon_4_10')]
fix={61:'Test av åtkomstregler',62:'Användare som begär åtkomst:',63:'Lokal dator:',64:'Dator som begär åtkomst:',65:'Ange uppgifter om användaren och datorn för att testa den konfigurerade regeluppsättningen.',66:'Lokal användare:',67:'Anslutna användare:',68:'Åtkomst tillåts i det angivna scenariot.',69:'Åtkomst nekas i det angivna scenariot.',70:'Åtkomst i det angivna scenariot kräver godkännande av den inloggade användaren.',71:'Testresultat',72:'Ingen matchande regel anger en giltig åtgärd. Därför nekas åtkomst.',73:'Autentiseringsnycklar',74:'Inledning',75:'Följ dessa steg för att konfigurera autentisering med nyckelfiler:',76:'1) Skapa ett nyckelpar på datorn där Veyon Master körs.',77:'2) Ange en åtkomstgrupp vars medlemmar ska få ansluta till andra datorer.',78:'3) Exportera den publika nyckeln och importera den på alla klientdatorer med samma filnamn.',79:'Mer information finns i <a href="https://veyon.readthedocs.io/en/latest/admin/index.html">Veyons administratörshandbok</a>.',80:'Kataloger för nyckelfiler'}
rows=[]
for i in range(61,81):
 x=seq[i-1];rows.append({'row':2913+i-60,'resource_row':i,'resource':x['resource'],'context':x.get('context',''),'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source_forms'],'old':x['target_forms'],'target':fix[i],'changed':x['target_forms'].get('other')!=fix[i],'basis':'Radvis granskning av engelsk källtext och Veyons åtkomstkontroll/autentiseringskontext; kontrollerat terminologi, HTML-länkbevarande och interpunktion.','row_by_row_reviewed':True})
(P/'review-batch-074.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-074-strings.txt').write_text('\n'.join(x['target'] for x in rows)+'\n');ts='<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'])+'</translation></message>\n' for x in rows)+'</context></TS>\n';(P/'lint-074.ts').write_text(ts)
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
E={x.split('=',1)[0]:x.split('=',1)[1].strip().strip(chr(34)+chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')};S=requests.Session();S.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'});S.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)));B='https://rest.api.transifex.com';before=[];payload=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);tr.raise_for_status();ta=tr.json()['data']['attributes'];rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);rr.raise_for_status();sa=rr.json()['data']['attributes'];source=sa.get('strings') or {};target=ta.get('strings') or {}
 if source!=x['source']:raise RuntimeError('Source/ID mismatch: '+x['resource_string_id'])
 if target!=x['old'] and target!={'other':x['target']}:raise RuntimeError('Target changed after review: '+x['translation_id'])
 before.append({'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':source,'target':target,'reviewed_flag':ta.get('reviewed')})
 if target!={'other':x['target']}:payload.append({'id':x['translation_id'],'attributes':{'strings':{'other':x['target']}}})
actions={'patched':len(payload),'preflight':before}
if payload:
 r=S.patch(B+'/resource_translations',json={'data':[{'type':'resource_translations',**x} for x in payload]},timeout=120)
 if r.status_code not in (200,202):raise RuntimeError(f'Bulk PATCH failed: {r.status_code} {r.text[:500]}')
 actions['patch_status']=r.status_code
(P/'review-batch-074-api-actions.json').write_text(json.dumps(actions,ensure_ascii=False,indent=2)+'\n');read=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);tr.raise_for_status();ta=tr.json()['data']['attributes'];rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);rr.raise_for_status();sa=rr.json()['data']['attributes'];got={'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':sa.get('strings') or {},'target':ta.get('strings') or {},'reviewed_flag':ta.get('reviewed')}
 if got['source']!=x['source'] or got['target']!={'other':x['target']}:raise RuntimeError('Readback mismatch: '+x['translation_id'])
 read.append(got)
(P/'review-batch-074-readback.json').write_text(json.dumps({'records':read,'confirmed':len(read),'patched':len(payload)},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'api_patched':len(payload),'readback':len(read)}))
