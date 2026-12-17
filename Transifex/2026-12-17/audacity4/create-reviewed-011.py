import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={1:'Söker efter VST3 i: %1',4:'Använd tidssträckning med hög kvalitet (långsamt)',10:'Klipp ut och stäng mellanrummet på det här spåret',11:'Visa information om flerfönsterläge',25:'Audacity kunde inte skriva till en fil.\nKanske går det inte att skriva till %1 eller så är disken full.',33:'Ange taktart för uppspelning',39:'Ta bort och lämna ett mellanrum',43:'Använd leverantörens gränssnitt',46:'Lägg till en effekt på huvudspåret',48:'Volymreglaget flyttades',49:'Om du drar i mittlinjen kan du ändra kanalens höjd:'};batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];t={'other':fixes.get(i,old.get('other',''))};batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':t,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-011.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-011-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n');xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed existing rows 301-350</name>']
for x in batch:xml.append('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-011.ts').write_text('\n'.join(xml)+'\n');print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
