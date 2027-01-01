from pathlib import Path
import polib,json
base=Path('../fdroid-semantic-followup-20270101')
fixes={
 'Bättre tur nästa gång!':'Hoppas det går bättre nästa gång!',
 'ett pålitligt finansieringsflöde':'en stabil löpande finansiering',
 'gemenskapens innovation':'innovation som drivs av gemenskapen',
 'hela arkivets tillförlitlighet':'hela paketförrådets tillförlitlighet',
}
report=[];focus=polib.POFile()
for n in ['docs','pages','posts']:
 p=polib.pofile(str(base/f'website-{n}.sv.po'));focus.metadata=p.metadata
 for e in p:
  for a,b in fixes.items():
   if a in e.msgstr:
    old=e.msgstr;e.msgstr=old.replace(a,b)
    report.append(dict(component=n,source=e.msgid,before=old,after=e.msgstr));focus.append(e)
 p.save(f'website-{n}.sv.po')
assert len(report)==len(fixes)
focus.save('focused.po')
Path('changes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
Path('text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
