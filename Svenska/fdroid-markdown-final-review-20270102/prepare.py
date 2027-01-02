from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
445:[('[Säkerhetsuppdatering](https://github.com/Telegram-FOSS-Team/Telegram-FOSS/blob/master/Changelog.md)','**[Säkerhetsuppdatering](https://github.com/Telegram-FOSS-Team/Telegram-FOSS/blob/master/Changelog.md)**')],
688:[('[fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software)','**[fria Android-appar med öppen källkod](https://en.wikipedia.org/wiki/Free_and_open-source_software)**')],
1605:[('ICSdroid heter nu','**ICSdroid** heter nu')],
3583:[('Om någon kommit åt ditt Git-förråd kan det ha skett','Om någon kommit åt ditt Git-förråd **kan** det ha skett')]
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
