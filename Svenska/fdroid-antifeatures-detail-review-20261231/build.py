from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-antifeatures-intro-review-20261231/website-docs.sv.po'))
rules={
170:[('Icke-fria tillägg','Ofria tillägg')],
172:[('icke-fria tillägg','ofria tillägg')],
173:[('Icke-fria resurser','Ofria resurser')],
175:[('icke-fria resurser','ofria resurser')],
176:[('Icke-fria beroenden','Ofria beroenden')],
177:[('behöver sådant som inte är fri programvara för att kunna köras','behöver programvara som inte är fri för att kunna köras')],
178:[('inte fungerar eller är till nytta','inte fungerar eller inte är till nytta')],
179:[('icke-fria beroenden','ofria beroenden')],
180:[('Icke-fria nätverkstjänster','Ofria nätverkstjänster')],
182:[('icke-fria nätverkstjänster','ofria nätverkstjänster')],
186:[('Bundna nätverkstjänster','Beroende av en viss nätverkstjänst')],
188:[('appar med bundna nätverkstjänster','appar som är beroende av en viss nätverkstjänst')],
190:[('spårar dig eller rapporterar din aktivitet någonstans','spårar dig, rapporterar din aktivitet till någon annan eller gör båda delarna')],
194:[('med en integritetspolicy liknande den som krävs enligt GDPR','med en integritetspolicy i linje med GDPR')],
198:[('Våra paketansvariga arbetar hårt','Våra paketerare arbetar hårt')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(170,215)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
