from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'live.po'))
mapping={'Equal-Fit':('Lika','Likhet – anpassning'),'Equal-BF':('Lika','Likhet – BF'),
'Estimates Table':('Skattningar','Tabell över skattningar'),
'Standard Hypotheses: View BFs':('Standardhypoteser: Bayesfaktorer','Standardhypoteser: visa Bayesfaktorer')}
focus=polib.POFile();focus.metadata=po.metadata.copy();changes=[]
for e in po:
 if e.msgid in mapping:
  old,new=mapping[e.msgid]
  assert e.msgstr==old and 'fuzzy' in e.flags
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new))
  changes.append(dict(context=e.msgctxt,source=e.msgid,old=old,target=new))
assert len(changes)==4
focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
