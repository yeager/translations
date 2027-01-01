from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'baseline.po'))
fixes={
(None,'Crosstalk Canceller'):('Överhörningsreducering','Överhörningsdämpare'),
(None,'Stereo split'):('Separata stereokanaler','Dela stereokanaler'),
}
focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]
for e in po:
 key=(e.msgctxt,e.msgid)
 if e.obsolete or key not in fixes:continue
 before,after=fixes[key]
 assert e.msgstr==before,(key,e.msgstr)
 changes.append(dict(context=e.msgctxt,source=e.msgid,before=before,after=after))
 e.msgstr=after
 focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=after))
assert len(changes)==len(fixes)
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
