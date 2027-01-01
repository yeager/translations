from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
repl={'# Read PO file':'# Läs PO-filen','# Add an entry':'# Lägg till en post','# Extract a translation':'# Hämta en översättning',"# returns 'bonjour'":"# returnerar 'bonjour'",'# Write back to a file':'# Skriv tillbaka till en fil','# Read POD from STDIN and write to STDOUT.':'# Läs POD från STDIN och skriv till STDOUT.','# Read POD from file.pod and write to file.txt.':'# Läs POD från file.pod och skriv till file.txt.'}
changes=[];f=polib.POFile();f.metadata=po.metadata
for e in po:
 if e.obsolete or e.fuzzy or e.msgstr!=e.msgid or not e.msgid.startswith('    use Locale::Po4a::'): continue
 before=e.msgstr
 for a,b in repl.items():e.msgstr=e.msgstr.replace(a,b)
 if before!=e.msgstr:
  changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,translation=e.msgstr))
  f.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr))
assert len(changes)==2
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'submitted.po'));f.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
