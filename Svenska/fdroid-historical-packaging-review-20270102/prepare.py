from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
369:[('i stället för att söka i videon','i stället för att spola till en viss position')],
375:[('återställdes till 2.2.2.4','nedgraderades till 2.2.2.4')],
378:[('Du kan också gå med på [forumet](https://forum.f-droid.org/), skriv till','Du kan också delta i diskussionen på [forumet](https://forum.f-droid.org/), skriva till'),('eller, om du absolut måste, [twittra till oss]','eller, om du absolut måste, [twittra till oss]')],
382:[('från [rfp]','från [begäran om paketering (rfp)]')],
383:[('efter Microsofts uppköp','efter Microsofts uppköp av GitHub')],
385:[('De flesta kommer från kön av appar som våra volontärer arbetar sig igenom efter [Rudloffs](https://forum.f-droid.org/u/rudloff) tillägg.','De flesta kommer från den kö av [Rudloffs](https://forum.f-droid.org/u/rudloff) bidrag som våra volontärer arbetar sig igenom.')],
389:[('Mycket avskalad musikspelare','Mycket liten musikspelare')],
394:[('Kontrollera begärda behörigheter för alla installerade appar','Kontrollera information om begärda behörigheter för alla installerade appar')]
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
