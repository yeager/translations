from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-alt-review-20261231/website-posts.sv.po'))
rules={164: [['systemets installationsskärm', 'systemets installationsdialog']], 167: [['från måndagen den 22 januari till fredagen den 26 januari', 'från måndag 22 januari till fredag 26 januari']], 173: [['bara F-Droids egna donationsknappar syns tydligt, och inte apparnas', 'bara F-Droids egna donationsknappar syns tydligt medan apparnas inte gör det']], 174: [['ett mycket mer fullständigt index', 'ett betydligt fullständigare index']], 179: [['Senast uppdaterad ändras nu korrekt', 'fältet Senast uppdaterad ändras nu korrekt']]}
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
