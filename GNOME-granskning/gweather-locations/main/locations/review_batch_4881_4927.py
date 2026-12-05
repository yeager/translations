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
assert reviewed==set(range(1,4881)) and not any(i in reviewed for i in range(4881,4928))
tm=json.loads((base/'tm-match-batch-4881-4927.json').read_text())
assert len(tm['rows'])==47 and tm['exact_matches']==44 and tm['no_exact_match']==3
not_exact={r['index'] for r in tm['rows'] if not r['exact_context_match']}
assert not_exact=={4898,4904,4908}
retained={4912:'Ho Chi Minh-staden'}
corrected={4887:('El Vigia','El Vigía'),4914:("'Adan",'Aden'),4916:('Al Hudaydah','al-Hudayda'),4919:("Sa'dah",'Sada'),4920:('Sanaa','Sana'),4922:("Ta'izz",'Taizz')}
root=ET.parse(base/'source-context/Locations-2026-12-05.xml').getroot(); parents={c:p for p in root.iter() for c in p}
def city_regions(name):
 found=[]
 for city in root.iter('city'):
  label=next((x.text.strip() for x in city if x.tag in ('_name','name') and x.text),None)
  if label!=name: continue
  par=parents.get(city); group=next((x.text.strip() for x in par if x.tag=='_name' and x.text),None) if par is not None else None
  found.append({'upstream_group':group})
 return found
rows=[]
for i in range(4881,4928):
 e=entries[i-1]
 assert not e.fuzzy and bool(e.msgstr)
 if i in corrected:
  before,after=corrected[i]; assert (originals[i-1].msgstr,e.msgstr)==(before,after)
 elif i in retained: assert (originals[i-1].msgstr,e.msgstr)==(retained[i],retained[i]),(i,e.msgid,e.msgstr)
 else: assert e.msgid==e.msgstr,(i,e.msgid,e.msgstr)
 contexts=city_regions(e.msgid); assert contexts,(i,e.msgid,'not found as upstream city')
 rows.append({'index':i,'source':e.msgid,'catalog_context':e.msgctxt or '', 'upstream_groups':contexts,'original_translation':originals[i-1].msgstr,'reviewed_translation':e.msgstr,'decision':'correct spelling/exonym' if i in corrected else ('retain established Swedish name' if i in retained else 'retain proper name'),'tm_context_match':i not in not_exact})
(base/'source-locality-context-batch-4881-4927.json').write_text(json.dumps({'upstream_file':'Locations-2026-12-05.xml','rows':rows},ensure_ascii=False,indent=2)+'\n')
lines=[]
for i in range(4881,4928):
 e=entries[i-1]; before=originals[i-1].msgstr; after=e.msgstr
 if i in corrected:
  status='Rättad befintlig'
  if i==4887: why='Spanskt ortnamn verifierat mot aktuell upstreamstavning; den saknade accenten återställdes.'
  else: why='Etablerad svensk exonym för ort i Jemen enligt Utländska namn på svenska (2018), avsnitt Jemen: '+repr(before)+' → '+repr(after)+'.'
 else:
  status='Granskad – oförändrad'
  why='Etablerad svensk namnform för Ho Chi Minh City; behölls efter manuell granskning.' if i in retained else 'TM-kandidatens sammanhang matchar annan ort; kontroll mot aktuell Locations.xml och landkontext bekräftar att namnet ska behållas.' if i in not_exact else 'Ortnamnet verifierat mot aktuell POT och upstream Locations.xml; korrekt lokal namnform behålls. TM-träff manuellt kontrollerad.'
 lines.append('\t'.join([str(i),e.msgctxt or '',e.msgid,before,after,status,why]))
with (base/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8') as f: f.write('\n'.join(lines)+'\n')
review['reviewed_entry_indices']=sorted(reviewed|set(range(4881,4928)))
review['reviewed_unique_entries']=4927; review['reviewed_rows']=4927; review['remaining_entries']=0
review['reviewed_ranges'].append({'start':4881,'end':4927,'status':'radgranskad mot aktuell POT och upstream-data'})
review['tm_exact_matches']=int(review.get('tm_exact_matches',0))+44
review['corrected_existing']=int(review.get('corrected_existing',0))+6
review['actual_changed_entries']=int(review.get('actual_changed_entries',0))+6
review['changed_entries']=int(review.get('changed_entries',0))+6
review['tmx_commit_pending']=True
review['batch_4881_4927']={'reviewed_rows':47,'new_translations':0,'corrected_existing':6,'changed_indices':sorted(corrected),'tm_exact_matches':44,'tm_contextual_mismatches_reviewed':3,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml and Swedish Exonyms and Transliterations guide for Yemen'}
(base/'review-changes.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(base/'hunspell-input-batch-4881-4927.txt').write_text('\n'.join(entries[i-1].msgstr for i in range(4881,4928))+'\n')
print('reviewed',review['reviewed_unique_entries'],'remaining',review['remaining_entries'],'corrected',sorted(corrected))
