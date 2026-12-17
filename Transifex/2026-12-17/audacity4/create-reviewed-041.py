import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 1:'Logga in för att visa dina projekt på nätet',
 2:'Det gick inte att ange klassinformation för förinställningen ”%1”',
 3:'Växla zoomnivå',
 4:'Ta bort spåret',
 8:'Bakom den här dialogrutan finns avsnittet ”Lär dig”, där du hittar handledningar som hjälper dig att komma igång\n(Videohandledningar kräver internetanslutning)',
 16:'Återhämtningstid',
 25:'Systemets standardinställning',
 26:'Ange uppspelningsnivå',
 38:'Markera ett spår för inspelning med förlyssning.',
 45:'Inaktiverad text',
 46:'Etiketterna flyttades',
 47:'Etiketten flyttades',
 50:'Visa listan med notgraveringsalternativ',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-041.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-041-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 041</name>']
for x in batch:
 source=x['source'].get('other',x['source'].get('one',''));target=x['target'].get('other',x['target'].get('one',''));xml.append('<message><source>'+escape(source)+'</source><translation>'+escape(target)+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-041.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
