from pathlib import Path
import sys,json,polib
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/peach/server/sv/file/',timeout=90);r.raise_for_status()
j=r.json()
before=j['labels']['settingsFile']['comment']['header']
if 'Genereras med: peach init' in before:
 print('Already translated');raise SystemExit
assert before.count('Skapad av: peach init')==1
after=before.replace('Skapad av: peach init','Genereras med: peach init')
row={'component':'server','key':'labels.settingsFile.comment.header','before':before,'after':after}
(p/'changes.json').write_text(json.dumps([row],ensure_ascii=False,indent=2)+'\n')
q=polib.POFile();q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
q.append(polib.POEntry(msgid='Generera med: peach init',msgstr='Genereras med: peach init'))
q.save(str(p/'focused.po'))
(p/'focused.txt').write_text('Genereras med: peach init\n')
print('Prepared one message')
