from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-quality-policy-review-20261231/website-docs.sv.po'))
rules={
1205:[('problem med beroendelösningen','problem med att lösa beroenden')],
1225:[('Windows-sökvägen till din nyckellagring','sökvägen i Windows till ditt nyckellager')],
1229:[('Python 3-versionen','Python 3-versionen'),('Python-miljö','Python-miljö')],
1234:[('32-bitars binärfiler','32-bitarsbinärfiler'),('så det måste vara installerat och konfigurerat','så du måste installera och konfigurera det')],
1236:[],
1231:[('i CI-testerna https','i CI-testerna på https')]
}
del rules[1236],rules[1229]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1205,1246)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
