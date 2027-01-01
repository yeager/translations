from pathlib import Path
import sys,polib,json
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/noark/noark5/sv/file/',params={'format':'po'},timeout=120)
r.raise_for_status()
po=polib.pofile(r.text)
rules=[
('Noark 5 angir regler','fångst och frysning','infångning och låsning'),
('Dokumentene skal organiseres','frysas för all fortsatt redigering','låsas för all fortsatt redigering'),
('En løsning for fleksibel','dokumentfångst','infångning av dokument'),
('Noark\xa05 må ha','hantera fångst och bevarande','hantera infångning och bevarande'),
('Fangst, frys og forvaltning','Fångst, låsning','Infångning, låsning'),
('<emphasis>Dokumentbeskrivelser</emphasis>','dokumentbeskrivningar','dokumentbeskrivningar'),
('<emphasis>Dokumentbeskrivelser</emphasis>','Dokumentbeskrivningar','Dokumentbeskrivningar'),
('Deler av mappetittelen','titelns första del','mapptitelns första del'),
('Klassifikasjon: Dette er primært','födelsenummer','norska personnummer'),
('Søkeresultat skal avspeile','den aktuella åtkomsten','användarens aktuella åtkomst'),
('Metadata har flere viktige','har begränsad bevarandetid','har en begränsad bevarandetid'),
('I arkivsammenheng er journal','återkommande, kronologiska rapporter','periodiska, kronologiska rapporter'),
]
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in po:
 if e.obsolete or e.fuzzy or not e.msgstr:continue
 new=e.msgstr
 for prefix,old,repl in rules:
  if e.msgid.startswith(prefix):
   if old not in new:raise RuntimeError('Unexpected translation for '+prefix)
   new=new.replace(old,repl)
 if new!=e.msgstr:
  changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=new))
  e.msgstr=new
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new))
assert len(changes)>=8,len(changes)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'sv-full.po'));focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
