from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-dependencies-faq-review-20261231/website-docs.sv.po'))
rules={886: [['”ant” och ”gradle”', '”Ant” och ”Gradle”'], ['”maven”', '”Maven”']], 888: [['”gradle”', '”Gradle”']], 890: [['originalutvecklarnas', 'ursprungsutvecklarnas']], 899: [['Version Code, Androids system för versionsnumrering, är högre', 'versionskoden, Androids system för versionsnumrering, är högre']], 901: [['Det markerar alltid den senaste tillgängliga versionen som är kompatibel med enheten som en uppdatering.', 'Det markerar alltid den tillgängliga, kompatibla version som har högst versionskod som en uppdatering.']], 903: [['som det faktiskt använder', 'som den faktiskt använder']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(886,905)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
