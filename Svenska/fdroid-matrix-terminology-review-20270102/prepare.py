from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1210:[('utkast till meddelanden per kanal och möjlighet att fälla ihop och expandera textbilagor i meddelanden','meddelandeutkast per kanal och möjlighet att fälla ihop och expandera textbilagor i meddelanden')],
1235:[('skapa fristående rum','skapa egna Matrix-rum')],
1268:[('Utbytbara transporter','Utbytbara transportmekanismer (Pluggable Transports)')],
1269:[('integrera ”Pluggable Transports”','integrera utbytbara transportmekanismer (”Pluggable Transports”)')],
1287:[('stöd för den direkta tidslinjen före Mastodon 2.6','möjlighet att använda direktmeddelandenas tidslinje även på servrar med versioner före 2.6')],
1295:[('det nätfria sociala nätverket bakom appen','det sociala nätverket bakom appen som fungerar utan ständig internetanslutning')]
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
