from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-pages.sv.po'))
replacements={
52:[('och skapas av åtminstone följande personer','och utvecklas av åtminstone följande personer')],
76:[('Översättningar engelska ⟷ nederländska','Översättningar mellan engelska och nederländska')],
89:[('där alla får stöd','där alla får möjlighet att påverka')],
97:[('sammanslagningsförfrågningar','sammanslagningsbegäranden')],
118:[('Driv på innovation och öppen teknik','Främja innovation och öppen teknik')],
124:[('Vill du se en större förändring?','Vill du få till en större ändring?')],
198:[('de främsta bidragsgivarna','bidragsgivare i kärnteamet'),('hålla pass på konferenser','hålla sessioner på konferenser')],
207:[('Dessa gemenskapsdrivna plattformar med fri programvara','Dessa gemenskapsdrivna plattformar, som bygger på fri programvara,')],
214:[('finansierar hållbar öppen källkod, integritet eller teknik i allmänhetens intresse','finansierar hållbar utveckling av öppen källkod, integritetsskydd eller teknik i allmänhetens intresse')],
216:[('våra ekonomiska värdar','våra värdorganisationer för finansiering'),('Värden avgör','Värdorganisationen avgör')],
246:[('vår appbutiksapp','själva appbutiken')],
250:[('kontrollera först appdataärendena','kontrollera först ärendehanteraren för appdata')],
266:[('butikens paketuppgifter','butiksuppgifterna för paketet')]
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
