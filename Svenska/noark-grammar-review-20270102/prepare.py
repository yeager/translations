from pathlib import Path
import sys,polib,json
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/noark/noark5/sv/file/',params={'format':'po'},timeout=120)
r.raise_for_status()
po=polib.pofile(r.text)
rules=[
 ('om kassation är aktuellt','om kassation är aktuell'),
 ('de tillhörande scheman som finns hos Arkivverket','de tillhörande schemana som finns hos Arkivverket'),
 ('den enskilda användare som har registrerats','den enskilda användaren som har registrerats'),
]
changes=[]
focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in po:
 if e.obsolete or e.fuzzy:continue
 old=e.msgstr;v=old
 for a,b in rules:v=v.replace(a,b)
 if v!=old:
  changes.append({'source':e.msgid,'context':e.msgctxt,'before':old,'after':v})
  e.msgstr=v
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=v))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'sv-full.po'));focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
for c in changes:print(c['before'][:220],' => ',c['after'][:220])
print('Changes',len(changes))
