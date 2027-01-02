from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
2091:[('så felen innehåller fullständig information','så posterna i felloggen innehåller fullständig information')],
2102:[('appens ursprungliga utvecklare','utvecklarna i appens ursprungsprojekt')],
2120:[('föra in exploateringskod','lägga in kod som utnyttjar sårbarheter')],
2126:[('fria och öppna källor','fritt och öppet konstruktionsunderlag'),('Men det pågår mycket lovande arbete.','Men det pågår mycket lovande arbete:')],
2136:[('är inlåsta för allmänheten genom proprietära licenser','hålls undan från allmänheten genom proprietära licenser')],
2137:[('staterna att gå med och börja bidra','staterna att gå med oss och börja bidra')]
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
