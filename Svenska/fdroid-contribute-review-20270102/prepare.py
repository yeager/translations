from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'Add [screenshots, localized descriptions': [('texter om nyheter','nyhetstexter')],
'Help with [client development]': [('särskilt användarupplevelsen','särskilt användarupplevelsen i klienten')],
'The opencolletive is very new': [('göra ett ordentligt tillkännagivande','gå ut med en utförlig presentation'),('lagt till ordentligt stöd','lagt till fullgott stöd')],
'We rarely hear from academics': [('i så många artiklar','i så många forskningsartiklar')],
'In order to encourage more creative reuse': [('Där ingår [Gradle-binärfiler]','Det finns loggar för [Gradle-binärfiler]'),(', [Android SDK-binärfiler]',', [Android SDK-binärfiler]')],
'The F-Droid robot does not run itself': [('F-Droids robot driver inte sig själv.','F-Droids robot sköter sig inte själv.')]
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 if prefix.startswith('In order to encourage more creative reuse'):s=s.rstrip('.')
 if s==e.msgstr:continue
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
