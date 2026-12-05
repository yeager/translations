import json
from datetime import date
from pathlib import Path
import polib
base=Path(__file__).parent
po_path=base/'gweather-locations.main.sv.reviewed.po'
pot_path=base/'gweather-locations.main.latest-2026-12-05.pot'
po=polib.pofile(str(po_path)); entries=[e for e in po if not e.obsolete and e.msgid]
pot=polib.pofile(str(pot_path)); pots=[e for e in pot if not e.obsolete and e.msgid]
assert len(entries)==len(pots)==4927
for a,b in zip(entries,pots):
 assert (a.msgctxt,a.msgid)==(b.msgctxt,b.msgid)
review=json.loads((base/'review-changes.json').read_text())
indices=set(review['reviewed_entry_indices'])
assert all(i in indices for i in range(1,4401))
assert not any(i in indices for i in range(4401,4481))
tm=json.loads((base/'tm-match-batch-4401-4480.json').read_text())
assert len(tm['rows'])==80 and tm['exact_matches']==64 and tm['no_exact_match']==16
# The source catalog and upstream Locations.xml identify all 80 as US locations;
# exact TMs were still reviewed manually, and context-conflicting candidates were rejected.
exceptions={r['index'] for r in tm['rows'] if not r['exact_context_match']}
assert exceptions=={4402,4403,4404,4405,4406,4420,4421,4428,4429,4438,4439,4450,4451,4452,4453,4463}
for i in range(4401,4481):
 e=entries[i-1]
 assert e.msgid==e.msgstr, (i,e.msgid,e.msgstr)
 assert not e.fuzzy and bool(e.msgstr)
context_mismatch='TM-kandidatens sammanhang gäller annat land eller annan ort; formen kontrollerades manuellt mot amerikansk delstatskontext och behölls som egennamn.'
lines=[]
for i in range(4401,4481):
 e=entries[i-1]
 why='Amerikanskt ortnamn verifierat mot aktuell POT och upstream Locations.xml med orts-/delstatskontext; oförändrat egennamn. TM-träff manuellt kontrollerad.'
 if i in exceptions: why=context_mismatch
 lines.append('\t'.join([str(i),e.msgctxt or '',e.msgid,e.msgstr,e.msgstr,'Granskad – oförändrad',why]))
audit=base/'review-audit-2026-12-05.tsv'
with audit.open('a',encoding='utf-8') as f: f.write('\n'.join(lines)+'\n')
review['reviewed_entry_indices']=sorted(indices|set(range(4401,4481)))
review['reviewed_unique_entries']=4480
review['reviewed_rows']=4480
review['remaining_entries']=447
review['reviewed_ranges'].append({'start':4401,'end':4480,'status':'radgranskad mot aktuell POT och upstream-data'})
review['tm_exact_matches']=int(review.get('tm_exact_matches',0))+64
review['tmx_commit_pending']=True
review['batch_4401_4480']={'reviewed_rows':80,'new_translations':0,'corrected_existing':0,'changed_indices':[], 'tm_exact_matches':64,'tm_contextual_mismatches_reviewed':16,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml and US state-level locality context'}
(base/'review-changes.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(base/'hunspell-input-batch-4401-4480.txt').write_text('\n'.join(entries[i-1].msgstr for i in range(4401,4481))+'\n')
print('reviewed',review['reviewed_unique_entries'],'remaining',review['remaining_entries'],'exact_tm',tm['exact_matches'],'contextual_tm_mismatches',tm['no_exact_match'])
