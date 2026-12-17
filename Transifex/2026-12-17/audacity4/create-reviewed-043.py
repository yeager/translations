import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 4:'Aktivera högkontrastläge',
 5:'Bandspärrfilter',
 8:'Sträck ut etiketten åt höger',
 11:'Minskar det dynamiska omfånget, det vill säga skillnaden mellan starka och svaga ljudpartier.',
 12:'Inte angivet',
 15:'Fick %1 när enheterna öppnades\n',
 16:'Spårets samplingsfrekvens ändrades',
 17:'Slå samman de markerade klippen',
 19:'omarkerad',
 21:'Kan inte läsa förinställningen från ”%1”',
 23:'Lös upp gruppen',
 25:'FFmpeg: FEL – Det går inte att skapa kontexten för utdataformatet.',
 31:'Flytta uppspelningsmarkören till markeringens slut',
 32:'Uppdaterades till %1 %2',
 33:'Dela stereospåret till mono (vänster/höger)',
 40:'Det gick inte att koda förinställningen från ”%1”',
 42:'Paulstretch passar endast för extrem tidsutsträckning eller en ”stasis”-effekt',
 44:'Utsignalens förstärkning',
 46:'Muxningshastighet',
 47:'Spara automatiskt var',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-043.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-043-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 043</name>']
for x in batch:
 source=x['source'].get('other',x['source'].get('one',''));target=x['target'].get('other',x['target'].get('one',''));xml.append('<message><source>'+escape(source)+'</source><translation>'+escape(target)+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-043.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
