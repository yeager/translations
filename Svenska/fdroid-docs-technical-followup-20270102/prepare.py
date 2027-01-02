from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
844:'Vi försöker undvika att bygga från en godtyckligt vald HEAD-version i förrådet.',
938:po[938].msgstr.replace('ett rimligt sätt','ett rimligt sätt'), 
1499:po[1499].msgstr.replace('efter rensningen','när felsökningssymbolerna har tagits bort'),
1839:po[1839].msgstr.replace('får utvecklaren direkt kontroll över dem och uppdateringar och framtida översättningar hämtas automatiskt.','får utvecklaren direkt kontroll över dem. Utvecklarens uppdateringar och framtida översättningar hämtas automatiskt.'),
1988:po[1988].msgstr.replace('kontrollerar nya publicerade paket, bygger dem själv och bekräftar att binärfilerna stämmer exakt','letar efter nypublicerade paket, bygger dem själv och bekräftar att binärfilerna stämmer exakt överens'),
592:po[592].msgstr.replace('`3 × antal operationer`','3 × antalet operationer'),
1981:po[1981].msgstr.replace('publicerad och rekommenderad','publicerad eller rekommenderad'),
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,after in replacements.items():
 e=po[i]; before=e.msgstr
 if before==after: continue
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=after))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=after,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
