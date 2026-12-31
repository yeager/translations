from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-docs-semantic-review-20261230/website-docs.sv.po'))
rules={
267:[('över 20 år','20 år eller mer'),('Androids signeringsnycklar förvaras säkert','signeringsnycklar för Android-appar förvaras säkert')],
268:[('som för APK-signering','som för signeringsnycklar till APK-filer')],
858:[('när de har verifierats','när byggenas reproducerbarhet har verifierats')],
1415:[('Vi hjälper utvecklare av appar','Vi hjälper originalutvecklarna av appar')],
1416:[('mellan originalutvecklarens bygge och vårt ombygge','från originalutvecklarens bygge till vårt återskapade bygge')]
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
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
