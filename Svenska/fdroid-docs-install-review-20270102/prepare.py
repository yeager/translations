from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
901:[('”Allow beta updates”','”Tillåt betauppdateringar”'),('installera en version som inte rekommenderas manuellt från versionslistan','manuellt installera en version som inte rekommenderas från versionslistan')],
943:[('”Nearby”','”I närheten”')],
940:[('skicka eller konfigurera F-Droid-appen','skicka eller installera F-Droid-appen')],
966:[('bli den första att göra det: se','bli först med att ta upp den. Se')],
969:[('fliken ”Latest”','fliken ”Senaste”')],
1001:[('din favoritläsare för nyheter','din nyhetsläsare'),('lägger till eller tar bort flöden efter eget intresse','lägger till eller tar bort de flöden du vill ha')],
1033:[('Nedan är samma steg som ovan, med fler detaljer om du är intresserad.','Nedan beskrivs samma steg som ovan, med fler detaljer för den som vill veta mer.')],
1039:[('Vänta i 2 till 10 minuter','Vänta 2–10 minuter')],
1041:[('tillåta att F-Droid installerar appar','ge F-Droid tillåtelse att installera appar')],
1077:[('tabbad komplettering','tabbkomplettering')],
1086:[('publicerar vi utskrifter av kommunikationen här','publicerar vi transkriptioner av kommunikationen här')],
1096:[('läsa dessa råd','ta del av dessa råd'),('reproducera och rätta felet','återskapa och rätta felet')],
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
