from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-api-guide-review-20261231/website-docs.sv.po'))
rules={
127:[('kom från någon annanstans, exempelvis från ett angrepp','kom från någon annanstans, exempelvis genom ett utnyttjande av en sårbarhet')],
128:[('Varje adress innehåller sedan en lista över SHA-256-kontrollsummor som loggprocessen har sett','För varje adress finns sedan en lista över de SHA-256-kontrollsummor som loggprocessen har registrerat')],
132:[('sammanslagningsförfrågningar','sammanslagningsbegäranden')],
153:[('ofria medier i annat än kod','ofria mediefiler som inte är kod')],
157:[('Bundna nätverkstjänster','Beroende av en viss nätverkstjänst')],
166:[('appar signerade med inaktiverade algoritmer','appar som signerats med inaktiverade algoritmer')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(125,170)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
