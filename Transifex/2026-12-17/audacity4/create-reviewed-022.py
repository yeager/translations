import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 4:'Det här skapar en zip-fil med information om din %1-konfiguration som hjälper utvecklarna att felsöka eventuella problem. Du kan granska filens innehåll innan du skickar den till någon.',
 6:'Det går inte att ändra ljudinställningarna',
 15:'Det gick inte att exportera ljudet',
 18:'FFmpeg: FEL – Det gick inte att skriva en ljudram till utdatafilen.',
 20:'Antal kanaler',
 24:'Asymmetriska höjder för stereokanalerna',
 25:'Auktoriseringen misslyckades',
 32:'Versionen saknar troligen stöd för den här kodeken.',
 34:'Korta ned tysta partier',
 36:'Samma som spårets färg',
 46:'En arbetsyta med namnet ”%1” finns redan. Välj ett annat namn.',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-022.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-022-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 022</name>']
for x in batch:xml.append('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-022.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
