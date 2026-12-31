from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-install-guide-review-20261231/website-docs.sv.po'))
rules={
1064:[('de ROM:ar, enhetsleverantörer och övriga','de ROM-versioner, enhetsleverantörer och övriga')],
1068:[('det du bett om, hämta och installera appar','det du har bett oss om, nämligen att hämta och installera appar')],
1077:[('Verktyget har till och med färger och tabbad komplettering!','Verktyget har till och med färgmarkering och komplettering med tabbtangenten!')],
1079:[('(kommandorad)','(kommandoradsverktyg)'),('”Felsökning” är aktiverat','”Felsökning” är aktiverad')],
1084:[('formatera den rätt','formatera den korrekt')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1046,1085)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
