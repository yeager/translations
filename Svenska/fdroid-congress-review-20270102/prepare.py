from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'Some F-Droid contributors were at [36c3]': [
 ('Vi hade ett utvecklarmöte och ett användarmöte som leddes av','Vi hade ett utvecklarmöte och ett användarmöte. Användarmötet leddes av')],
'Another topic was user support': [('om det fanns gemensam grund för apputvecklare och F-Droid','om apputvecklare och F-Droid hade gemensamma intressen')],
'This current 44,500€ project': [('och även en del delade resurser från Aaron Kaplan','samt en del delade resurser från Aaron Kaplan')],
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
