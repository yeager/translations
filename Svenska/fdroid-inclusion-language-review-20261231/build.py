from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-signing-language-review-20261231/website-docs.sv.po'))
rules={
875:[('fri programvara med öppen källkod måste','fri programvara med öppen källkod (FLOSS) måste')],
877:[('bör du undvika att använda binära jar-filer direkt','ska du inte använda binära JAR-filer direkt')],
890:[('ursprungsutvecklarnas samtycke','originalutvecklarnas samtycke')],
901:[('den högsta tillgängliga och kompatibla versionen','den senaste tillgängliga versionen som är kompatibel med enheten')]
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
