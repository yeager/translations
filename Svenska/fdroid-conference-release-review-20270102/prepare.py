from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1539:[('DAVdroid heter numera','**DAVdroid** heter numera'),('och interna förbättringar.','och interna ändringar.')],
1566:[('men jag glömmer säkert några, 35c3 Schedule','men jag glömmer säkert några. 35c3 Schedule')],
1568:[('alla frågor kring närhet och frånkoppling i en app','alla frågor kring närhetsfunktioner och användning utan nätanslutning')],
1592:[('Den kommer därför också att visas för automatisk installation','Den kommer också att erbjudas för automatisk installation')],
1595:[('kan begränsa läckage av data till Facebooks servrar','kan hindra data från att läcka till Facebooks servrar')]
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
