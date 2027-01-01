from pathlib import Path
import polib,json
p=Path('website-posts.sv.po')
po=polib.pofile(str(p))
fixes=[
 ('In the [previous TWIF]', '**[@Bubus](https://forum.f-droid.org/u/Bubu)** FOSS-byggvariant', '**[@Bubu](https://forum.f-droid.org/u/Bubu)**s FOSS-byggvariant'),
 ('A faster server does not just make our lives easier.', 'En snabbare server gör livet enklare för oss. Den hjälper utvecklarna att få sina byggen i tid, minskar riskerna med underhållet och stärker hela arkivets tillförlitlighet.', 'En snabbare server gör inte bara livet enklare för oss. Den hjälper utvecklarna att få sina byggen i tid, minskar riskerna med underhållet och stärker hela arkivets tillförlitlighet.'),
 ('The idea is not to move everyone to an open solution', 'Tanken är att ge människor friheten att välja en öppen lösning.', 'Tanken är inte att flytta alla till en öppen lösning, utan att ge dem friheten att välja en sådan.'),
]
report=[]
focus=polib.POFile();focus.metadata=po.metadata
for prefix,before,after in fixes:
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1,(prefix,len(matches))
 e=matches[0];assert before in e.msgstr
 old=e.msgstr;e.msgstr=e.msgstr.replace(before,after,1)
 if prefix=='In the [previous TWIF]': e.msgstr=e.msgstr.replace('slog samman','tog in',1)
 report.append({'source':e.msgid,'before':old,'after':e.msgstr})
 focus.append(e)
po.save(str(p));focus.save('semantic-fixes.po')
Path('semantic-fixes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
