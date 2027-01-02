from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
34:[('checkar ut den senaste version som det känner till','checkar ut den senaste version som det känner till') ,('som det känner till','som programmet känner till'),('vid den versionen','så som det såg ut i den versionen')],
61:[('skrivs filerna direkt i förrådet över','skrivs filerna som ligger direkt i förrådet över')],
71:[('appens källkod eller','appens källkodsförråd eller')],
158:[('även när den kan stängas av','även om spårningen kan stängas av')],
193:[('Kontrollera efter uppdateringar','Kontrollera om det finns uppdateringar')],
137:[('Även om det egentligen inte är ett API tillhandahåller vissa speglar','Det rör sig egentligen inte om ett API, men vissa speglar tillhandahåller')],
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 if before==e.msgstr: continue
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
