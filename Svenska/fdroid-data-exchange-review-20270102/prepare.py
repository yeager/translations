from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1309:[('kan den nu byggas [reproducerbart]','kan Briar nu byggas [reproducerbart]')],
1327:[('binärfiler av fri programvara','fria binärfiler')],
1355:[('med följande ändringar','med följande ändringar:')],
1384:[('En så kallad planet samlar bloggar från medlemmar i gemenskapen','En så kallad planet samlar blogginlägg från medlemmar i gemenskapen')],
1396:[('nyckel–värde-avbildningar','avbildningar av nycklar på värden')],
1398:[('en ny rullningsfunktion som aktiveras genom att röra vid skärmkanten','en ny funktion för att rulla genom att röra vid skärmkanten')]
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
