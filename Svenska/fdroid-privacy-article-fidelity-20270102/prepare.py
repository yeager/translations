from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
2145:[('utan en fråga för varje app','utan att användaren behöver bekräfta varje avinstallation')],
2149:[('Den här omgången arbete','Den här omgången av arbetet'),('Det är en bra nödsignal','Det är en bra knapp för att utlösa nödåtgärder')],
2155:[('Flashminnen kan ge mycket hög överföringshastighet när de är lätta att flytta mellan enheter.','Flashminnen ger mycket hög överföringshastighet och är lätta att flytta mellan enheter.'),('med `fdroid mirror`, till exempel så här','med `fdroid mirror`, till exempel så här:')],
2169:[('Den har för närvarande','Den har vid tiden för artikeln'),('Den har också visat sig vara något ömtålig','Den har också visat sig vara något instabil')]
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
