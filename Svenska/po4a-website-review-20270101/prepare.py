from pathlib import Path
import polib,json
r=Path(__file__).parent;p=polib.pofile(str(r/'original.po'))
titles={'Welcome':'Välkommen','Documentation':'Dokumentation','Download':'Hämta','Get Involved':'Engagera dig'}
fix={
'rubydoc: RubyDoc (RD) documents':'rubydoc: RubyDoc-dokument (RD)',
'man: Good old manual page format':'man: Det gamla, välbekanta manualsidesformatet',
'kernelhelp: Help messages of each kernel compilation option':'kernelhelp: Hjälptexter för kärnans kompileringsalternativ',
'Rewrite all tests to make them more robust and less permissive.':'Alla tester skrevs om för att bli robustare och mindre tillåtande.',
'Rewrite the documentation for sake of clarity and brevity.':'Dokumentationen skrevs om för att bli tydligare och kortare.',
}
changes=[];focus=polib.POFile();focus.metadata=p.metadata
for e in p:
 if e.obsolete or e.fuzzy:continue
 before=e.msgstr
 for en,sv in titles.items():
  if 'title="'+en+'"' in e.msgid:
   assert 'title="'+en+'"' in e.msgstr
   e.msgstr=e.msgstr.replace('title="'+en+'"','title="'+sv+'"')
 if e.msgid in fix:e.msgstr=fix[e.msgid]
 if e.msgid.startswith('The po4a (PO for anything)'):
  assert e.msgstr.startswith('Po4a ');e.msgstr='po4a '+e.msgstr[5:]
 if e.msgid.startswith('Greatly improve the gettextization'):
  e.msgstr=e.msgstr.replace('och skriv om flera','och skrev om flera')
 if e.msgid.startswith('Many bug fixes and improvement in'):
  e.msgstr=e.msgstr.replace('Mardown','Markdown').replace('xHTML','XHTML')
 if before!=e.msgstr:
  changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,translation=e.msgstr));focus.append(e)
assert len(changes)>=12,len(changes)
p.save(str(r/'submitted.po'));focus.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
