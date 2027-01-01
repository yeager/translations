from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
'Minimal launcher app with daily new wallpaper':'Minimal startapp med en ny bakgrundsbild varje dag',
'Lightweight and minimalist notepad':'Resurssnålt och minimalistiskt anteckningsblock',
'Fake your location':'Förfalska din position',
'Dart scoreboard/counter for physical dart matches':'Resultattavla och räknare för dartmatcher i verkligheten',
'Set variable timers with audible alarm and vibration':'Ställ in timers med valfri längd, ljudlarm och vibration',
'Never miss the time to go home':'Få alltid en påminnelse när det är dags att gå hem',
'Minimalist viewer for PDF, XPS, CBZ, unprotected EPUB, and FB2 documents':'Minimalistisk visare för PDF-, XPS-, CBZ- och FB2-dokument samt oskyddade EPUB-filer',
'Display and monitor the targetSDK from installed apps':'Visa och övervaka målversionen av SDK för installerade appar',
}
changes=[];f=polib.POFile();f.metadata=p.metadata
for e in p:
 if e.msgid in fix:
  changes.append({'context':e.msgctxt,'source':e.msgid,'before':e.msgstr,'after':fix[e.msgid]})
  e.msgstr=fix[e.msgid];f.append(e)
assert len(changes)==len(fix)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
