from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-mirror-setup-review-20261231/website-docs.sv.po'))
rules={
1695:[('med det som Android redan tillhandahåller','med de skydd som Android redan tillhandahåller')],
1696:[('Ett förråd definieras framför allt av att det har en unik signeringsnyckel','Ett förråd definieras framför allt av sin unika signeringsnyckel')],
1706:[('som för f-droid.org och guardianproject.info är helt frånkopplad','som för f-droid.org och guardianproject.info är helt frånkopplad från nätet')],
1709:[('enkelt Tor-stöd','enkelt stöd för Tor')],
1710:[('klientkontroll av HTTP ETag-cachen','klientens kontroll av HTTP ETag-cachen')],
1713:[('genomföra::','genomföra:')],
1715:[('fastnålat TLS-certifikat inbyggt i klientappen','TLS-certifikat som klientappen kontrollerar mot ett inbyggt exemplar')],
1735:[('Vi tar gärna emot fler donationer av sådana domäner!','Vi tar gärna emot fler sådana domäner som donation!')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1686,1736)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
