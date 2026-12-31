from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-nightly-review-20261231/website-docs.sv.po'))
rules={
1327:[('APK-filen driftsätts','APK-filen publiceras')],
1333:[('Utgåvekanaler','Utgivningskanaler')],
1343:[('Fingeravtryck för APK-signaturcertifikatet','Fingeravtryck för APK-signaturcertifikatet:')],
1345:[('APK-signeringsnyckel','APK-signeringsnyckel:')],
1347:[('Det fullständiga signerarcertifikatet','Det fullständiga signerarcertifikatet:')],
1356:[('Utgåvekommando','Kommando för utgivning')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1326,1366)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
