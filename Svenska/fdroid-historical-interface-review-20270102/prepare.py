from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
505:[('fick en större version och uppdaterades','fick en större uppdatering från'),('från från','från')],
520:[('när rättningen tas i drift, snart, och ett nytt index byggs','när rättningen snart tas i drift och ett nytt index byggs')],
523:[('Tyvärr slog det tillbaka','Tyvärr fick det motsatt effekt')],
524:[('släpptes, mer om den nedan.','släpptes. Mer om den nedan.')],
538:[('reseöversikten visar en varningsikon om något är fel, utöver många andra nya och förbättrade funktioner.','reseöversikten visar en varningsikon om något är fel. Dessutom finns många andra nya och förbättrade funktioner.')],
547:[('är en fjärrstyrd musikspelare för','är en fjärrkontroll för musikspelaren')]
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
