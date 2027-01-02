import json,polib
from pathlib import Path
a=json.loads(Path('cleanup.en.json').read_text());b=json.loads(Path('cleanup.sv.json').read_text())
edits={
'orphans.purgedBlocked':'; poster behölls för filer som dök upp igen ({{count, number}})',
'duplicates.keptGroups':'Grupper markerade för att behålla alla filer: {{count, number}}',
'duplicates.unkeptGroups':'Grupper borttagna från Behållna: {{count, number}}',
}
log=[];p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for k,v in edits.items():
 log.append(dict(key=k,source=a[k],old=b[k],new=v));b[k]=v
 p.append(polib.POEntry(msgctxt=k,msgid=a[k],msgstr=v))
Path('cleanup.candidate.json').write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n')
Path('changes.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
p.save('focused.po');Path('focused.txt').write_text('\n'.join(edits.values()))
full=polib.POFile();full.metadata=p.metadata
for k in a:full.append(polib.POEntry(msgctxt=k,msgid=a[k],msgstr=b[k]))
full.save('catalog.po');Path('all.txt').write_text('\n'.join(b.values()))
