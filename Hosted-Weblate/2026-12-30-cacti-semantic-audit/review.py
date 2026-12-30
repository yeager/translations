"""Review active entries only in the saved Cacti catalogs."""
import json,pathlib,polib
root=pathlib.Path(__file__).parent
workspace=root.parent
fix={
 'If this directory is not empty, then your original RRDfiles will be backed up to this location.':
  'Om katalogen inte är tom säkerhetskopieras de ursprungliga RRD-filerna till den.',
 'Combine restrictions with AND, OR, NOT and parentheses; %s matches a substring, %s a non-empty value, and a bare word searches the Search columns, e.g. %s.':
  'Kombinera begränsningar med AND, OR, NOT och parenteser; %s matchar en delsträng, %s ett värde som inte är tomt och ett fristående ord används för att söka i sökkolumnerna, till exempel %s.',
}
rows=[]
for file in sorted((workspace/'cacti-sv/remote-after').glob('*.po')):
 for e in polib.pofile(str(file)):
  if e.msgid not in fix or e.obsolete or e.fuzzy:continue
  rows.append(dict(component=file.stem,source=e.msgid,before=e.msgstr,after=fix[e.msgid]))
assert len(rows)==3
(root/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for r in rows:
 po.append(polib.POEntry(msgctxt=r['component'],msgid=r['source'],msgstr=r['after'],flags=['php-format'] if '%s' in r['source'] else []))
po.save(str(root/'qa/catalog.po'))
(root/'qa/text.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
print('Active entries reviewed:',len(rows))
