from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-alt-review-20261231/website-posts.sv.po'))
rules={202: [['Ett av [Matrix](https://matrix.org/)s projekt inom GSoC', 'Ett av projekten inom GSoC hos [Matrix](https://matrix.org/)']], 209: [['Det finns en uppdatering som rättar att Yalp Store inte kunde hitta några appuppdateringar.', 'En uppdatering rättar ett fel som gjorde att Yalp Store inte kunde hitta appuppdateringar.']], 219: [['uppdatera massor av saker', 'uppdatera en mängd komponenter']], 220: [['uppströmsprojektet', 'ursprungsprojektet']], 224: [['men det påverkar även', 'men felet påverkade även']]}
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
