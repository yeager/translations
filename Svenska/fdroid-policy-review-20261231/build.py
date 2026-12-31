from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-conduct-review-20261231/website-docs.sv.po'))
rules={751: [['misstag som de som svarar oavsiktligt gör', 'oavsiktliga misstag i svaren']], 759: [['kan äventyra, eller förefalla äventyra, personens ansvar att agera', 'kan äventyra, eller förefalla äventyra, personens förmåga att agera']], 764: [['Oberoende granskare kan behöva utses när konflikter inte kan lösas, när den motstridiga relationen bryts eller när andra begränsande åtgärder vidtas.', 'Om konflikter inte kan lösas kan det krävas att oberoende granskare utses, att den berörda relationen bryts eller att andra begränsande åtgärder vidtas.']], 766: [['dess delegater', 'dess utsedda företrädare']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(751,771)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
