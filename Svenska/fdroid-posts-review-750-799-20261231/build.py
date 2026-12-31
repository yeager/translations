from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-650-749-20261231/website-posts.sv.po'))
rules={755: [['karttileservern', 'servern för kartrutor'], ['kartplattor', 'kartrutor']], 756: [['cykelvägens avskiljning', 'hur cykelvägen är avskild från övrig trafik']], 759: [['är avsett', 'är avsedd'], ['intressant plats', 'plats av intresse']], 780: [['Med det menar jag', 'Med det menar vi']], 790: [['att be användarna', 'att be användarna']], 793: [['och försöker också', 'och försökte också']], 799: [['för att de hittade granskaren', 'för att de hittade granskaren och stod för kostnaden för granskningen']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(750,800)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
