import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 5:'Slut på återhämtningen',
 9:'Klistra in (skjuter fram klipp på det markerade spåret)',
 10:'Ta bort och stäng mellanrummet på det här spåret',
 16:'Ljudförhandsvisningen matchar redan den senast sparade versionen av det här projektet.',
 19:'Ange Nyquist-kommando:',
 23:'Den sista kontrollen',
 24:'Ta bort och stäng mellanrummet på det här spåret',
 29:'Det gick inte att ta bort molnprojektet från databasen',
 31:'Vill du ersätta makrot?',
 32:'Visa metadataredigeraren',
 33:'Dela stereospåret till två centrerade monospår',
 36:'Audacity identifierade filtypen för ”%1”.\nFöljande importverktyg uppges stödja sådana filer:\n%2,\nmen inget av dem kunde tolka filformatet.',
 38:'I går',
 46:'”%1” är en fil med noter, inte en ljudfil. \nAudacity kan inte öppna den här filtypen. \nFörsök konvertera den till en ljudfil, till exempel WAV eller AIFF, och \nimportera den sedan, eller spela in den i Audacity.',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-029.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-029-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 029</name>']
for x in batch:xml.append('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-029.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
