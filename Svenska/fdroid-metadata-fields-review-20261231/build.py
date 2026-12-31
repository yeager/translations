from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-metadata-signing-review-20261231/website-docs.sv.po'))
rules={
397:[('Författarens namn, antingen fullständigt, förkortat eller som pseudonym.','Författarens namn i fullständig eller förkortad form, eller en pseudonym.'),('namnet eller namnen som ursprungsprojektet publicerar','det eller de namn som ursprungsprojektet publicerar')],
405:[('den mest begränsande som avgör','den mest begränsande som blir avgörande')],
408:[('Appens namn, så som det bäst kan hämtas från källkoden.','Appens namn, så långt det går att hämta från källkoden.'),('i beskrivningen av de incheckningar som skapas','i meddelandena för de incheckningar som skapas')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(330,411)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
