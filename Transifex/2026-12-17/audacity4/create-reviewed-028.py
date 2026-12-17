import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 1:'Öppna Audacity-URL',
 7:'Det gick inte att uppdatera projektfilen.\nFöljande kommando misslyckades:\n\n%1',
 11:'Är du säker på att du vill kasta bort de markerade projekten?',
 12:'När funktionen är aktiverad anpassas temat automatiskt efter systemets temainställning',
 14:'Flyttar %1. Använd uppåt- och nedåtpilarna för att flytta det. Tryck på Esc för att avbryta.',
 22:'Korta ned tysta partier',
 29:'Det gick inte att ta bort molnprojektet från databasen',
 30:'Tysta eller slå på spåret genom att visa eller dölja instrument i instrumentpanelen',
 32:'Insticksmodulsposten på %1 står i konflikt med en tidigare definierad post och har därför utelämnats',
 33:'Inledande tonhöjdsförskjutning',
 37:'Klipp ut och stäng mellanrummet på det här spåret',
 46:'Snabba variationer i tonkvaliteten, som det populära gitarrljudet från 1970-talet',
 50:'Sök efter ljudenheter igen',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-028.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-028-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 028</name>']
for x in batch:xml.append('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-028.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
