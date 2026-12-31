from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-decisions-review-20261231/website-docs.sv.po'))
rules={786: [['Åtgärder eller uttalanden som vidtas för F-Droids räkning', 'Åtgärder som vidtas eller uttalanden som görs för F-Droids räkning']], 792: [['Centrala bidragsgivare, de med Reporter-status,', 'Centrala bidragsgivare (de med Reporter-status),']], 793: [['Helst anmäler sig någon frivilligt', 'Helst erbjuder sig någon']], 798: [['ge kvalificerade personer roller för rådgivning och stöd', 'ge kvalificerade personer i uppdrag att ge råd och stöd']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(790,811)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
