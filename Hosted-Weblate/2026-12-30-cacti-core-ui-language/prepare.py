from pathlib import Path
import polib,json,hashlib,re
d=Path(__file__).resolve().parent
fix={
'Clear Filtered':'Rensa filtret',
'Hook into Tree':'Anslut till träd',
'At Subtree':'I underträd',
'Graph Types':'Graftyper',
'Graph List':'Graflista',
'Unlock Graph.':'Lås upp grafen.',
'Lock Graph.':'Lås grafen.',
'SNMP Get OID Limit':'Gräns för antal OID:er per SNMP Get',
'Autocomplete Enabled':'Automatisk komplettering aktiverad',
'Head Lines':'Första raderna',
'Interval Frequency':'Frekvens inom intervallet',
'Image attach type':'Typ av bildbilaga',
'does not begin with':'börjar inte med',
'matches':'matchar',
}
rows=[]
for e in polib.pofile(str(d.parent/'cacti-current-catalog-audit/catalogs/core.po')):
 if e.msgid in fix and not e.obsolete and not e.fuzzy:
  rows.append(dict(component='core',source=e.msgid,before=e.msgstr,after=fix[e.msgid],occurrences=e.occurrences))
assert len(rows)==len(fix)
(d/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
out=polib.POFile();out.metadata=polib.pofile(str(d.parent/'cacti-weathermap-history/review.po')).metadata
for r in rows:out.append(polib.POEntry(msgid=r['source'],msgstr=r['after']))
out.save(str(d/'review.po'));out.save(str(d/'catalog.po'))
(d/'text.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
root=Path('/tmp/cacti-followup-core')
files=[p for p in root.rglob('*.php') if 'locales' not in p.parts]
evidence=[]
for r in rows:
 hits=[]
 for p in files:
  b=p.read_bytes()
  for i,line in enumerate(b.decode(errors='replace').splitlines(),1):
   if re.search(r"__\w*\('"+re.escape(r['source'])+r"'\)",line):
    hits.append(dict(file=str(p.relative_to(root)),line=i,sha256=hashlib.sha256(b).hexdigest()))
  if len(hits)>=3:break
 evidence.append(dict(source=r['source'],matches=hits[:3]))
print('Prepared',len(rows),'source matches',sum(bool(e['matches']) for e in evidence))
(d/'source-evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
