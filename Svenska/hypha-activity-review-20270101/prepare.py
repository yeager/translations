from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'candidate-sv.po'))
repl={'assign project form approver':'tilldelade en godkännare för projektformuläret','approve invoice':'godkände fakturan','remove task':'tog bort uppgiften','invite co-applicant':'bjöd in en medsökande'}
changes=[];f=polib.POFile();f.metadata=p.metadata
for e in p:
 if e.obsolete or e.msgid not in repl:continue
 assert not e.fuzzy
 before=e.msgstr;e.msgstr=repl[e.msgid]
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,translation=e.msgstr))
 f.append(e)
assert len(changes)==4
p.save(str(r/'catalog.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
