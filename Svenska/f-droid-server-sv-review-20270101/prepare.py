from pathlib import Path
import sys,json,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
if not (p/'original.po').exists():
 r=session.get(BASE+'/api/translations/f-droid/fdroidserver/sv/file/',timeout=90);r.raise_for_status()
 (p/'original.po').write_bytes(r.content)
rows=json.loads((p.parent/'swedish-weblate-inventory-20270101/suggestions.json').read_text())
fixes={12:'Lägg till en signeringsnyckel i ett osignerat paketförråd',25:'Tar bort {path}',27:'”{value}” är inte ett giltigt {field}. Det ska vara {pattern}'}
po=polib.pofile(str(p/'original.po'))
focus=polib.POFile();focus.metadata=po.metadata.copy()
changes=[]
for i,new in fixes.items():
 u=rows[i];matches=[e for e in po if e.msgid==u['source'][0] and e.msgstr==u['target'][0]]
 assert len(matches)==1,(i,len(matches))
 e=matches[0];e.msgstr=new
 focus.append(polib.POEntry(msgid=e.msgid,msgstr=new, msgctxt=e.msgctxt))
 changes.append({'id':u['id'],'source':e.msgid,'old':u['target'][0],'new':new})
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(fixes.values())+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Prepared',len(changes),'of',len(po))
