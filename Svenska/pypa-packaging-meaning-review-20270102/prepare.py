from pathlib import Path
import polib,json,sys
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/pypa/packaging-python-org/sv/file/',params={'format':'po'},timeout=120);r.raise_for_status()
po=polib.pofile(r.text)
def idx(p):return {(e.msgctxt,e.msgid):e.msgstr for e in p if not e.obsolete}
assert idx(po)==idx(polib.pofile(str(p/'baseline.po'))),'Catalog changed; re-review'
(p/'original.po').write_bytes(r.content)
rules=[
('Observe that the core metadata','normaliserar däremot etiketterna','normaliserar däremot metadata'),
('You should generally *not* include','såvida det inte finns implementationsspecifika skäl som servern behöver ta hänsyn till','såvida du inte har implementationsspecifika skäl som du vill att servern ska ta hänsyn till'),
('Yanked files are always ignored, unless they are the only file that matches a version specifier','utom när de är de enda filer som matchar','utom när en återkallad fil är den enda som matchar'),
('Yanked files are always ignored, unless they are the only file that matches what a lock file','utom när de är de enda filer som matchar','utom när en återkallad fil är den enda som matchar'),
('The desirable experience for users','bör den agera som om filen inte hade återkallats','bör datorn agera som om filen inte hade återkallats'),
('The published wheels require','kan Python-paketet misslyckas och ge felmeddelanden','kan Python-paketet ge felmeddelanden'),
('The published wheels require','eller till och med fungera felaktigt','eller till och med fungera felaktigt'),
('The inclusion of the local version label','potentiellt ändrade ombyggen av nedströmsintegratörer','potentiellt ändrade ombyggda utgåvor från nedströmsintegratörer'),
]
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in po:
 if e.obsolete or e.fuzzy or not e.msgstr:continue
 new=e.msgstr
 for prefix,old,repl in rules:
  if e.msgid.startswith(prefix):
   if old not in new:raise RuntimeError('Unexpected translation: '+prefix)
   new=new.replace(old,repl)
 if new!=e.msgstr:
  changes.append(dict(context=e.msgctxt,source=e.msgid,before=e.msgstr,after=new))
  e.msgstr=new
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new))
assert len(changes)==7,len(changes)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
