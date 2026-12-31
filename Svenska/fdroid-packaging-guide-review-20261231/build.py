from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-signing-process-review-20261231/website-docs.sv.po'))
rules={
1840:[('Förstå byggmetadata','Så fungerar byggmetadata')],
1850:[('checkas `commit` ut','hämtas den angivna incheckningen `commit`')],
1853:[('Köraren för checkupdates går varje dag igenom','Verktyget `checkupdates` går varje dag igenom')],
1863:[('olika bibliotek med maskinkod','olika nativa bibliotek')],
1869:[('saknar maskinkod','saknar nativ kod')],
1877:[('De första byggmetadatan','De ursprungliga bygguppgifterna')],
1881:[('klona _fdroiddata_ och _fdroidserver_ ytligt','klona _fdroiddata_ och _fdroidserver_ med begränsad historik')]
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1836,1886)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
