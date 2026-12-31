from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-current-version-review-20261231/website-docs.sv.po'))
rules={
653:[('app-ID:n','app-id:n')],
655:[('säker tillfällig virtuell maskin','säker virtuell engångsmaskin')],
665:[('(Bidrag för andra plattformar är välkomna!).','Bidrag med stöd för andra plattformar är välkomna!')],
666:[('en av dess avknoppningar','en distribution baserad på Ubuntu')],
667:[('Det här är bara paketen som krävs för alla byggen.','Det här är bara de paket som alla byggen kräver.')],
672:[('för att göra det enklare','för att underlätta arbetet')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(652,675)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
