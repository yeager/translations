import json,re,sys,xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
D=Path(__file__).parent; batch=D.parent
live=json.loads((D/'live-readback.json').read_text()); refs=json.loads((D/'references-readback.json').read_text()); change_doc=json.loads((D/'changes-readback.json').read_text()); changes={x['key']:x for x in change_doc['changes']}
owner_map=refs['owners']; alias_map={x['alias_key']:x for x in refs['aliases']}
missing_ref=json.loads((D/'missing-lokalise-reference-owner.json').read_text())
rows=live['rows']; candidate=json.loads((batch/'2026-12-02-reviewed-core-uncovered-0362-candidate-120.json').read_text())
entries=[]
for row in rows:
 key=row['key']; change=changes.get(key); alias=alias_map.get(key)
 if alias:
  source_resolved=alias['owner']['en']; current=change['after'] if change else alias['alias_sv']; owner=alias['owner_key']
  status='reference-live-owner-verified' if current==alias['owner']['sv'] else 'reference-follow-up-open'
  rationale='Källan är en nyckelreferens; engelska och svenska jämfördes live med ägarposten.'
 else:
  source_resolved=row['source_core']; current=change['after'] if change else row['swedish']; owner=None
  status='saved-and-read-back' if change and change['text_changed'] else 'reviewed-no-change'
  rationale=change.get('rationale','') if change else ''
 before=change['before'] if change and change['text_changed'] else (alias['alias_sv'] if alias else row['swedish'])
 if key=='component::onewire::entity::switch::latch_id::name': rationale='HA-dokumentationen beskriver posten som aktivitetslås för en ingångskanal; svensk term uppdaterad till Aktivitetslås.'
 if key=='component::local_calendar::config::step::user::data::import': rationale='Fältet väljer mellan att skapa en tom kalender och importera en iCalendar-fil; Startalternativ beskriver funktionen. Källtexten Starting Data är otydlig.'
 if key=='component::modem_callerid::config::abort::no_devices_found': rationale='Flödet filtrerar redan konfigurerade portar; Inga okonfigurerade enheter hittades anger detta tydligt.'
 entries.append({'full_key':key,'source_core':row['source_core'],'source_resolved':source_resolved,'lokalise_swedish_before':before,'proposed_swedish':current,'current_swedish':current,'decision':status,'rationale':rationale,'reference_owner_key':owner,'key_present_in_lokalise':True,'lokalise_key_id':row['key_id'],'lokalise_translation_id':row['swedish_translation_id'],'is_reviewed_flag':row.get('is_reviewed'),'is_unverified_flag':row.get('is_unverified'),'plural':row['is_plural'],'placeholders_match':sorted(re.findall(r'\{[^{}]+\}',row['source_lokalise']))==sorted(re.findall(r'\{[^{}]+\}',current)),'source_matches_core_directly':row['source_matches_core_directly'] or bool(alias),'source_revision':live['source_revision']} )
# The API has no localized key for this Core reference. Its live owner translation supplies the resolved target.
mr=missing_ref; oo=mr['owner']; key=mr['alias_key']; source=candidate['keys']
source_raw=next(x['source'] for x in source if x['key']==key)
entries.append({'full_key':key,'source_core':source_raw,'source_resolved':oo['en'],'lokalise_swedish_before':None,'proposed_swedish':oo['sv'],'current_swedish':oo['sv'],'decision':'reference-live-owner-verified','rationale':'Core använder en nyckelreferens. Nyckeln saknas i Lokalise; aktuell ägarpost hämtades live och dess svenska text används av referensen. Ingen separat aliastext att spara.','reference_owner_key':oo['key'],'key_present_in_lokalise':False,'lokalise_key_id':None,'lokalise_translation_id':None,'is_reviewed_flag':oo['is_reviewed'],'is_unverified_flag':oo['is_unverified'],'plural':False,'placeholders_match':sorted(re.findall(r'\{[^{}]+\}',oo['en']))==sorted(re.findall(r'\{[^{}]+\}',oo['sv'])),'source_matches_core_directly':True,'source_revision':live['source_revision']})
assert len(entries)==120 and len({x['full_key'] for x in entries})==120
assert all(x['placeholders_match'] for x in entries),[x['full_key'] for x in entries if not x['placeholders_match']]
(D/'reviewed-entries.json').write_text(json.dumps({'batch':'0362','source_revision':live['source_revision'],'entries':entries},ensure_ascii=False,indent=2)+'\n')
# Build a TMX import set from direct reviewed Core keys and the verified owners of reference keys; exclude aliases.
core=Path('/home/yeager/Dokument/ChatGPT/l10n/.ha-core-dev-20261202')
sys.path.insert(0,str(core))
from script.hassfest.translation_data import generate_upload_data

def flatten(x,prefix=''):
 out={}
 if isinstance(x,dict):
  for k,v in x.items():out.update(flatten(v,f'{prefix}::{k}' if prefix else k))
 elif isinstance(x,str):out[prefix]=x
 return out
smap=flatten(generate_upload_data(core)); refpat=re.compile(r'\[%key:([^%]+)%\]')
def resolve(key,seen=()):
 raw=smap.get(key,'')
 if key in seen:return raw
 return refpat.sub(lambda m:resolve(m.group(1),(*seen,key)),raw)
units=[];source_issues=[]
for row in rows:
 if row['key'] in alias_map:continue
 en=row['source_lokalise'];sv=changes.get(row['key'],{}).get('after',row['swedish']);
 if row['key'] not in smap or en not in (smap[row['key']],resolve(row['key'])):
  source_issues.append({'key':row['key'],'lokalise_en':en,'core_source':smap.get(row['key'])});continue
 units.append({'key':row['key'],'key_id':row['key_id'],'translation_id':row['swedish_translation_id'],'en':en,'sv':sv,'status':'saved-and-read-back' if row['key'] in changes and changes[row['key']]['text_changed'] else 'reviewed-no-change','review-history':'2026-12-02 batch 0362: current Core source/context and live Lokalise value reviewed; placeholders checked.'})
for ok,o in owner_map.items():
 en=o['en'];sv=o['sv']
 if ok not in smap or en not in (smap[ok],resolve(ok)):
  source_issues.append({'key':ok,'lokalise_en':en,'core_source':smap.get(ok),'kind':'reference-owner'});continue
 units.append({'key':ok,'key_id':o['key_id'],'translation_id':o['sv_translation_id'],'en':en,'sv':sv,'status':'reference-owner-verified','review-history':'2026-12-02 batch 0362: live Core reference target; English and Swedish values checked against current Lokalise owner.'})
by={}
for x in units:by[x['key']]=x
units=list(by.values())
assert not source_issues,source_issues
assert len(units)==len(by)
# Compare with TM before updating and document all stale/missing rows.
tmx=Path('/home/yeager/Dokument/ChatGPT/l10n/.translations-main-20261201/Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx')
existing={}
for tu in ET.parse(tmx).getroot().iter('tu'):
 props={x.get('type'):x.text or '' for x in tu.findall('prop')};k=props.get('core-source-key') or props.get('source-key') or props.get('lokalise-key')
 if not k:continue
 en=''.join(s.text or '' for t in tu.findall('tuv') if t.get('{http://www.w3.org/XML/1998/namespace}lang')=='en' for s in t.findall('seg'))
 sv=''.join(s.text or '' for t in tu.findall('tuv') if t.get('{http://www.w3.org/XML/1998/namespace}lang')=='sv' for s in t.findall('seg'))
 existing.setdefault(k,[]).append({'en':en,'sv':sv,'tuid':tu.get('tuid')})
for u in units:
 vals=existing.get(u['key'],[])
 u['tm_before']=vals
 u['tm_action']='add' if not vals else ('replace-stale' if any(x['en']!=u['en'] or x['sv']!=u['sv'] for x in vals) else 'refresh-provenance')
manifest={'source_revision':live['source_revision'],'verified_date':'2026-12-02','count':len(units),'units':units}
(D/'tmx-import-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
qa={'batch':'0362','candidate_count':len(candidate['keys']),'reviewed_rows':len(entries),'unique_full_keys':len({x['full_key'] for x in entries}),'localized_keys':sum(x['key_present_in_lokalise'] for x in entries),'missing_localized_aliases':sum(not x['key_present_in_lokalise'] for x in entries),'reference_aliases_checked':len(alias_map)+1,'reference_alias_owner_mismatches_after_save':sum(not x['swedish_matches'] for x in refs['aliases']),'text_changes_saved':sum(x['text_changed'] for x in changes.values()),'saved_readback_confirmed':sum(x['status']=='saved-and-read-back' for x in changes.values()),'review_status_flag_update':'denied with 403 No permission to update translation status','plural_rows':sum(x['plural'] for x in entries),'placeholder_mismatches':sum(not x['placeholders_match'] for x in entries),'source_revision':live['source_revision'],'tmx_direct_and_owner_units':len(units),'tmx_add':sum(x['tm_action']=='add' for x in units),'tmx_stale_replacements':sum(x['tm_action']=='replace-stale' for x in units),'tmx_refresh':sum(x['tm_action']=='refresh-provenance' for x in units),'tool_flags':{'svlang_natural_assessed':15,'hunspell_dictionary_added':'aktivitetslås + checked inflections'},'open_uncertainties':['component::local_calendar::config::step::user::data::import — source label “Starting Data” is unclear; “Startalternativ” chosen from UI options.','component::mqtt::services::publish::fields::message_expiry_interval::description — Lokalise Unverified flag could not be cleared because status update is denied.','Lokalise review status could not be set for reviewed strings: 403 No permission to update translation status.']}
(D/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
counts=Counter(x['decision'] for x in entries)
lines=['# Home Assistant Core – granskningsomgång 0362','',f"Datum: 2026-12-02. Core-revision: `{live['source_revision']}`. Omfattning: 120 nycklar.",'',
'Alla 120 nycklar har granskats mot aktuell Core-källa. 119 har Lokalise-post och en Core-referensnyckel saknas där; dess ägare hämtades live och användes som referensmål. 62 befintliga referenser kontrollerades mot ägarposter. Ändringar sparades med API och lästes tillbaka. Referensalias ingår inte som egna TMX-poster.','',
'## Resultat','',f"- {counts['reviewed-no-change']} direkta texter behölls efter radgranskning.",f"- {counts['saved-and-read-back']} direkta översättningar ändrades och sparades.",f"- {counts['reference-live-owner-verified']} referensnycklar verifierades mot ägare; en av dem saknar separat Lokalise-post.",f"- {sum(x['text_changed'] for x in changes.values())} översättningar ändrades totalt, inklusive två referensalias som synkroniserades med sina ägare.",
'- Lokalise API tillåter inte att granskningsflaggan ändras med denna token: `403 No permission to update translation status`. Själva översättningstexterna är sparade/readback-verifierade; granskningsstatusen dokumenteras separat.','',
'### Verktyg och QA','',
'- svlang: 15 ändrade måltexter granskade separat med `natural`; 14 fick 10/10 och Backup Gateway-raden 9,2/10 med felaktig anglicismvarning på produktnamnet.','- Hunspell-sv: flaggade platshållare/egennamn och `Aktivitetslås`; tillagt `aktivitetslås` med kontrollerade böjningar i båda ordlistorna.','- Terminologi: `brytare`, `zon`, `grind` och OneWire-aktivitetsspärr kontrollerades mot termbank och HA-dokumentation.','- Alla 120 rader kontrollerade för platshållare; ingen pluralpost. 62 aliasvärden jämfördes mot sina ägare.','- swedish-tm: 57 direkta nycklar och aktuella referensägare jämfördes med kanonisk TMX före uppdatering; exakta add/replace/refresh-resultat finns i manifestet.','',
'## Öppna punkter','',
'- `component::local_calendar::config::step::user::data::import`: engelska källan “Starting Data” är oklar. UI:t erbjuder tom kalender eller iCalendar-import; “Startalternativ” valdes. Följ upp om HA-källtexten rättas.','- `component::mqtt::services::publish::fields::message_expiry_interval::description`: översättningen är granskad men är fortsatt markerad Unverified i Lokalise; flaggan kunde inte ändras med aktuell API-behörighet.','- Granskningsflaggan kunde inte sättas för batchens strängar av samma behörighetsskäl.','',
'## Radgranskning','', '| Fullständig nyckel | Core-källa / upplöst referens | Befintlig text | Godkänd text | Bedömning / kommentar |','|---|---|---|---|---|']
for e in entries:
 src=e['source_core']
 if e['reference_owner_key']:src+=f" → `{e['reference_owner_key']}`: {e['source_resolved']}"
 before='(ingen separat Lokalise-post)' if e['lokalise_swedish_before'] is None else e['lokalise_swedish_before']
 comment=e['decision']+(': '+e['rationale'] if e['rationale'] else '')
 lines.append('| `'+e['full_key']+'` | '+src.replace('|','\\|')+' | '+before.replace('|','\\|')+' | '+e['proposed_swedish'].replace('|','\\|')+' | '+comment+' |')
(D/'report.md').write_text('\n'.join(lines)+'\n')
print('report rows',len(entries),'decisions',dict(counts),'TM units',len(units),'actions',dict(Counter(x['tm_action'] for x in units)))
