import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 1:'Det gick inte att skapa egenskapslistan för förinställningen ”%1”',
 4:'Det gick inte att konvertera förinställningen ”%1” till internt format',
 5:'Rulla sidor',
 18:'Fel~%~\n              Data måste anges som tal i vanlig ASCII-text.~%~\n              ‘~a’ är inte ett numeriskt värde.',
 20:'Etikettnamn',
 21:'%1\n\nKlicka på hjälpknappen för tips om lämpliga enheter.',
 28:'Verktygsfält för uppspelning',
 41:'Sorterade i stigande ordning',
 48:'Ta bort DC-offset (centrera vertikalt vid 0,0)',
 50:'”%1” är en WavPack-ljudfil. \nAudacity kan inte öppna den här filtypen. \nDu måste konvertera den till ett ljudformat som stöds, till exempel WAV eller AIFF.',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-021.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-021-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 021</name>']
for x in batch:xml.append('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-021.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
