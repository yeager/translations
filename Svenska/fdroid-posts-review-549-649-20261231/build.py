from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-500-548-20261231/website-posts.sv.po'))
rules={569: [['mjukt spel', 'mjukt spelande']], 570: [['en ny bakände', 'en ny serverdel']], 576: [['FOSS-variant', 'variant med fri och öppen källkod']], 618: [['intressanta platser', 'platser av intresse']], 621: [['dörrens status', 'om dörren är öppen eller stängd']], 626: [['bioritm', 'biorytm']], 637: [['den molnfria versionen', 'versionen utan molnintegration']], 639: [['bestående filtrering', 'filter som sparas']], 642: [['kartplattor', 'kartbilder']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(549,650)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
