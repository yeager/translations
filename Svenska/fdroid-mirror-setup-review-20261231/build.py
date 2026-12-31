from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-mirrors-intro-review-20261231/website-docs.sv.po'))
rules={
1636:[('Konfigurera','Konfiguration')],
1645:[('en cron-jobbsfil','en fil med cron-jobb')],
1647:[('35 minuter över var sjätte timme','vid minut 35 var sjätte timme')],
1655:[('uppdatera indexet genom att dra nedåt','dra nedåt för att uppdatera indexet')],
1661:[('för inkludering','för att få den upptagen i listan')],
1667:[('diskanvändningen','diskutrymmet')],
1672:[('med autentisering med SSH-nyckel','med autentisering via SSH-nyckel')],
1677:[('Köra på äldre Android-versioner','Köra F-Droid på äldre Android-versioner')],
1683:[('Länkar för att hämta äldre versioner','Länkar för hämtning av äldre versioner')]
}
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
(d/'reviewed.json').write_text(json.dumps(list(range(1636,1686)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
