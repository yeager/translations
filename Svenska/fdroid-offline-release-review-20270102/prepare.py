from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1001:[('nya [F-Droid-tröjor]','nya [F-Droid-sweatshirtar]')],
1023:[('kör övervakande appar i en isolerad profil','kör appar som kan övervaka användaren i en isolerad profil')],
1076:[('har reglerna för maskering förbättrats, liksom autostart, mörkt tema och stöd för Android TV.','har reglerna för maskering förbättrats. Appen har också fått autostart, mörkt tema och stöd för Android TV.')],
1080:[('stänga av röstvägledning under telefonsamtal','automatiskt stänga av röstvägledningen under telefonsamtal')],
1083:[('Favoriter förblir markerade efter flytt','Flyttade objekt behåller sin favoritmarkering')],
1092:[('kontakt- och konferansinformationen','kontakt- och konferensinformationen')]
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
