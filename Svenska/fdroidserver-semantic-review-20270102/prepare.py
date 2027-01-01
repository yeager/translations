from pathlib import Path
import sys,polib,json
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/f-droid/fdroidserver/sv/file/',params={'format':'po'},timeout=120)
r.raise_for_status()
po=polib.pofile(r.text)
fixes={
'Pushing binary transparency log to {url}':'Skickar transparensloggen för binärfiler till {url}',
'Update the binary transparency log for a URL':'Uppdatera transparensloggen för binärfiler för en URL',
'Pushing to remote server failed!':'Det gick inte att skicka till fjärrservern!',
'compared built binary to supplied reference binary successfully':'Jämförde den byggda binärfilen med den angivna referensbinärfilen utan problem',
}
focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]
for e in po:
 if e.msgid not in fixes or e.obsolete or e.fuzzy:continue
 v=fixes[e.msgid]
 if v==e.msgstr:continue
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=v))
 e.msgstr=v
 focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=v))
assert len(changes)==len(fixes)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'sv-full.po'));focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
for c in changes:print(c['source'],'|',c['before'],'→',c['after'])
