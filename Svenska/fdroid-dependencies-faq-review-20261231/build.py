from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-signatures-faq-review-20261231/website-docs.sv.po'))
rules={873: [['en jar-fil', 'en JAR-fil']], 876: [['Dessa förråd är värd för användarförråd också. De ingår inte', 'Dessa förråd innehåller ibland även användarförråd. Användarförråden ingår inte']], 877: [['direkt eller som undermodul', 'direkt i projektet eller som undermodul']], 882: [['e.g. through', 'till exempel via'], ['or [maplibre]', 'eller [maplibre]']], 884: [['Mycket av Android är fri programvara med öppen källkod, men mycket är det inte alls.', 'Stora delar av Android är fri programvara med öppen källkod, men andra delar är det inte.']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(869,886)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
