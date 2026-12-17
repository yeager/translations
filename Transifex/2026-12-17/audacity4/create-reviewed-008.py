import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={1:'Slå på ljudet för markerade spår',11:'Tröskel (lägre värde ger högre känslighet)',16:'Värdelistepanel',24:'Objekten flyttades',40:'sorterade i fallande ordning',43:'Om du vill exportera med anpassad kanalmappning måste effekterna på huvudspåret stängas av tillfälligt.\n\nEffekterna på huvudspåret aktiveras igen efter exporten.'};batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];t={'other':fixes.get(i,old.get('other',''))};batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':t,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-008.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-008-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n');xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed existing rows 101-150</name>']
for x in batch:xml.append('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-008.ts').write_text('\n'.join(xml)+'\n');print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
