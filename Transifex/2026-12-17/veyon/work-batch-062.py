import json, os, re, subprocess, sys
from xml.sax.saxutils import escape
from pathlib import Path
P=Path(__file__).parent
live=json.loads((P/'live-rows.json').read_text())
allrows=[x for x in live if x['resource'].endswith(':user-manual')]
fix={
131:'I det här läget öppnas de överförda filerna med det program som är kopplat till respektive filtyp. Textdokument öppnas till exempel med det installerade ordbehandlingsprogrammet. Använd det här läget så att eleverna kan börja arbeta med materialet direkt.',
132:'Överför och öppna målmappen',
133:'Om du vill överföra många filer på en gång är det oftast olämpligt att öppna alla automatiskt. I stället kan målmappen öppnas i ett filhanterarfönster, där eleverna kan se de överförda filerna och själva öppna dem de behöver.',
134:'När du har valt önskade alternativ klickar du på knappen :guilabel:`Starta` för att starta filöverföringen. Beroende på filernas storlek och antalet datorer kan det ta en stund. Längst ned i dialogrutan visas en förloppsindikator för den sammanlagda överföringen. När överföringen är klar klickar du på knappen :guilabel:`Stäng` för att avsluta:',
135:'Samla in filer',
136:'Med funktionen :guilabel:`Samla in` kan du hämta filer från elevernas datorer, till exempel i slutet av ett prov. Filer hämtas bara från datorer där en användare är inloggad. När du klickar på knappen :guilabel:`Samla in` öppnas en dialogruta. Från och med Veyon 4.11 kan du justera följande inställningar innan du startar:',
137:'Källmapp på fjärrdatorer',
138:'Mappen på elevdatorerna som filerna hämtas från. Relativa sökvägar, till exempel ``Documents/``, utgår från användarens hemkatalog. Det går också att ange absoluta sökvägar. Lämna fältet tomt om du vill använda mappen som administratören har konfigurerat. Som standard används användarens dokumentmapp.',
139:'Filnamnsmönster',
140:'Hämta bara filer som matchar det angivna mönstret, till exempel ``*.docx;*.pdf``. Lämna fältet tomt om du vill hämta alla filer. Administratören kan också ange vilka filer som ska undantas från hämtningen. Som standard undantas genvägar.',
141:'Hantering av undermappar',
142:'Välj mellan :guilabel:`Endast filer i källmappen` och :guilabel:`Filer i källmappen och undermappar`. Med :guilabel:`Standard` används inställningen som administratören har konfigurerat. Som standard hämtas inte filer från undermappar.',
143:'Lokal målmapp',
144:'Mappen på din dator där de hämtade filerna sparas. Använd knappen bredvid fältet om du vill välja en annan mapp. Beroende på konfigurationen sparas varje elevs filer i en separat undermapp, vanligtvis namngiven efter elevens inloggningsnamn. Du kan bli ombedd att ange ett namn för insamlingen. Annars skapas en undermapp med aktuellt datum och klockslag.',
145:'Klicka på knappen :guilabel:`Starta` för att börja hämta filerna. Listan :guilabel:`Insamlade filer` visar förloppet och antalet filer för varje dator. :guilabel:`Sammanlagt förlopp` visar det totala förloppet. Om en fil som ska hämtas fortfarande är öppen i ett program på en elevdator ombeds användaren att spara ändringarna och stänga programmet, så att filen kan hämtas.',
146:'När hämtningen är klar kan du öppna målmappen med knappen :guilabel:`Öppna utdatamapp`. Från och med Veyon 4.11.5 markeras filer som inte kunde hämtas i listan, och en varning visar hur många filer det gäller. Orsaken visas som ett verktygstips när du håller pekaren över filen.',
147:'Administratören konfigurerar de flesta inställningarna för filöverföring, till exempel standardmapparna. Inställningar som gäller elevdatorerna, till exempel den konfigurerade käll- eller målmappen, läses av på respektive dator.',
148:'Skärmbild',
149:'Med Veyon kan du spara skärmbilden från en eller flera datorer som bildfiler. Klicka på knappen :guilabel:`Skärmbild` om du vill ta en bild av alla datorer som visas:',
150:'Om du bara vill använda funktionen för vissa datorer markerar du dem och väljer :guilabel:`Skärmbild` i snabbmenyn.'}
rows=[]
for i in range(131,151):
 x=allrows[i-1]
 rows.append({'row':2663+i-111,'resource_row':i,'resource':x['resource'],'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':x['source_forms'],'old':x['target_forms'],'target':fix[i],'changed':x['target_forms'].get('other')!=fix[i],'basis':'Radvis granskning av engelsk källtext, Veyon UI-termer, tekniska detaljer, svensk idiomatik och avslutande skiljetecken. Kolon bevaras där segmentet fortsätter med en lista eller bild.','row_by_row_reviewed':True})
(P/'review-batch-062.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Tool-friendly plain text and minimal TS catalog for rule engines
(P/'reviewed-062-strings.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
ts='<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'])+'</translation></message>\n' for x in rows)+'</context></TS>\n'
(P/'lint-062.ts').write_text(ts)
# API preflight, bulk patch, and one-by-one source/target readback.
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
E={x.split('=',1)[0]:x.split('=',1)[1].strip().strip(chr(34)+chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
S=requests.Session(); S.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}); S.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)))
B='https://rest.api.transifex.com'; before=[]; payload=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60); tr.raise_for_status(); ta=tr.json()['data']['attributes']
 rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60); rr.raise_for_status(); sa=rr.json()['data']['attributes']
 source=sa.get('strings') or {}; target=ta.get('strings') or {}
 if source!=x['source']: raise RuntimeError('Source/ID mismatch; stopped before update: '+x['resource_string_id'])
 if target!=x['old'] and target!={'other':x['target']}: raise RuntimeError('Target changed after review; stopped before update: '+x['translation_id'])
 before.append({'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':source,'target':target,'reviewed_flag':ta.get('reviewed')})
 if target!={'other':x['target']}: payload.append({'id':x['translation_id'],'attributes':{'strings':{'other':x['target']}}})
actions={'patched':len(payload),'preflight':before}
if payload:
 r=S.patch(B+'/resource_translations',json={'data':[{'type':'resource_translations',**x} for x in payload]},timeout=120)
 if r.status_code not in (200,202): raise RuntimeError(f'Bulk PATCH failed: {r.status_code} {r.text[:500]}')
 actions['patch_status']=r.status_code
(P/'review-batch-062-api-actions.json').write_text(json.dumps(actions,ensure_ascii=False,indent=2)+'\n')
read=[]
for x in rows:
 tr=S.get(B+'/resource_translations/'+x['translation_id'],timeout=60); tr.raise_for_status(); ta=tr.json()['data']['attributes']
 rr=S.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60); rr.raise_for_status(); sa=rr.json()['data']['attributes']
 got={'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':sa.get('strings') or {},'target':ta.get('strings') or {},'reviewed_flag':ta.get('reviewed')}
 if got['source']!=x['source'] or got['target']!={'other':x['target']}: raise RuntimeError('Readback mismatch: '+x['translation_id'])
 read.append(got)
(P/'review-batch-062-readback.json').write_text(json.dumps({'records':read,'confirmed':len(read),'patched':len(payload)},ensure_ascii=False,indent=2)+'\n')
# Punctuation parity audit; colon and sentence-final marks must match (except source ellipses normalized).
def endmark(s):
 s=s.rstrip(); s=re.sub(r'[`*_~]+$', '', s).rstrip()
 m=re.search(r'([.!?:…]+)["”’»)]*$',s)
 return m.group(1) if m else ''
checks=[]
for x in rows:
 a=endmark(x['source'].get('other','')); b=endmark(x['target'])
 ok=(a==b) or (a in ('.','…','...') and b in ('.','…','...'))
 checks.append({'resource_string_id':x['resource_string_id'],'source_end':a,'target_end':b,'match':ok})
(P/'punctuation-062.json').write_text(json.dumps({'checked':len(checks),'mismatches':[x for x in checks if not x['match']],'records':checks},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'api_patched':len(payload),'readback':len(read),'punctuation_mismatches':sum(not x['match'] for x in checks)},ensure_ascii=False))
