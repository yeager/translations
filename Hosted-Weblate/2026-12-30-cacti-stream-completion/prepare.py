from pathlib import Path
import polib,json,sys
d=Path(__file__).resolve().parent
po=polib.pofile(str(d.parent/'cacti-current-catalog-audit/catalogs/stream.po'))
entries=[e for e in po if not e.obsolete and (e.fuzzy or (not e.msgstr and not any(e.msgstr_plural.values())))]
rows=[]; out=polib.POFile();out.metadata=polib.pofile(str(d.parent/'cacti-weathermap-history/review.po')).metadata
out.metadata['Plural-Forms']='nplurals=2; plural=(n != 1);'
suffix=sys.argv[1] if len(sys.argv)>1 else '000'
for f in [d/f'targets-{suffix}.txt']:
 for line in f.read_text().splitlines():
  fields=line.split('\t');i=int(fields[0]);e=entries[i];targets=fields[1:]
  assert len(targets)==(2 if e.msgid_plural else 1),(i,targets)
  before=[e.msgstr_plural.get(j,'') for j in range(2)] if e.msgid_plural else [e.msgstr]
  rows.append(dict(index=i,component='stream',source=[e.msgid,e.msgid_plural] if e.msgid_plural else [e.msgid],before=before,after=targets,fuzzy=e.fuzzy,context=e.msgctxt,occurrences=e.occurrences))
  item=polib.POEntry(msgid=e.msgid,msgid_plural=e.msgid_plural,flags=[x for x in e.flags if x!='fuzzy'])
  if e.msgid_plural:item.msgstr_plural=dict(enumerate(targets))
  else:item.msgstr=targets[0]
  out.append(item)
assert len({r['index'] for r in rows})==len(rows)
suffix=sys.argv[1] if len(sys.argv)>1 else '000'
(d/f'changes-{suffix}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
out.save(str(d/f'review-{suffix}.po'));out.save(str(d/'catalog.po'))
(d/'text.txt').write_text('\n'.join(t for r in rows for t in r['after'])+'\n')
print('Prepared',len(rows))
