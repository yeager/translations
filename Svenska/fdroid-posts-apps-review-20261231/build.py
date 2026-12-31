from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-alt-review-20261231/website-posts.sv.po'))
rules={226: [['Bättre tur nästa gång!', 'Bättre lycka nästa gång!']], 228: [['via wifi och Bluetooth', 'via Wi-Fi och Bluetooth']], 231: [['Säker meddelandehantering på arbetsplatsen', 'Säker meddelandekommunikation på arbetsplatsen']], 232: [['Säker VPN-tunnel för nätverk av nästa generation', 'Säker VPN-tunnel av nästa generation']], 236: [['utan att själv bli följd', 'utan att själv bli spårad']], 242: [['utm-parametrar', 'UTM-parametrar']]}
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
