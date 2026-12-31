from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-alt-review-20261231/website-posts.sv.po'))
rules={123: [['genomsöktes _f-droid.org_, _guardianproject.info/fdroid_ och _apt.izzysoft.de/fdroid_ efter', 'skannades _f-droid.org_, _guardianproject.info/fdroid_ och _apt.izzysoft.de/fdroid_ efter']], 124: [['Janus-identifiering', 'identifiering av Janus-sårbarheten'], ['ett Janus-angrepp', 'ett utnyttjande av Janus-sårbarheten']], 129: [['helt verifierad fri programvara', 'fri programvara som har verifierats fullt ut']], 131: [['den ”appbutiksmodell”', 'den appbutiksmodell']], 138: [['funktioner som öppnade F-Droid som ekosystem och frångick modellen med en central server', 'funktioner som öppnade F-Droid-ekosystemet och frångick modellen med en central server']]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(20)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
