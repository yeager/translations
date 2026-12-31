from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-general-faq-review-20261231/website-docs.sv.po'))
rules={949: [['startskärmsapparmets', 'startskärmsappens'], ['startskärmsapparmet', 'startskärmsappen']], 970: [['ett detaljerat informationsflöde som kan innehålla mycket som inte är relevant som också innehåller uppdateringar och andra ändringar', 'ett detaljerat och ibland brusigt informationsflöde som också innehåller uppdateringar och andra ändringar']], 974: [['virtuell maskinmiljö som kastas', 'miljö i en isolerad virtuell maskin som kasseras']], 976: [['originalutvecklaren', 'ursprungsutvecklaren']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(960,980)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
