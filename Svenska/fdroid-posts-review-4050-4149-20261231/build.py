from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-3950-4049-20261231/website-posts.sv.po'))
rules={4052: [['under det juridiska paraply som', 'inom den juridiska ram som']], 4093: [['immuna mot påtryckningar', 'skyddade mot alla påtryckningar']], 4096: [['när den inte gör det', 'när den saknar betydelse']], 4117: [['En definierad styrelse', 'En tydligt definierad styrelse']], 4124: [['utbilda våra bidragsgivare om hur', 'informera våra bidragsgivare om hur']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(4050,4150)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
