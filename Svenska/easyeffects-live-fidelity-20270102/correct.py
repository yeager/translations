from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'main-original.po'))
fix={
'Output presets':'Förinställningar för utgången',
'Output Presets':'Förinställningar för utgången',
'Input presets':'Förinställningar för ingången',
'Input Presets':'Förinställningar för ingången',
'No output presets.':'Inga förinställningar för utgången.',
'No input presets.':'Inga förinställningar för ingången.',
}
changes=[];focused=polib.POFile()
for e in po:
 if e.msgid in fix and e.msgstr!=fix[e.msgid]:
  changes.append(dict(source=e.msgid,before=e.msgstr,after=fix[e.msgid]))
  e.msgstr=fix[e.msgid];focused.append(e)
assert len(changes)==6
po.save(str(p/'candidate.po'));focused.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'focused.txt').write_text('\n'.join(e.msgstr for e in focused)+'\n')
