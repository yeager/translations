import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 4:'Etiketten sträcktes ut',
 6:'Lade till punkt på volymkurvan',
 11:'Det gick inte att öppna ”%1”',
 22:'Tillämpad effekt: %1',
 23:'Ingen felsökningsinformation genererades.',
 27:'Vald uppspelningsenhet: %1 – %2\n',
 31:'Flikfältet i Lär dig',
 38:'%1 måste stängas för att slutföra installationen. Om du har osparade ändringar uppmanas du att spara dem innan %1 stängs.',
 39:'Det gick inte att skapa en återställningspunkt:\n\n%1',
 49:'”%1” är en Dolby Digital-ljudfil. \nAudacity kan för närvarande inte öppna den här filtypen. \nDu måste konvertera den till ett ljudformat som stöds, till exempel WAV eller AIFF.',
 50:'Visa kommandolista',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-020.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-020-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 020</name>']
for x in batch:xml.append('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-020.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
