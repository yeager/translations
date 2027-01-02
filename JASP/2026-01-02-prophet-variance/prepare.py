from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'live.po'))
mapping={
 'Residual variance (σ²)':('Residualstandardavvikelse (σ)','Residualvarians (σ²)'),
 'Residual variance (sigma)':('Residualstandardavvikelse (sigma)','Residualvarians (sigma)'),
 'Residual variance':('Residualstandardavvikelse','Residualvarians')}
focus=polib.POFile();focus.metadata=po.metadata.copy();changes=[]
for e in po:
 if e.msgid in mapping:
  old,new=mapping[e.msgid]
  assert e.msgstr==old and not e.msgid_plural
  e.msgstr=new
  focus.append(polib.POEntry(msgid=e.msgid,msgstr=new,msgctxt=e.msgctxt))
  changes.append(dict(context=e.msgctxt,source=e.msgid,old=old,target=new))
assert len(changes)==3
po.save(str(p/'candidate.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
