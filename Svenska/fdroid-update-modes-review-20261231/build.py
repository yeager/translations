from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-antifeatures-fields-review-20261231/website-docs.sv.po'))
rules={
594:[('av den här inställningen','enligt den här inställningen')],
606:[('Den ger ett fel','Kontrollen ger ett fel')],
608:[('det föredragna _UpdateCheckMode_','det föredragna läget för _UpdateCheckMode_')],
609:[('`git` -förråd','`git`-förråd')],
613:[('från `urlcode`','från adressen i `urlcode`')],
614:[('från `urlver`','från adressen i `urlver`')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(592,615)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
