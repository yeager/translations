import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-live-joined.json'));rows=live[40:80]
fixes={
'Decrypting credentials':({'other':'Dekrypterar inloggningsuppgifterna'},'Rättar den uppenbara dubbleringen ”inloggningsinloggningsinloggningsuppgifterna” och använder Passmans etablerade term.'),
'Skipping unlabeled credential':({'other':'Hoppar över en inloggningsuppgift utan etikett'},'Källan avser en credential i singular. Måltexten får korrekt numerus och idiomatisk svensk ordföljd.'),
'Skipping credential, missing label on line {{line}}':({'other':'Hoppar över inloggningsuppgiften: etikett saknas på rad {{line}}'},'Källan avser en credential i singular. Kolon ersätter engelsk kommaskarv och meningen blir grammatisk.'),
'Missing an importer? Click here to try it with the generic CSV importer.':({'other':'Saknar du en importfunktion? Klicka här för att prova den generella CSV-importfunktionen.'},'”Importerare” avser normalt en person/organisation på svenska; här är det en programfunktion. Översättningen använder rätt produktterm.'),
'Import credentials':({'other':'Importera inloggningsuppgifter'},'Tar bort en upprepad sammansättningsdel och behåller den etablerade termen för Passman-poster.'),
'Export credentials':({'other':'Exportera inloggningsuppgifter'},'Tar bort en upprepad sammansättningsdel och behåller den etablerade termen för Passman-poster.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, occurrences och Passman-kontext. Befintlig svenska är korrekt och platshållare/grammatik bevaras.'))
 assert set(target)==set(row['source'])
 result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman','resource':'passman','resource_id':'o:nextcloud:p:nextcloud:r:passman','review_date':'2026-12-14','batch_number':2,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-reviewed-batch-002-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
