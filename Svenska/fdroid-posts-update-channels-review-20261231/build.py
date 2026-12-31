from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-alt-review-20261231/website-posts.sv.po'))
rules={43: [['det större F-Droid-ekosystemet', 'F-Droids bredare ekosystem']], 46: [['skrapar andra appbutiker efter APK-filer', 'hämtar APK-filer genom att skrapa andra appbutiker']], 47: [['skickas via Bluetooth, hämtas direkt', 'skickas via Bluetooth eller hämtas direkt']], 55: [['inkludera biblioteket i APK-filer', 'inkludera biblioteken i APK-filer']], 58: [['offentliga wifi-hotspotar', 'offentliga Wi-Fi-anslutningspunkter']], 59: [['Mobilbutik som erbjuder', 'Mobiltelefonbutik som erbjuder']]}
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
