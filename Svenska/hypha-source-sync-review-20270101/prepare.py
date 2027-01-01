from pathlib import Path
import polib,json
r=Path(__file__).resolve().parent
p=polib.pofile(str(r/'active.po'))
translations={
 "Multiple accounts found":"Flera konton hittades",
 "You can't accept this invitation because there are multiple accounts with your email address. Please contact site administrators.":"Du kan inte acceptera inbjudan eftersom flera konton har din e-postadress. Kontakta webbplatsens administratörer."
}
ledger=[]
for source,sv in translations.items():
 e,=[e for e in p if e.msgid==source and not e.obsolete]
 assert not e.msgstr and not e.fuzzy
 e.msgstr=sv
 ledger.append(dict(source=source,translation=sv))
p.save(str(r/'candidate-sv.po'))
f=polib.POFile();f.metadata=p.metadata
for e in p:
 if e.msgid in translations:f.append(e)
f.save(str(r/'focused.po'))
(r/'text.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
(r/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
