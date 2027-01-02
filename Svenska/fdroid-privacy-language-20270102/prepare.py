from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'F-Droid has a long history of transparently warning':[
 ('Metadata avslöjar ofta','Metadata avslöjar ofta följande:'),
 ('kommunikationspartner och vanor, konsumtionspreferenser och uppgifter om din plats men också aktiviteter','vilka du kommunicerar med och hur, dina konsumtionsvanor och din positionshistorik, men också aktiviteter')],
'We not aware of any privacy research':[
 ('hela omfattningen av de data och metadata som kan läcka','hela omfattningen av de data och metadata som potentiellt kan läcka ut'),
 ('Vi kunde hitta det här, så det är rimligt att anta att andra också kan det.','Vi lyckades hitta det här, så det är rimligt att anta att andra också kan göra det.')],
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
