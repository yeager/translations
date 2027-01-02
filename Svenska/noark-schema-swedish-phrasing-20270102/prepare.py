from pathlib import Path
import sys,time,json,polib
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Shared cooldown active')
r=session.get(BASE+'/api/translations/noark/noark5/sv/file/',params={'format':'po'},timeout=120)
if r.status_code==429:
 cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
 raise SystemExit('Rate limited')
r.raise_for_status()
po=polib.pofile(r.text)
focused=polib.POFile();focused.metadata=po.metadata
changes=[]
for e in po:
 if e.obsolete or e.fuzzy or 'grupperas in i' not in e.msgstr:continue
 assert 'grupperes inn i' in e.msgid and not e.msgid_plural
 before=e.msgstr
 e.msgstr=e.msgstr.replace('grupperas in i','grupperas i')
 changes.append({'source':e.msgid,'context':e.msgctxt,'before':before,'after':e.msgstr})
 focused.append(e)
assert changes
po.save(str(p/'candidate.po'))
focused.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
print('Prepared',len(changes),'changes')
