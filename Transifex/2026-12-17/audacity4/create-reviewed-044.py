import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 2:'Förlyssningstid före inspelning',
 6:'Audacity skrev en fil i %1, men kunde inte byta namn på den till %2.',
 7:'Ingen inspelningsenhet är tillgänglig.\nAnslut en ljudingång och sök efter enheter på nytt.',
 12:'Enhetsinformation saknas för: %1\n',
 13:'Klipp ut och lämna ett mellanrum',
 14:'Audio Unit-panorerare',
 15:'Det gick inte att läsa in EQ-kurvor från filen:\n%1\nFelmeddelandet lyder:\n%2',
 22:'X11-gränssnittet kan inte visas fristående',
 24:'Redigera arbetsytor…',
 33:'Flervyläge',
 34:'”%1” får inte användas som namn på en arbetsyta. Välj ett annat namn.',
 35:'markerad',
 39:'Skicka anonym användningsdata',
 44:'Dela och klipp ut',
 50:'Standardformat för linjalen',
 49:'%1 %',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-044.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-044-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 044</name>']
for x in batch:
 source=x['source'].get('other',x['source'].get('one',''));target=x['target'].get('other',x['target'].get('one',''));xml.append('<message><source>'+escape(source)+'</source><translation>'+escape(target)+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-044.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
