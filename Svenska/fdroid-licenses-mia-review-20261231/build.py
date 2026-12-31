from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-server-install-review-20261231/website-docs.sv.po'))
rules={
1249:[('har tillgänglig källkod','har källkod som är tillgänglig')],
1250:[('[MicroG-projektet]','[microG-projektet]')],
1253:[('finns under [','är tillgängliga under [')],
1254:[('finns också under [','är också tillgängliga under [')],
1256:[('Uppdateringar av den och ytterligare grafik har gjorts av Robert Martinez.','Robert Martinez har uppdaterat den och skapat ytterligare grafik.')],
1259:[('inloggningsuppgifter och behörigheter','inloggningsuppgifter och behörigheter')],
1260:[('tar efter en tid bort dem som inte svarar på meddelanden','tar efter en tid bort de teammedlemmar som inte svarar på meddelanden')],
1273:[('Varje förfrågan och svar dokumenteras där','Varje förfrågan och varje svar dokumenteras där')],
1284:[('görs offentligt','görs offentligt')]
}
del rules[1259],rules[1284]
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1246,1286)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
