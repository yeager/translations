import polib,re
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p/'live.po'))
translations={
 '%s%s ^*saw the light':'%s%s ^*såg ljuset',
 '%s%s ^*saw the light; %s%s%s^* assisted':'%s%s ^*såg ljuset, med hjälp av %s%s%s^*',
 '%s%s ^*was burned to death':'%s%s ^*brändes till döds',
 '%s%s ^*was killed by %s%s%s':'%s%s ^*dödades av %s%s%s',
 '%s%s ^*was killed by %s%s%s^* and %s%s%s':'%s%s ^*dödades av %s%s%s^* och %s%s%s',
 '$1$ ^2built^* by $2$^*, ^3replacing^* $3$':'$1$ ^2byggdes^* av $2$^*, ^3ersatte^* $3$',
 '$1$ ^2built^* by $2$$3$':'$1$ ^2byggdes^* av $2$$3$',
 'Your killer, $1$^*, had $2$ HP.':'Din baneman, $1$^*, hade $2$ hälsopoäng.',
 '$1$ ^3DECONSTRUCTED^* by $2$':'$1$ ^3DEMONTERADES^* av $2$',
 '$1$ ^3DESTROYED^* by $2$':'$1$ ^3FÖRSTÖRDES^* av $2$',
}
out=polib.POFile();out.metadata=live.metadata
for e in live:
 if e.msgid not in translations or e.translated() or e.obsolete:continue
 target=translations[e.msgid]
 for pattern in [r'%[a-z]',r'\$\d+\$',r'\^.',]:
  assert re.findall(pattern,e.msgid)==re.findall(pattern,target),(e.msgid,pattern)
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=target,flags=e.flags,occurrences=e.occurrences))
out.save(str(p/'review.po'));(p/'text.txt').write_text('\n'.join(e.msgstr for e in out)+'\n')
print(len(out))
