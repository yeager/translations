from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
452:[('den klienten med stöd för egna varumärken','klienten med stöd för egna varumärken')],
465:[('en anpassningsbar ikon','en adaptiv ikon')],
467:[('vill uppmärksamma den här','vill att den ska uppmärksammas här')],
477:[('öl, vin, whiskey','öl, vin, whisky')],
484:[('kan du ge appen ett nytt försök','kan du prova appen igen')],
492:[('era teamfördelningar är uppdaterade','beloppen som tilldelats era teammedlemmar är aktuella')],
494:[('en hel eller delvis spegel av','en fullständig eller partiell spegelkopia av')]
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
