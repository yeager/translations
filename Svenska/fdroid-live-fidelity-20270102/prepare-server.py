from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'fdroidserver-sv.po'))
replacements={
'Commit changes, push, then make a merge request':'Checka in ändringarna, skicka dem och skapa sedan en sammanslagningsbegäran',
'Committing index files to git mirror':'Checkar in indexfiler i Git-spegeln',
'ERROR: unsupported CI type, patches welcome!':'FEL: CI-typen stöds inte, korrigeringar välkomnas!',
'ERROR: unsupported git host "%s", patches welcome!':'FEL: Git-värden ”%s” stöds inte, korrigeringar välkomnas!',
'Build metadata git repo has uncommited changes!':'Git-förrådet för byggmetadata har ändringar som inte har checkats in!',
'Run on git repo that has uncommitted changes':'Kör på ett Git-förråd med ändringar som inte har checkats in',
}
changes=[]
for e in po:
 if e.msgid in replacements:
  changes.append({'context':e.msgctxt,'source':e.msgid,'before':e.msgstr,'after':replacements[e.msgid]})
  e.msgstr=replacements[e.msgid]
assert len(changes)==len(replacements)
(p/'server-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'server-candidate.po'))
print('Prepared',len(changes))
