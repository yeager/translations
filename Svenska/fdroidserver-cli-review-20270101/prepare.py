from pathlib import Path
import polib,json
r=Path(__file__).parent;p=polib.pofile(str(r/'original.po'))
fix={
'No signed output directory - nothing to do':'Katalogen med signerade utdata saknas – inget att göra',
'Sign indexes created using update --nosign':'Signera index som skapats med update --nosign',
'When configured for signed indexes, create only unsigned indexes at this stage':'När konfigurationen anger signerade index skapas endast osignerade index i det här steget',
'When linting the entire repository yamllint is disabled by default. This option forces yamllint regardless.':'När hela förrådet kontrolleras körs yamllint inte som standard. Det här alternativet tvingar fram körning av yamllint ändå.',
}
changes=[];f=polib.POFile();f.metadata=p.metadata
for e in p:
 if e.obsolete or e.fuzzy or e.msgid not in fix:continue
 before=e.msgstr;e.msgstr=fix[e.msgid]
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,translation=e.msgstr));f.append(e)
assert len(changes)==4
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
