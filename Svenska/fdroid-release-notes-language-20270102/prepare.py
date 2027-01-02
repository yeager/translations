from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'`fdroid init` generates PKCS12': [('stödet för Java äldre än 8','stödet för Java-versioner före 8')],
'Dropped `accepted_formats`': [('nu finns bara _.yml_','nu stöds bara _.yml_-filer')],
'For F-Droid to be trusted': [('hur F-Droid sätter användarna främst vid publicering av programvara','hur F-Droid sätter användarnas intressen främst vid publicering av programvara')],
'The repo index is in the form': [('Det bästa sättet är att verifiera JAR-signaturen och sedan extrahera _index-v1.json_ om den är giltig.','Det bästa sättet är att verifiera JAR-signaturen och sedan extrahera _index-v1.json_ om signaturen är giltig.')]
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
