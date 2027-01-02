from pathlib import Path
import sys,json,time,polib,requests
p=Path(__file__).parent
url='https://hosted.weblate.org/api/translations/f-droid/f-droid/sv/file/'
r=requests.get(url,params={'format':'po'},timeout=90);r.raise_for_status()
(p/'live.po').write_bytes(r.content)
po=polib.pofile(r.text)
fixes={
'Auto-update not available because this app was built for an old version of Android':'Automatisk uppdatering är inte tillgänglig eftersom appen har byggts för en äldre Android-version',
'Only on Wi-Fi':'Endast via Wi-Fi',
}
changes=[]
for e in po:
 if e.msgid in fixes and not e.obsolete:
  changes.append({'source':e.msgid,'context':e.msgctxt,'before':e.msgstr,'after':fixes[e.msgid]})
  e.msgstr=fixes[e.msgid]
assert len(changes)==len(fixes)
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
