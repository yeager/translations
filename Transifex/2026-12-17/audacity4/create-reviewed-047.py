import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 1:'Särskilt tack',
 4:'Exporterar markerat ljud som %1',
 7:'Ta bort och stäng mellanrummet',
 14:'Inget spår är tillgängligt',
 18:'Återställ förinställningen',
 24:'Klipp ut och stäng mellanrummet (alla spår)',
 31:'Det går inte att läsa in projekt på nätet',
 35:'Första kontrollen',
 37:'Visa mikrofonens nivåmätare när ingen inspelning pågår',
 38:'Du har inga filer på nätet ännu',
 41:'Åtgärda klippning',
 43:'Alla sparade ändringar uppdateras nu i molnet.\nDu kan hantera filen på din sida med uppdaterade projekt på audio.com',
 47:'Ljudaktiveringsnivå',
 49:'Upprepad uppspelning',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-047.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-047-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 047</name>']
for x in batch:
 source=x['source'].get('other',x['source'].get('one',''));target=x['target'].get('other',x['target'].get('one',''));xml.append('<message><source>'+escape(source)+'</source><translation>'+escape(target)+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-047.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
