import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 2:'Fel vid skrivning av filen %1 (full disk?).\nLibsndfile rapporterar ”%2”',
 3:'Alternativ för arbetsytans layout',
 4:'Ta bort markerade',
 5:'Klicka för att välja den här arbetsytan',
 6:'Anpassa loopområdet till markeringen',
 7:'Tempot ändrades',
 19:'Växla ljud av/på för fokuserat spår',
 21:'Spåren som du försöker slå samman till stereo innehåller klipp på olika positioner eller som inte stämmer överens på annat sätt. Om du slår samman spåren renderas de.\n\nDet innebär att realtidseffekterna bakas in i vågformen och att dolda data tas bort. Dessutom blir hela spåret ett enda stort klipp.\n\nVill du fortsätta?',
 26:'Maximal spikbredd (högre värde ger högre känslighet)',
 27:'Nummer för standardenheten för uppspelning: %1\n',
 28:'Nummer för standardenheten för inspelning: %1\n',
 30:'Spola till slutet',
 33:'Klipp ut och lämna ett mellanrum',
 40:'%1 kbit/s',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-034.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-034-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 034</name>']
for x in batch:
 source=x['source'].get('other',x['source'].get('one',''));target=x['target'].get('other',x['target'].get('one',''));xml.append('<message><source>'+escape(source)+'</source><translation>'+escape(target)+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-034.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
