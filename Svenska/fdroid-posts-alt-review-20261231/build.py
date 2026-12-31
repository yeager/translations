from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-language-pass-20261230/website-posts.sv.po'))
rules={
31:[('![Version ','![Version ')],
91:[('![App Details]','![Appinformation]'),('![Search]','![Sök]'),('![Updates]','![Uppdateringar]')],
191:[('You can also fund the further development of Liberapay through Liberapay itself here:','Du kan också finansiera den fortsatta utvecklingen av Liberapay via Liberapay självt här:')]
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps([31,91,191,1591,3941])+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
