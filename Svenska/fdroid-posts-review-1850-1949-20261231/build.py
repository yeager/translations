from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-1750-1849-20261231/website-posts.sv.po'))
rules={1889: [['och felsökning av bing-regler', 'och lade till felsökning av Bing-regler']], 1893: [['end-to-end-kryptering', 'totalsträckskryptering']], 1904: [['Översättningar av appsammanfattningar söker en underhållare', 'Söker en underhållare för översättningar av appbeskrivningar']], 1941: [['Pi-hole®-instrumentpanelen', 'instrumentpanelen för Pi-hole®']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(1850,1950)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
