from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-build-native-review-20261231/website-docs.sv.po'))
rules={
551:[('assemble-uppgiften','`assemble`-uppgiften')],
558:[('sökmönster för sökvägen','sökväg med jokertecken')],
564:[('Det tar bort en användbar rimlighetskontroll och\nbör bara användas om','Det innebär att en användbar rimlighetskontroll uteblir. Alternativet\nbör bara användas om')],
572:[('en enda signerare','en enda signatär'),('flera signerare','flera signatärer')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(549,573)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
