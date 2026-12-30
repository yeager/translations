import json,polib,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
base=root.parent
spec={
 'apcupsd':[
  ('System Administration','Systemadministration','setup.php','auth_augment_roles'),
  ('Site Name','Platsnamn','upses.php',"__('Site Name'")],
 'slowlog':[
  ('Shift Time Backward','Flytta tiden bakåt','slowlog.php',"__esc('Shift Time Backward'"),
  ('Shift Time Forward','Flytta tiden framåt','slowlog.php',"__esc('Shift Time Forward'"),
  ('Import Status','Importstatus','slowlog.php',"__('Import Status'")]
}
src={'apcupsd':Path('/tmp/cacti-followup-source/apcupsd'),'slowlog':Path('/tmp/cacti-slowlog-review-20261230')}
rows=[];po=polib.POFile()
po.metadata={'Project-Id-Version':'Cacti Swedish review','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for component,items in spec.items():
 catalog=polib.pofile(str(base/f'cacti-current-catalog-audit/catalogs/{component}.po'))
 for source,after,file,needle in items:
  e=catalog.find(source);assert e and not e.obsolete and not e.fuzzy
  path=src[component]/file;data=path.read_bytes();lines=data.decode().splitlines()
  matches=[i for i,line in enumerate(lines,1) if needle in line and (source in line or source=='System Administration' and source in line)]
  assert matches,(component,source)
  rows.append(dict(component=component,source=source,before=e.msgstr,after=after,file=file,lines=matches,sha256=hashlib.sha256(data).hexdigest()))
  po.append(polib.POEntry(msgctxt=component,msgid=source,msgstr=after))
(root/'delta.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
po.save(str(root/'review.po'))
(root/'text.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
print(len(rows),'granskade')
