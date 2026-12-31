import collections,json,polib,re
from pathlib import Path
root=Path(__file__).resolve().parent
base=root.parent
po=polib.pofile(str(base/'peach-remaining-full-qa-20261231/dev/catalog.po'))
flags=json.loads((base/'peach-dev-error-triage-20261231/error-triage.json').read_text())
entries={e.msgctxt:e for e in po}
rows=[]
for flag in flags:
 e=entries[flag['key']]
 tokens=lambda s:collections.Counter(re.findall(r'\{\{\s*[\w.]+(?:,\s*\w+)?\s*\}\}',s))
 a,b=tokens(e.msgid),tokens(e.msgstr)
 rows.append(dict(key=e.msgctxt,rule=flag['rule'],
  source_linebreaks=e.msgid.count('\n'),target_linebreaks=e.msgstr.count('\n'),
  literal_backslash_n_equal=e.msgid.count(r'\n')==e.msgstr.count(r'\n'),
  missing_interpolation=list((a-b).elements()),extra_interpolation=list((b-a).elements())))
(root/'review.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Reviewed',len(rows),'literal escape differences',sum(not r['literal_backslash_n_equal'] for r in rows),
 'interpolation differences',sum(bool(r['missing_interpolation'] or r['extra_interpolation']) for r in rows))
