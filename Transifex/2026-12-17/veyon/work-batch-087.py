import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;live=json.loads((P/'live-rows.json').read_text());seq=[x for x in live if x['resource'].endswith(':veyon_4_10')]
fix={321:'Stoppa demonstrationen',322:'Dela din skärm eller låt en användare dela sin skärm med andra användare.',323:'Demonstration i helskärmsläge',324:'Demonstration i ett fönster',325:'Dela din egen skärm i helskärmsläge',326:'I det här läget visas din skärm i helskärmsläge på alla datorer samtidigt som användarnas inmatningsenheter låses.',327:'Dela din egen skärm i ett fönster',328:'I det här läget visas din skärm i ett fönster på alla datorer. Användarna kan växla till andra fönster efter behov.',329:'Dela den valda användarens skärm i helskärmsläge',330:'I det här läget visas den valda användarens skärm i helskärmsläge på alla datorer samtidigt som användarnas inmatningsenheter låses.',331:'Dela den valda användarens skärm i ett fönster',332:'I det här läget visas den valda användarens skärm i ett fönster på alla datorer. Användarna kan växla till andra fönster efter behov.',333:'Välj en användares skärm att dela.',334:'Välj endast en användares skärm att dela.',335:'Alla skärmar',336:'Visa skärmen för andra datorer',337:'Dialogruta för skrivbordsåtkomst',338:'Bekräfta åtkomst till skrivbordet',339:'Användaren %1 på datorn %2 vill få åtkomst till ditt skrivbord. Vill du ge användaren åtkomst?',340:'Aldrig under den här sessionen'}
rows=[]
for i in range(321,341):
 x=seq[i-1];rows.append({'row':3173+i-320,'resource_row':i,'resource':x['resource'],'context':x.get('context',''),'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source_forms'],'old':x['target_forms'],'target':fix[i],'changed':x['target_forms'].get('other')!=fix[i],'basis':'Radvis granskning av skärmdelningslägen och åtkomstdialog; svensk produktterminologi, inkluderande pronomen och tydliga UI-texter.','row_by_row_reviewed':True})
(P/'review-batch-087.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-087-strings.txt').write_text('\n'.join(x['target'] for x in rows)+'\n');(P/'lint-087.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'])+'</translation></message>\n' for x in rows)+'</context></TS>\n')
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
(P/'review-batch-087-api-actions.json').write_text(json.dumps(actions,ensure_ascii=False,indent=2)+'\n');read=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);tr.raise_for_status();ta=tr.json()['data']['attributes'];rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);rr.raise_for_status();sa=rr.json()['data']['attributes'];got={'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':sa.get('strings') or {},'target':ta.get('strings') or {},'reviewed_flag':ta.get('reviewed')}
 if got['source']!=x['source'] or got['target']!={'other':x['target']}:raise RuntimeError('Readback mismatch: '+x['translation_id'])
 read.append(got)
(P/'review-batch-087-readback.json').write_text(json.dumps({'records':read,'confirmed':len(read),'patched':len(payload)},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'api_patched':len(payload),'readback':len(read)}))
