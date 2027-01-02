from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
200:[('rätta de arabiska namnen och tomma namnen','rätta visningen av arabiska namn och namn som visas tomma')],
202:[('Ett av [Matrix](https://matrix.org/)s projekt inom GSoC','Ett av GSoC-projekten hos [Matrix](https://matrix.org/)')],
209:[('rättar att Yalp Store inte kunde hitta några appuppdateringar','rättar ett problem som gjorde att Yalp Store inte kunde hitta några appuppdateringar')],
218:[('inställningar för wifi och data','inställningar för Wi-Fi och mobildata')],
219:[('slopa våra egna anpassade förgreningar','slopa våra egna anpassade avknoppningar')],
224:[('är fdroidserver@master rättad och kommer att rätta indexet','är felet rättat i fdroidserver@master, som kommer att rätta indexet')],
232:[('Säker VPN-tunnel för nätverk av nästa generation','Säker VPN-tunnel av nästa generation')],
244:[('kontroll av tillåtna kortlekar','kontroll av om kortlekar är tillåtna')],
246:[('analysfunktionen avstängd som standard','insamlingen av användningsstatistik avstängd som standard'),('vill avstå från analys kan du stänga av den','vill avstå från sådan insamling kan du stänga av den')],
248:[('anpassade gränser för inläggslängd på vissa instanser','instansspecifika gränser för inläggslängd')]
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
