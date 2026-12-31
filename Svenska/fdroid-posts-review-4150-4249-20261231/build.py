from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-4050-4149-20261231/website-posts.sv.po'))
rules={4165: [['alla borttagningar', 'alla åtgärder för borttagning']], 4180: [['ett tydligt besked', 'en tydlig uppgift']], 4193: [['Apples granskningsprocess', 'Apples granskningsförfarande']], 4230: [['Förtroende uppnås', 'Förtroende skapas']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(4150,4250)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
