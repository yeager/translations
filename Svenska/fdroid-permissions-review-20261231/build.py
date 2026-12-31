from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-client-faq-review-20261231/website-docs.sv.po'))
rules={910: [['vid byte av appar med enheter i närheten', 'när du utbyter appar med enheter i närheten']], 912: [['vid byte av appar med enheter i närheten', 'när du utbyter appar med enheter i närheten']], 914: [['ansluta till en enhet i närheten för att byta appar', 'ansluta till en enhet i närheten för att utbyta appar']], 916: [['Wi-Fi-åtkomstpunktsläget', 'läget för Wi-Fi-åtkomstpunkt']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(905,923)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
