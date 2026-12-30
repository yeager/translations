from pathlib import Path
import polib,json
d=Path(__file__).resolve().parent
po=polib.pofile(str(d.parent/'cacti-current-catalog-audit/catalogs/hmib.po'))
entries=[e for e in po if not e.obsolete and not e.fuzzy and e.msgstr and ('Host MIB' in e.msgid or 'Watch Rule' in e.msgid or 'Watch List' in e.msgid)]
out=polib.POFile();out.metadata=polib.pofile(str(d.parent/'cacti-weathermap-history/review.po')).metadata
rows=[]
for line in (d/'targets.txt').read_text().splitlines():
 i,t=line.split('\t',1);i=int(i);e=entries[i]
 if e.msgstr==t:continue
 rows.append(dict(index=i,component='hmib',source=[e.msgid],before=[e.msgstr],after=[t],fuzzy=False,context=e.msgctxt,occurrences=e.occurrences))
 out.append(polib.POEntry(msgid=e.msgid,msgstr=t,flags=e.flags))
assert len(entries)==50
(d/'changes-000.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
out.save(str(d/'review-000.po'));out.save(str(d/'catalog.po'))
(d/'text.txt').write_text('\n'.join(r['after'][0] for r in rows)+'\n')
print('Changed',len(rows),'of',len(entries))
