import json
from pathlib import Path
P=Path(__file__).parent
rows=[r for r in json.loads((P/'live-rows.json').read_text()) if r['resource'].endswith(':admin-manual')][1100:1150]
fixes={1123:'Nytt namn',1136:'Komponenten för användargrupper är inte längre specifik för funktionen för åtkomstkontroll, utan används även i andra sammanhang. Det gör till exempel att du kan ändra åtkomstgruppen för autentiseringsnycklar till Entra ID-grupper. Befintliga funktioner påverkas inte, men de berörda konfigurationsnycklarna har bytt namn så att namnen motsvarar det utökade användningsområdet. Mer information finns i nästa underavsnitt.',1145:'Webb-API:t har ändrats så att slutpunkten ``/api/v1/user`` inte längre returnerar sessions-ID:t. Använd i stället den nya slutpunkten ``/api/v1/session``, som även ger ytterligare information om sessionen.',1148:'Veyon 4.7 är den sista delversionsserien i Veyon 4. En av de mest efterlängtade funktionerna är den nya menyn för skärmval i fjärråtkomstfönstret. Prestandan och svarstiden har också förbättrats genom en omarbetad mekanism för att skicka och ta emot styrmeddelanden. Dessutom har flera problem från tidigare versioner åtgärdats.',1150:'Problem med binärkompatibilitet mellan olika versioner av LibVNCServer och LibVNCClient har åtgärdats.'}
props=[]
for n,t in fixes.items():
 r=rows[n-1101]
 props.append({'row':n,'translation_id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':r['target_forms'],'target':t,'basis':'Radgranskning av Veyons administratörsmanual. Terminologi, teknisk innebörd och svensk språkform kontrollerade.'})
(P/'review-batch-044.json').write_text(json.dumps(props,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-044-input.txt').write_text('\n'.join(x['target'] for x in props)+'\n')
records=[]
for i,r in enumerate(rows,1101):
 p=next((x for x in props if x['row']==i),None)
 reviewed={'other':p['target']} if p else r['target_forms']
 records.append({'project':'veyon','resource':r['resource'],'resource_row':i,'translation_id':r['translation_id'],'source':r['source_forms'],'old_target':r['target_forms'],'reviewed_target':reviewed,'review_status':'corrected-awaiting-readback' if p else 'reviewed-unchanged','row_by_row_reviewed':True,'review_note':'Radgranskad engelsk källtext och svensk måltext. Källkodsliknande inställningsnycklar, versionsnummer och RST-kodmarkeringar jämförda; terminologi och begriplighet kontrollerade.'})
(P/'reviewed-rows-041.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
print('proposals',len(props),'rows reviewed',len(records))
