from pathlib import Path
import polib,json,os
root=Path(__file__).resolve().parent
src=root.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'
po=polib.pofile(str(src))
record=root/'changes.json'
if record.exists():
 existing=json.loads(record.read_text())
 values={e.msgid:e.msgstr for e in po}
 if all(values.get(c['source'])==c['after'] for c in existing):
  print('Draft already contains the recorded changes')
  raise SystemExit
changes=[]
for e in po:
 before=e.msgstr
 if e.msgid.startswith('Firstly, it depends on the license:'):
  assert 'kopierarna inte publicerar' in before and 'din app har GPLv3' in before
  e.msgstr=before.replace('din app har GPLv3','din app är licensierad under GPLv3').replace('kopierarna inte publicerar','de som plagierat appen inte publicerar')
 elif e.msgid.startswith('Ideally all of these practices would be put into place'):
  assert 'Helst skulle alla dessa åtgärder införas' in before
  e.msgstr=before.replace('Helst skulle alla dessa åtgärder införas','Helst skulle man införa alla dessa åtgärder')
 if before!=e.msgstr:changes.append({'source':e.msgid,'before':before,'after':e.msgstr})
assert len(changes)==2
(root/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
q=polib.POFile();q.metadata=po.metadata
for e in po:
 if any(e.msgid==c['source'] for c in changes):q.append(e)
q.save(str(root/'focused.po'))
(root/'focused.txt').write_text('\n'.join(e.msgstr for e in q)+'\n')
po.save(str(root/'candidate.po'))
if '--apply' in __import__('sys').argv:
 tmp=src.with_suffix('.tmp');tmp.write_bytes((root/'candidate.po').read_bytes());os.replace(tmp,src)
print('Prepared',len(changes),'changes')
