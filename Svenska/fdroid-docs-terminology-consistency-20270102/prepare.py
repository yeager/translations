from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
1106:[('anti-funktion','antifunktion')],
1179:[('anti-funktioner','antifunktioner')],
1378:[('anti-funktioner','antifunktioner')],
1402:[('Anti-funktioner','Antifunktioner')],
1403:[('anti-funktioner','antifunktioner')],
1908:[('anti-funktioner','antifunktioner')],
1145:[('F-Droids kärnuppdrag, att erbjuda','F-Droids kärnuppdrag, nämligen att erbjuda')],
1152:[('Följande källor får tillhandahålla färdigbyggda binärer','Följande källor får tillhandahålla färdigbyggda binärer:')],
1162:[('det får inte vara svårare att avböja än att godkänna eller presenteras så att användaren sannolikt godkänner utan att läsa','det får inte vara svårare att avböja än att godkänna, och frågan får inte presenteras så att användaren sannolikt godkänner utan att läsa')],
1233:[('vi välkomnar ändringar som får den att fungera','vi välkomnar kodändringar som får den att fungera')],
1298:[('delen av versionCode','delen av `versionCode`')],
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
