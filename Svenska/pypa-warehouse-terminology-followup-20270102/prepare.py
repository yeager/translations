from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
fixes={
'Are you sure?':'Är du säker?',
'Date joined':'Anslutningsdatum',
'Date submitted':'Inskickat den',
'Date created':'Skapad den',
'Permissions':'Behörigheter',
'Permissions:':'Behörigheter:',
'Teams':'Team',
'Additional info':'Ytterligare information',

}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in po:
 if e.obsolete or e.fuzzy or e.msgid not in fixes:continue
 new=fixes[e.msgid]
 changes.append(dict(context=e.msgctxt,source=e.msgid,before=e.msgstr,after=new))
 e.msgstr=new;focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new))
assert len(changes)==8,len(changes)
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
