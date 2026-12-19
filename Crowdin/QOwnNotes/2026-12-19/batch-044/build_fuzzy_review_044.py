import json,re
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'fuzzy-review-list-new-batch-044.json').read_text())
fixes={
 '156':('Det går inte att öppna databasen på disken.','"diskdatabasen" is an awkward calque; the source means a database stored on disk.'),
 '3369':('Logg','A dock widget title is singular in the source; plural “Loggar” is incorrect.'),
 '3436':('Visa panelen %1','Natural word order for the dynamic dock panel title.'),
 '3524':('Avgränsare:','The CSV field is the delimiter, not a separator in the general sense; translate the UI label.'),
 '3526':('Välj CSV-filen du vill importera:','Remove the dated “Var god”; preserve the colon and imperative.'),
 '3551':('Läs in uppgifter från servern','Reload means read the tasks again from the server.'),
 '3561':('Du kan behöva starta om programmet för att ändringarna ska börja gälla.','Prefer standard Swedish “programmet” and idiomatic effect wording.'),
 '3583':('Kunde inte läsa bildfilen: %1','Add the definite article in the file error message; preserve %1.'),
 '3606':('Anteckningen har ändrats externt!','The existing translation is missing the auxiliary verb.'),
 '3630':('Skript','This is a menu/category heading; “Skript” is the concise Swedish UI label.'),
 '3656':('Välj en fil','Remove dated “Var god” from the instruction.'),
 '3695':('Plattform som stöds','Source is explicitly singular; current target is plural.'),
 '3784':('Sök efter skriptuppdateringar','Correct “script” to Swedish “skript”; compound without hyphen.'),
 '3791':('Exportera anteckningen som PDF (förhandsgranskning)','The existing target says “text” instead of preview.'),
 '3797':('&Exportera anteckningen som PDF (förhandsgranskning)','Same clear preview mistranslation; preserve the accelerator.'),
 '3808':('Borttagen','This is a trash-table column heading; “Slängd” is inappropriate for a note.'),
 '3832':('Tillåt redigering av alla anteckningar','Correct the ungrammatical compound in the existing target.'),
 '3912':('Sökningen nådde början och fortsätter från slutet.','FakeVim wrap message; translate the document boundary names, not as UPP/NED.'),
 '3914':('Sökningen nådde början utan träff för: %1','FakeVim boundary message; replace the literal UPP wording and keep %1 and colon.'),
 '3933':('Ändringsdatum','Evernote metadata field paired with “Created date”; use a natural Swedish field label.'),
 '4130':('Visar tillgängliga menyer med motsvarande åtgärder.','The existing target is unnatural; describe the toolbar editor tooltip directly.'),
 '4284':('%v av %m bokmärken har importerats','Correct the broken “bokmärk(er)” form and preserve both format placeholders.'),
 '4376':('Ersätt alla textförekomster','“Texthändelser” changes the meaning; this is find-and-replace.'),
 '4516':('Välj en katalog att länka till','Improve the awkward relative clause.'),
 '4518':('Alla filer','QFileDialog filter “Any files (*)” means all files, not eventual files.'),
 '4556':('-ize-ändelser','Translate the visible dictionary-variant label while preserving the literal -ize spelling variant.'),
 '4560':('-ise-ändelser utan accenter','Translate the dictionary-variant description; preserve -ise.'),
 '4562':('-ize-ändelser med accenter','Translate the dictionary-variant description; preserve -ize.'),
 '4564':('-ize-ändelser utan accenter','Translate the dictionary-variant description; preserve -ize.'),
 '4568':('medelstor','The source code maps “medium” to the dictionary size variant “med”.'),
 '4586':('med ё och äldre rysk stavning','This describes the Russian “yo” letter and old orthography; correct “gammal ryska”.'),
 '4620':('Tyska (Tyskland)','The source names the German (Germany) locale; translate the country instead of repeating the language.'),
 '4688':('Engelska (Australien)','Use the country name rather than the adjective for an English locale label.'),
 '4690':('Engelska (Kanada)','Use the country name rather than the adjective for an English locale label.'),
 '4984':('Visa/dölj programmet','Use standard Swedish “programmet” for the application UI.'),
 '5020':('Föregående anteckningsflik','“Previous” here means preceding tab, not earlier in time.'),
 '5044':('Mappen <b>%1</b> kan inte skapas eftersom den finns i listan över ignorerade undermappar! Det går att ändra under <i>Panelinställningar</i>.','Fix extra spaces inside markup tags and make the warning idiomatic; preserve markup and %1.'),
}
assert len(rows)==115 and len({r['stringId'] for r in rows})==115
review=[]; corrections=[]
for r in rows:
 sid=r['stringId']; item={**r,'reviewStatus':'reviewed','reviewBasis':'Compared with release v26.12.10 source context and surrounding UI/code; placeholders, formatting and semantic intent checked.','decision':'retain','proposedTarget':r['target'],'rationale':'Current Swedish is acceptable in context; fuzzy match flag alone is not a reason to alter it.'}
 if sid in fixes:
  new,why=fixes[sid]
  item.update(decision='correct',proposedTarget=new,rationale=why)
  corrections.append({'stringId':sid,'source':r['source'],'oldText':r['target'],'text':new,'translationId':r['translationId'],'isApproved':r['isApproved'],'qaIssuesStatus':r['qaIssuesStatus'],'context':r['context'],'rationale':why})
 review.append(item)
(D/'fuzzy-row-review-new-batch-044.json').write_text(json.dumps({'checkedAt':'2026-12-19','source':'QOwnNotes v26.12.10','reviewedStrings':len(review),'correctionStrings':len(corrections),'retainedStrings':len(review)-len(corrections),'rows':review},ensure_ascii=False,indent=2)+'\n')
(D/'fuzzy-corrections-new-batch-044.json').write_text(json.dumps(corrections,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrections':len(corrections),'retained':len(review)-len(corrections)},ensure_ascii=False))
