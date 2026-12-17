import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 1:'Det går inte att tillämpa VST3-förinställningsfilen %1',
 5:'Fäll ihop alla spår',
 11:'Det går inte att exportera ljud till %1',
 12:'Växla sololäge för fokuserat spår',
 14:'Det går inte att förhandsgranska.\n\nFör den aktuella ljudmarkeringen är den högsta inställningen för\n”Tidsupplösning” %1 sekunder.',
 15:'Flyttade %1 uppåt i %2',
 17:'VST3-modulfel: %1',
 23:'Laddar ned ljud från molnet…',
 25:'Inga ljud hittades.~%~\n                Försök att sänka ”Tröskelnivå (dB)”.',
 32:'Spola tillbaka till början',
 34:'Det finns även flera nya kortkommandon som ger snabb åtkomst till olika raderingsbeteenden. Läs mer under %2.',
 37:'Systemets standardinställning',
 38:'Dela projektets ljud med miljontals lyssnare på den här kostnadsfria strömningsplattformen',
 48:'En annan åtgärd för det här språket har redan startats',
 50:'Återställ standardinställningarna',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-039.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-039-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 039</name>']
for x in batch:
 source=x['source'].get('other',x['source'].get('one',''));target=x['target'].get('other',x['target'].get('one',''));xml.append('<message><source>'+escape(source)+'</source><translation>'+escape(target)+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-039.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
