from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-alt-review-20261231/website-posts.sv.po'))
rules={61: [['intressant initiativ', 'intressant grepp']], 64: [['innehåller normalt tusentals', 'ger normalt tillgång till tusentals']], 65: [['Wifi-antenn', 'Wi-Fi-antenn']], 66: [['wifi-nät', 'Wi-Fi-nät'], ['wifi-router', 'Wi-Fi-router']], 68: [['spanska appmetadata', 'appmetadata på spanska']], 71: [['deras wifi', 'deras Wi-Fi-nät']], 76: [['Dessa <a', 'Dessa paket, <a'], ['Paquete Semanal</a> innehåller', 'Paquete Semanal</a>, innehåller']]}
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
