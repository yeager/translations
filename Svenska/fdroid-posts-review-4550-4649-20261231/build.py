from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-4350-4549-20261231/website-posts.sv.po'))
rules={4582: [['förinstallerar du arkiv i F-Droid', 'lägger du till förråd i F-Droid']], 4602: [['Hållbar finansiering av fri programvara', 'Utforska hållbar finansiering av fri programvara']], 4636: [['Utforska möjligheterna till partnerskap', 'Utforska möjligheter till samarbeten']]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(4550,4650)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
