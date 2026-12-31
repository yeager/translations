from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-reproducible-review-20261231/website-docs.sv.po'))
rules={
1448:[('byggreceptet i _fdroiddata_ använda dem eller båda delarna','användas i byggreceptet i _fdroiddata_ eller användas på båda sätten')],
1449:[('göra läsning från filsystemet deterministisk','göra läsningen från filsystemet deterministisk')],
1452:[('Det finns flera sätt som byggen kan bli omöjliga att reproducera på','Det finns flera orsaker till att byggen inte går att reproducera')],
1456:[('från `7.1.X` och senare','i version `7.1.X` och senare')],
1462:[('från version 34 i stället för standardvärdet ”latest version” i mallen','från version 34 i stället för mallens standardvärde ”latest version”')],
1481:[('inbyggd maskinkod, exempelvis Rust','nativ kod, exempelvis kod skriven i Rust')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1446,1486)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
