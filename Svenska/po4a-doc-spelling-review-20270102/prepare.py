from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
rules=[
('Returns statistics about the hit ratio','träfffrekvensen för gettext','andelen träffar i gettext'),
('WRITING DERIVATE MODULES','HÄRDLEDDA','HÄRLEDDA'),
("This module is still very limited","nroff-tolkar","nroff-tolk"),
("This module is still very limited","manpages-författare","manualsidesförfattare"),
('Locale::Po4a::Wml is a module','ett modul','en modul'),
('When B<po4a> runs for the first time','strängnärhetsalgoritm','algoritm för stränglikhet'),
('This little bone is the core','översättningspo-filerna','PO-filerna med översättningar'),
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
  e.msgstr=new;focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new))
assert len(changes)==6,len(changes)
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
