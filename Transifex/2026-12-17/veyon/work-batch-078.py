import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;live=json.loads((P/'live-rows.json').read_text());seq=[x for x in live if x['resource'].endswith(':veyon_4_10')]
fix={141:'Det här kommandot skapar ett nytt nyckelpar för autentisering med namnet <NAME> och sparar den privata och offentliga nyckeln i de konfigurerade nyckelkatalogerna. Nyckelnamnet får endast innehålla bokstäver.',142:'NYCKEL',143:'Det här kommandot tar bort autentiseringsnyckeln <KEY> från den konfigurerade nyckelkatalogen. Observera att en borttagen nyckel inte kan återställas.',144:'FIL',145:'Det här kommandot exporterar autentiseringsnyckeln <KEY> till <FILE>. Om <FILE> inte anges skapas ett filnamn utifrån namnet och typen på <KEY>.',146:'Det här kommandot hämtar den offentliga nyckeldelen från den privata nyckeln <KEY> och sparar den som motsvarande offentliga nyckel. När ytterligare en huvuddator konfigureras räcker det därför att överföra den privata nyckeln. Den offentliga nyckeln kan sedan hämtas från den.',147:'Det här kommandot importerar autentiseringsnyckeln <KEY> från <FILE>. Om <FILE> inte anges skapas ett namn utifrån namnet och typen på <KEY>.',148:'Det här kommandot visar alla tillgängliga autentiseringsnycklar i den konfigurerade nyckelkatalogen. Om alternativet ”%1” anges visas i stället en tabell med information om nycklarna. Viss information kan saknas om en nyckel inte är åtkomlig, till exempel på grund av att läsbehörighet saknas.',149:'BEHÖRIGHETSGRUPP',150:'Det här kommandot ändrar åtkomstbehörigheterna för filen <KEY> så att endast användargruppen <ACCESS GROUP> har läsbehörighet till den.',151:'Det angivna kommandot finns inte, eller så saknas hjälp för det.',152:'Ange nyckelnamnet (t.ex. ”teacher/public”) som första argument.',153:'TYP',154:'PAR-ID',155:'Kommandoradsstöd för hantering av autentiseringsnycklar',156:'Kommandon för hantering av autentiseringsnycklar',157:'Namn',158:'Typ',159:'Behörighetsgrupp',160:'Par-ID'}
rows=[]
for i in range(141,161):
 x=seq[i-1];rows.append({'row':2993+i-140,'resource_row':i,'resource':x['resource'],'context':x.get('context',''),'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source_forms'],'old':x['target_forms'],'target':fix[i],'changed':x['target_forms'].get('other')!=fix[i],'basis':'Radvis granskning av kommandoradsdokumentation och tabellrubriker för autentiseringsnycklar; platshållare och literal flaggnamn bevarade.','row_by_row_reviewed':True})
(P/'review-batch-078.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-078-strings.txt').write_text('\n'.join(x['target'] for x in rows)+'\n');(P/'lint-078.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'])+'</translation></message>\n' for x in rows)+'</context></TS>\n')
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
(P/'review-batch-078-api-actions.json').write_text(json.dumps(actions,ensure_ascii=False,indent=2)+'\n');read=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60);tr.raise_for_status();ta=tr.json()['data']['attributes'];rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);rr.raise_for_status();sa=rr.json()['data']['attributes'];got={'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':sa.get('strings') or {},'target':ta.get('strings') or {},'reviewed_flag':ta.get('reviewed')}
 if got['source']!=x['source'] or got['target']!={'other':x['target']}:raise RuntimeError('Readback mismatch: '+x['translation_id'])
 read.append(got)
(P/'review-batch-078-readback.json').write_text(json.dumps({'records':read,'confirmed':len(read),'patched':len(payload)},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'api_patched':len(payload),'readback':len(read)}))
