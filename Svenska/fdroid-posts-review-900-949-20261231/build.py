from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-850-899-20261231/website-posts.sv.po'))
rules={907: [['inbyggda men inte föraktiverade förråd', 'inbyggda förråd som inte är aktiverat som standard']], 911: [['Ordspel med pussel', 'Ordpusselspel']], 922: [['**Redigering:**', '**Uppdatering:**']], 924: [['Android-gränssnitt för PSLab-hårdvara', 'Pocket Science Lab, ett Android-gränssnitt för PSLab-hårdvara']], 931: [['wifi', 'Wi-Fi']], 932: [['wifi', 'Wi-Fi']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(900,950)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
