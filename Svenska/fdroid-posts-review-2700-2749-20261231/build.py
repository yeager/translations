from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-2650-2699-20261231/website-posts.sv.po'))
rules={2719: [['gör det borttagna stödet för `.txt`-metadata att vi kan', 'kan vi, när stödet för `.txt`-metadata har tagits bort,']], 2722: [['Tester hjälper oss att få ut uppdateringar', 'Testmiljön hjälper oss att få ut uppdateringar']], 2733: [['Betrodda uppdateringskanaler och friheten att anpassa', 'Betrodda uppdateringskanaler och möjligheten att lösa egna problem']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(2700,2750)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
