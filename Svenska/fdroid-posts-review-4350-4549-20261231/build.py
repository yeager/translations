from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-4250-4349-20261231/website-posts.sv.po'))
rules={4352: [['Det tål att påminna om', 'Det är värt att påminna om']], 4359: [['avstår dina medborgares rättigheter', 'ger upp dina medborgares rättigheter']], 4416: [['arbetat med Android-utveckling då', 'arbetat med Android-utveckling vid det tillfället']], 4466: [['gemensam betydelse', 'gemensamt genomslag']], 4489: [['Helt tack vare', 'Uteslutande tack vare']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(4350,4550)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
