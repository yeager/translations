import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 5:'Det gick inte att uppgradera projektschemat.\n\nFilen kan vara skadad eller skrivskyddad.',
 6:'”%1” är en krypterad ljudfil.\nSådana filer kommer vanligen från en musikbutik på nätet.\nAudacity kan inte öppna den här filtypen eftersom den är krypterad.\nFörsök spela in filen i Audacity eller bränn den till ljud-CD och\nextrahera sedan CD-spåret till ett ljudformat som stöds, till exempel WAV eller AIFF.',
 8:'Om du väljer ”Ja” tas de markerade projekten bort direkt och permanent.',
 9:'Slå på ljudet för alla spår',
 11:'Klipp ut och stäng mellanrummet (per spår)',
 16:'Redigera klippenveloppen',
 23:'Fel när språket hämtades',
 27:'Kunde inte exportera till ”%1”: målmappen kunde inte skapas. Kontrollera att sökvägen är giltig och att du har behörighet att skriva till den.',
 32:'Visa RMS-värden i vågformen',
 35:'Markera från spårets början till markören',
 36:'Zoomprecision med musen:',
 47:'Det går inte att ansluta till audio.com',
 49:'Spårformatet ändrades',
 50:'Ljudströmmen kunde inte återställas efter att ljudenheterna genomsökts på nytt.',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-037.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-037-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 037</name>']
for x in batch:
 source=x['source'].get('other',x['source'].get('one',''));target=x['target'].get('other',x['target'].get('one',''));xml.append('<message><source>'+escape(source)+'</source><translation>'+escape(target)+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-037.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
