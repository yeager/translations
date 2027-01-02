from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
451:[('Därefter kan du stänga av det igen.','Därefter kan du stänga av inställningen igen.')],
426:[('civil, nautisk och astronomisk skymning','borgerlig, nautisk och astronomisk gryning och skymning')],
437:[('men utöver Chromium gör det möjligt att ha','men utöver Chromium gör projektet det möjligt att ha')],
441:[('Det har kallats ett bättre gränssnitt','Den har kallats ett bättre gränssnitt')],
445:[('ffmpeg','FFmpeg')],
462:[('inbyggda formulär för återkoppling och felaktiga webbplatser','inbyggda formulär för återkoppling och rapportering av webbplatser som inte fungerar')],
481:[('några oanvända arkitekturer för plattformsberoende bibliotek','plattformsberoende bibliotek för arkitekturer som inte används')],
482:[('som fästa genvägar','som genvägar som fästs på startskärmen')]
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
