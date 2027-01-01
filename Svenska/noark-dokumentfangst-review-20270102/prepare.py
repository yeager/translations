from pathlib import Path
import sys,polib,json,re
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/noark/noark5/sv/file/',params={'format':'po'},timeout=120);r.raise_for_status()
po=polib.pofile(r.text)
changes=[]
focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in po:
 if e.obsolete or e.fuzzy or not re.search(r'dokumentfangst|dokument\xadfangst|\bfangst\b|\bfange dokument',e.msgid,re.I):continue
 old=e.msgstr
 v=old
 for a,b in [
 ('dokumentinfångning','dokumentfångst'),('Dokumentinfångning','Dokumentfångst'),
 ('infångning av dokument','dokumentfångst'),('Infångning av dokument','Dokumentfångst'),
 ('infångning av elektroniska dokument','dokumentfångst av elektroniska dokument'),
 ('Infångning,','Fångst,'),('infångning och frysning','fångst och frysning'),
 ('infångning och låsning','fångst och låsning'),
 ('Infångningen','Dokumentfångsten'),('infångningen','dokumentfångsten'),
 ('infångning och bevarande','fångst och bevarande'),
 ('Helautomatisk infångning','Helautomatisk dokumentfångst'),
 ('helautomatisk infångning','helautomatisk dokumentfångst'),
 ('automatisk infångning av dokument','automatisk dokumentfångst'),
 ('flexibel infångning av dokument','flexibel dokumentfångst'),
 ('fånga in dokument','fånga dokument'),
 ]:v=v.replace(a,b)
 v=v.replace('helautomatisk dokumentfångst av dokument','helautomatisk dokumentfångst')
 v=v.replace('automatisk dokumentfångst som har skapats','automatisk dokumentfångst för dokument som har skapats')
 if v!=old:
  changes.append({'source':e.msgid,'context':e.msgctxt,'before':old,'after':v})
  e.msgstr=v
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=v))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'sv-full.po'));focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(x.msgstr for x in focus)+'\n')
print('Changed',len(changes))
