from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
53:[('det fördefinierade appförråd som','det fördefinierade appförrådet som')],
58:[('offentliga wifi-hotspotar','offentliga Wi-Fi-anslutningspunkter')],
62:[('och enkelt hantera butiken','och för att enkelt hantera butiken')],
64:[('samma wifi','samma Wi-Fi-nät')],
66:[('sitt lokala wifi-nät','sitt lokala Wi-Fi-nät'),('deras wifi-router','deras Wi-Fi-router')],
68:[('spanska appmetadata','metadata på spanska för apparna')],
80:[('F-Droid är 1.0!','F-Droid har nått 1.0!')],
83:[('kärnan i F-Droids gemenskaps arbete','kärnmålet för F-Droids gemenskap')],
93:[('Det stöds nu mycket bättre genom','Integrationen i sådana ROM:ar stöds nu mycket bättre genom')]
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
