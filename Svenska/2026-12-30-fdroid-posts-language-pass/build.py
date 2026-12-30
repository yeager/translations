from pathlib import Path
import polib,json
p=Path(__file__).resolve().parent
a=polib.pofile(str(p.parent/'fdroid-website-posts-sv-review/website-posts.sv.po'))
replacements={
3106:[('privata och [etiska]','integritetsvänliga och [etiska]')],
3115:[('Här är ett verkligt, men relativt enkelt, exempel på en rapport','Här är ett verkligt men relativt enkelt exempel på en rapport:')],
3123:[('lät ett stort rum bryggas till OFTC','lät oss koppla ett stort rum till OFTC')],
3132:[('Många entusiaster av öppen källkod deltar','Många som brinner för öppen källkod deltar'),('I år planerade vi','År 2021 planerade vi')],
3134:[('Bland andra mindre ämnen talade vi om följande','Bland annat talade vi om följande mindre ämnen:')],
3135:[('För att kunna arbeta med apputveckling med öppen källkod som ett verkligt deltidsjobb behöver utvecklarna en inkomstkälla.','För att utvecklarna ska kunna arbeta med apputveckling med öppen källkod på deltid behöver de en inkomstkälla.'),('den här typen av meddelanden','den här typen av meddelanden')],
}
changes=[]; delta=polib.POFile();delta.metadata=a.metadata
for i,pairs in replacements.items():
 e=a[i];before=e.msgstr
 for old,new in pairs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before: continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 delta.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
a.save(str(p/'website-posts.sv.po'));delta.save(str(p/'review.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
