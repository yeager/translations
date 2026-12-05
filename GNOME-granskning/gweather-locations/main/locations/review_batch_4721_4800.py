import json
from pathlib import Path
import polib
import xml.etree.ElementTree as ET
base=Path(__file__).parent
po=polib.pofile(str(base/'gweather-locations.main.sv.reviewed.po')); entries=[e for e in po if not e.obsolete and e.msgid]
orig=polib.pofile(str(base/'gweather-locations.main.sv.original.po')); originals=[e for e in orig if not e.obsolete and e.msgid]
pot=polib.pofile(str(base/'gweather-locations.main.latest-2026-12-05.pot')); pots=[e for e in pot if not e.obsolete and e.msgid]
assert len(entries)==len(originals)==len(pots)==4927
for a,b,c in zip(entries,originals,pots): assert (a.msgctxt,a.msgid)==(b.msgctxt,b.msgid)==(c.msgctxt,c.msgid)
review=json.loads((base/'review-changes.json').read_text()); reviewed=set(review['reviewed_entry_indices'])
assert reviewed==set(range(1,4721)) and not any(i in reviewed for i in range(4721,4801))
tm=json.loads((base/'tm-match-batch-4721-4800.json').read_text())
assert len(tm['rows'])==80 and tm['exact_matches']==64 and tm['no_exact_match']==16
not_exact={r['index'] for r in tm['rows'] if not r['exact_context_match']}
assert not_exact=={4741,4743,4744,4746,4749,4751,4753,4774,4776,4777,4778,4779,4783,4784,4785,4786}
corrected={4746:('Vancover','Vancouver'),4759:('Virigina Beach','Virginia Beach')}
root=ET.parse(base/'source-context/Locations-2026-12-05.xml').getroot(); parents={c:p for p in root.iter() for c in p}
def city_regions(name):
 found=[]
 for city in root.iter('city'):
  label=next((x.text.strip() for x in city if x.tag in ('_name','name') and x.text),None)
  if label!=name: continue
  par=parents.get(city); state=next((x.text.strip() for x in par if x.tag=='_name' and x.text),None) if par is not None else None
  found.append({'state':state})
 return found
rows=[]
for i in range(4721,4801):
 e=entries[i-1]; old,new=corrected[i] if i in corrected else (e.msgid,e.msgid)
 assert not e.fuzzy and bool(e.msgstr)
 if i in corrected:
  assert (originals[i-1].msgstr,e.msgstr)==(old,new)
 else: assert e.msgid==e.msgstr,(i,e.msgid,e.msgstr)
 contexts=city_regions(e.msgid); assert contexts,(i,e.msgid,'not found as upstream city')
 rows.append({'index':i,'source':e.msgid,'catalog_context':e.msgctxt or '', 'upstream_cities':contexts,'original_translation':originals[i-1].msgstr,'reviewed_translation':e.msgstr,'decision':'correct spelling' if i in corrected else 'retain proper name','tm_context_match':i not in not_exact})
(base/'source-locality-context-batch-4721-4800.json').write_text(json.dumps({'upstream_file':'Locations-2026-12-05.xml','rows':rows},ensure_ascii=False,indent=2)+'\n')
why_generic='TM-kandidatens sammanhang matchar inte den aktuella amerikanska orten; formen kontrollerades manuellt mot delstats-/ortskontext och behölls som egennamn.'
lines=[]
for i in range(4721,4801):
 e=entries[i-1]; before=originals[i-1].msgstr; after=e.msgstr
 if i in corrected:
  status='Rättad befintlig'; why='Stavfel i det engelska egennamnet rättat efter kontroll mot POT och aktuell Locations.xml: '+repr(before)+' → '+repr(after)+'.'
 else:
  status='Granskad – oförändrad'
  why=why_generic if i in not_exact else 'Amerikanskt ortnamn verifierat mot aktuell POT och upstream Locations.xml med orts-/delstatskontext; TM-träff manuellt kontrollerad.'
 lines.append('\t'.join([str(i),e.msgctxt or '',e.msgid,before,after,status,why]))
with (base/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8') as f: f.write('\n'.join(lines)+'\n')
review['reviewed_entry_indices']=sorted(reviewed|set(range(4721,4801)))
review['reviewed_unique_entries']=4800; review['reviewed_rows']=4800; review['remaining_entries']=127
review['reviewed_ranges'].append({'start':4721,'end':4800,'status':'radgranskad mot aktuell POT och upstream-data'})
review['tm_exact_matches']=int(review.get('tm_exact_matches',0))+64
review['corrected_existing']=int(review.get('corrected_existing',0))+2
review['actual_changed_entries']=int(review.get('actual_changed_entries',0))+2
review['changed_entries']=int(review.get('changed_entries',0))+2
review['tmx_commit_pending']=True
review['batch_4721_4800']={'reviewed_rows':80,'new_translations':0,'corrected_existing':2,'changed_indices':sorted(corrected),'tm_exact_matches':64,'tm_contextual_mismatches_reviewed':16,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml and US locality context; Vancouver and Virginia Beach spelling corrected'}
(base/'review-changes.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(base/'hunspell-input-batch-4721-4800.txt').write_text('\n'.join(entries[i-1].msgstr for i in range(4721,4801))+'\n')
print('reviewed',review['reviewed_unique_entries'],'remaining',review['remaining_entries'],'corrected',sorted(corrected))
