import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={4:'Ett tydligare gränssnitt. Perfekt för nya användare',8:'%1. Vald just nu',13:'Letar efter uppdateringar…',14:'Det gick inte att hämta uppladdningsadresser för ljudförhandsvisningar',16:'Aktivera ljudstyrd inspelning',17:'Ta bort och stäng mellanrummet (alla spår)',23:'Begränsa rullningsområdet till sidkanterna',26:'Exporterar valt ljud med %1 kbit/s',31:'”Tidsupplösningen” är för lång för markeringen.\n\nFörsök utöka ljudmarkeringen till minst %1 sekunder,\neller minska tidsupplösningen till mindre än %2 sekunder.',32:'Ta bort inställningen',33:'Export av sampeldata',39:'MuseScore Studio-kortkommandofil',43:'Ljudfiler i molnet'};batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];t={'other':fixes.get(i,old.get('other',''))};batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':t,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-012.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-012-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n');xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed existing rows 351-400</name>']
for x in batch:xml.append('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-012.ts').write_text('\n'.join(xml)+'\n');print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
