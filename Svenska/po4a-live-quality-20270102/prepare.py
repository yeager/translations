from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'po4a.po'));f=polib.POFile();changes=[]
for e in po:
 if e.msgid=='Error while running onsgmls -p.  Please check if onsgmls and the DTD are installed.':
  old=e.msgstr;e.msgstr='Fel när onsgmls -p kördes. Kontrollera om onsgmls och DTD:n är installerade.'
  changes.append(dict(source=e.msgid,before=old,after=e.msgstr));f.append(e)
assert len(changes)==1
po.save(str(p/'candidate.po'));f.save(str(p/'focused.po'))
(p/'focused.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
