from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
600:[('Finns det något intressant där kanske det rentav kommer med i nästa nummer!','Finns det något intressant där kan det rentav komma med i nästa nummer!')],
603:[('en trasig hämtningslänk har lagats igen','hämtningslänken gick sönder och lagades igen')],
607:[('sortera, testa och slå samman nya appar','prioritera, testa och slå samman bidrag med nya appar')],
611:[('Den har redan slagits samman','Ändringarna har redan slagits samman')],
635:[('Matdagboken och kaloriräknaren har i stort sett skrivits om helt','Appen för matdagbok och kaloriräkning har i stort sett skrivits om helt')],
637:[('en omfattande att göra-lista','en omfattande hanterare för att göra-listor')],
638:[('Tid för uppladdning och slutförande visas också.','Även seedningstid och tidpunkt för slutförande visas.')],
639:[('rekommenderade i stället för liknande filmer','rekommenderade filmer i stället för liknande filmer')],
643:[('Finns det något värt att uppmärksamma där kanske det kommer med i nästa TWIF!','Finns det något värt att uppmärksamma där kan det komma med i nästa TWIF!')]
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
