from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
145:[('en censurents blockeringslistor','censorns blockeringslistor')],
146:[('De kan aktiveras i avsnittet ”Antifunktioner” i inställningarna.','Du kan välja att visa sådana appar i avsnittet ”Antifunktioner” i inställningarna.')],
807:[('PGP-signerad utgåvetagg','PGP-signerad versionstagg')],
1356:[('Utgåvekommando:','Kommando för utgåva:')],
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
