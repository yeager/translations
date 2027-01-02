from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
650:[('den första version som började sakna källkod','den första versionen som saknar källkod'),('och sedan när','och från vilken version källkoden saknas')],
662:[('en tillfällig virtuell engångsmaskin','en virtuell maskin som används en enda gång')],
686:[('den virtuella maskinen då kan avslutas','den virtuella maskinen då kan tvångsavslutas')],
698:[('så att ägaren alltid sätts till `libvirt.libvirt`','så att ägare och grupp alltid anges som `libvirt.libvirt`')],
751:[('misstag som de som svarar oavsiktligt gör','oavsiktliga misstag i svaren')],
764:[('andra begränsande åtgärder','andra riskreducerande åtgärder')],
771:[('gemenskapens gemensamma intressen','gemenskapens övergripande intressen')],
1068:[('för att göra det du bett om, hämta och installera appar','för att göra det du bett om, nämligen hämta och installera appar')],
1099:[('jämföra de medföljande biblioteken med officiella versioner','jämföra de medföljande biblioteken med deras officiella versioner')],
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
