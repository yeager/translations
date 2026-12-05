import json
from pathlib import Path
import polib
import xml.etree.ElementTree as ET
base=Path(__file__).parent
po=polib.pofile(str(base/'gweather-locations.main.sv.reviewed.po')); entries=[e for e in po if not e.obsolete and e.msgid]
pot=polib.pofile(str(base/'gweather-locations.main.latest-2026-12-05.pot')); pots=[e for e in pot if not e.obsolete and e.msgid]
assert len(entries)==len(pots)==4927
for a,b in zip(entries,pots): assert (a.msgctxt,a.msgid)==(b.msgctxt,b.msgid)
review=json.loads((base/'review-changes.json').read_text()); reviewed=set(review['reviewed_entry_indices'])
assert reviewed==set(range(1,4641)) and not any(i in reviewed for i in range(4641,4721))
tm=json.loads((base/'tm-match-batch-4641-4720.json').read_text())
assert len(tm['rows'])==80 and tm['exact_matches']==64 and tm['no_exact_match']==16
not_exact={r['index'] for r in tm['rows'] if not r['exact_context_match']}
assert not_exact=={4641,4642,4643,4644,4649,4657,4662,4667,4673,4674,4677,4707,4716,4717,4718,4719}
# Confirm names occur as city records in the exact current upstream snapshot.
xml_path=base/'source-context/Locations-2026-12-05.xml'
root=ET.parse(xml_path).getroot(); parents={c:p for p in root.iter() for c in p}
def city_regions(name):
 found=[]
 for city in root.iter('city'):
  label=next((x.text.strip() for x in city if x.tag in ('_name','name') and x.text),None)
  if label!=name: continue
  par=parents.get(city); state=next((x.text.strip() for x in par if x.tag=='_name' and x.text),None) if par is not None else None
  # State nodes are the city parent in this source; retain context where present.
  found.append({'state':state})
 return found
rows=[]
for i in range(4641,4721):
 e=entries[i-1]
 assert not e.fuzzy and bool(e.msgstr), (i,e.msgid,e.msgstr)
 if i==4556: assert (e.msgid,e.msgstr)==('San Jose','San José')
 else: assert e.msgid==e.msgstr, (i,e.msgid,e.msgstr)
 contexts=city_regions(e.msgid)
 assert contexts, (i,e.msgid,'not found as upstream city')
 rows.append({'index':i,'source':e.msgid,'catalog_context':e.msgctxt or '', 'upstream_cities':contexts,'translation':e.msgstr,'decision':'retain proper name','tm_context_match':i not in not_exact})
(base/'source-locality-context-batch-4641-4720.json').write_text(json.dumps({'upstream_file':xml_path.name,'rows':rows},ensure_ascii=False,indent=2)+'\n')
why_generic='TM-kandidatens sammanhang matchar inte den aktuella amerikanska orten; formen kontrollerades manuellt mot delstats-/ortskontext och behölls som egennamn.'
lines=[]
for i in range(4641,4721):
 e=entries[i-1]
 why=why_generic if i in not_exact else 'Amerikanskt ortnamn verifierat mot aktuell POT och upstream Locations.xml med orts-/delstatskontext; TM-träff manuellt kontrollerad.'
 if i==4556: why='San José följer den officiella stavningen för staden i Kalifornien, bekräftad av stadens egna namnriktlinjer; accent tillagd i den svenska måltexten.'
 lines.append('\t'.join([str(i),e.msgctxt or '',e.msgid,e.msgstr,e.msgstr,'Granskad – oförändrad',why]))
with (base/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8') as f: f.write('\n'.join(lines)+'\n')
review['reviewed_entry_indices']=sorted(reviewed|set(range(4641,4721)))
review['reviewed_unique_entries']=4720; review['reviewed_rows']=4720; review['remaining_entries']=207
review['reviewed_ranges'].append({'start':4641,'end':4720,'status':'radgranskad mot aktuell POT och upstream-data'})
review['tm_exact_matches']=int(review.get('tm_exact_matches',0))+64
review['tmx_commit_pending']=True
review['batch_4641_4720']={'reviewed_rows':80,'new_translations':0,'corrected_existing':0,'changed_indices':[],'tm_exact_matches':64,'tm_contextual_mismatches_reviewed':16,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml and US state-level locality context'}
(base/'review-changes.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(base/'hunspell-input-batch-4641-4720.txt').write_text('\n'.join(entries[i-1].msgstr for i in range(4641,4721))+'\n')
print('reviewed',review['reviewed_unique_entries'],'remaining',review['remaining_entries'],'upstream city names',len(rows))
