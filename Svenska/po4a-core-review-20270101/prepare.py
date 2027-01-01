from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
'kernelhelp: Help messages of each kernel compilation option.':'kernelhelp: Hjälptexter för kärnans kompileringsalternativ.',
'man: Good old manual page format.':'man: Det gamla, välbekanta manualsidesformatet.',
"Invalid 'unknown_macros' value. Must be one of:\n":'Ogiltigt värde för "unknown_macros". Måste vara ett av följande:\n',
'This file was generated with docbook-to-man. Translate the source file with the sgml module of po4a.':'Denna fil genererades med docbook-to-man. Översätt källfilen med sgml-modulen i po4a.',
'This file was generated with %s. You should translate the source file, but continuing anyway.':'Denna fil genererades med %s. Du bör översätta källfilen, men körningen fortsätter ändå.',
"This file contains the line '%s'. You should translate the source file, but continuing anyway.":'Denna fil innehåller raden "%s". Du bör översätta källfilen, men körningen fortsätter ändå.',
'The translated and master file are the same.':'Den översatta filen och huvudfilen är samma fil.',
"Cannot create directory '%s': %s":'Kan inte skapa katalogen "%s": %s',
}
changes=[];f=polib.POFile();f.metadata=p.metadata
for e in p:
 if e.obsolete or e.msgid not in fix:continue
 assert not e.fuzzy
 before=e.msgstr;e.msgstr=fix[e.msgid]
 if before!=e.msgstr:
  changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,translation=e.msgstr));f.append(e)
assert len(changes)>=7
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
