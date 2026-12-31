from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-statistics-language-review-20261231/website-docs.sv.po'))
rules={
970:[('ett detaljerat och möjligen omfattande informationsflöde','ett detaljerat informationsflöde som kan innehålla mycket som inte är relevant')],
976:[('ursprungsutvecklaren','originalutvecklaren')],
978:[('Välj ditt favoritskäl.','Välj det skäl du föredrar.')],
1001:[('lägger till eller tar bort flöden efter eget intresse','anpassar listan genom att lägga till eller ta bort flöden')]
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
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
reviewed=[968,969,970,971,972,973,974,975,976,978,979,980,981,982,985,987,989,991,997,999,1001,1002]
(d/'reviewed.json').write_text(json.dumps([{'index':i,'source':p[i].msgid,'changed':i in rules} for i in reviewed],ensure_ascii=False,indent=2)+'\n')
