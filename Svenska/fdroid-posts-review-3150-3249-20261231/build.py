from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-3050-3149-20261231/website-posts.sv.po'))
rules={3165: [['Inga användarkonton avsiktligt', 'Inga användarkonton, enligt utformningen']], 3170: [['centrala för att spåra människor', 'centrala för spårning av människor']], 3195: [['hålla reda på i huvudet vilka appar som skulle byggas, vilka problem de hade och ändå ha tid', 'hålla reda på vilka appar som skulle byggas och vilka problem de hade, och ändå ha tid'], ['ett proportionellt större behov av uppmärksamhet', 'proportionellt fler appar som behöver uppmärksamhet']], 3214: [['kontrollera dem alla efter uppdateringar', 'kontrollera om alla har uppdateringar']], 3231: [['Inget av förråden har dock någon garanti för det', 'Det finns dock inga garantier för att något av förråden gör det']]}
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
(d/'reviewed.json').write_text(json.dumps(list(range(3150,3250)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
