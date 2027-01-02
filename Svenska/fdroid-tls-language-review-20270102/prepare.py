from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'We have just completed a big overhaul': [('Android-klienten','Android-klienten')],
'Android device vendors are known': [('hantera en splittrad fördelning av Android-versioner','hantera att många olika Android-versioner används')],
'[AntennaPod](https://antennapod.org/) is an open-source': [
 ('hämtar poddflödena direkt från enheten','hämtar poddflödena direkt från enheten själv'),
 ('hämtar poddflödena direkt från enheten själv','hämtar poddflödena direkt med hjälp av användarens enhet'),
 ('servrarnas TLS-version','servrarnas TLS-version')],
'App developers are forced to update the provider': [('uppdatera leverantören','uppdatera säkerhetsleverantören')],
'Bundling `Conscrypt` increases': [('skulle lagringsutrymmet öka märkbart','skulle användningen av lagringsutrymme öka märkbart')],
'This post was written from an app developer': [('alla användare, även dem med Android 4.x','alla användare, även för dem med Android 4.x')]
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 if s==e.msgstr:continue
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
