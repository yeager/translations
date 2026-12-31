from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-descriptions-review-20261231/website-docs.sv.po'))
rules={
43:[('anges i byggmetadata','anges i byggmetadatafilen')],
48:[('Gradle-modulens rot','roten av Gradle-modulen')],
60:[('*fdroiddata*-underkataloger','underkataloger i *fdroiddata*')],
67:[('även lokaliserade sådana','även filer med lokaliserade texter')],
69:[('båda de föregående alternativen','båda de föregående alternativen')],
73:[('bidrar vi till att hålla oss säkra','bidrar vi till säkerheten')],
75:[('fråga efter information om','hämta information om')],
82:[('F-Droid-märken','F-Droid-märken')]
}
del rules[69],rules[82]
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if before==e.msgstr: continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(40,85)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
