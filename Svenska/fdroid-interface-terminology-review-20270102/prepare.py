from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1404:[('dess ursprungsprojekt **[FairEmail]','appen som SimpleEmail bygger på, **[FairEmail]')],
1479:[('VLC:s mediaspelare','Mediaspelaren VLC')],
1480:[('[SD-kort](https://en.wikipedia.org/wiki/Secure_Digital)s','[SD-kort](https://en.wikipedia.org/wiki/Secure_Digital)')],
1483:[('fördröjd inläsning','behovsstyrd inläsning'),('meddelanden vid utkastning och avstängning','meddelanden när någon sparkas ut eller stängs av'),('[GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation)-samtycke','samtycke enligt [GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation)')],
1497:[('bara en mindre versionsutgåva sedan','bara en korrigeringsutgåva sedan'),('några trevliga förbättringar','några trevliga förbättringar:')]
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
