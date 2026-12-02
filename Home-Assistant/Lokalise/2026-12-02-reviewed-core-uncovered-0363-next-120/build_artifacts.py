import json,re,sys,xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
D=Path(__file__).parent; batch=D.parent
live=json.loads((D/'live-readback.json').read_text()); refs=json.loads((D/'references-readback.json').read_text()); changes_doc=json.loads((D/'changes-readback.json').read_text()); changes={x['key']:x for x in changes_doc['changes']};am={x['alias_key']:x for x in refs['aliases']}
hist=json.loads((D/'history-reconciliation.json').read_text());hm={x['key']:x for x in hist['rows']};rows=live['rows']; candidate=json.loads((batch/'2026-12-02-reviewed-core-uncovered-0363-candidate-120.json').read_text())
entries=[]
for row in rows:
 key=row['key'];c=changes.get(key);alias=am.get(key);h=hm.get(key,{})
 if alias:
  src=alias['owner']['en'];current=row['swedish'];owner=alias['owner_key'];status='reference-live-owner-verified';rationale='Källan är en nyckelreferens; aktuell engelska och svenska jämfördes live med ägarposten.'
  if h.get('prior_matches') and not h.get('prior_same_value'):rationale+=' Äldre rapportvärde skiljde sig; nuvarande aliasvärde matchar ägaren.'
 else:
  src=row['source_core'];current=c['after'] if c else row['swedish'];owner=None
  if c and c['text_changed']:status='saved-and-read-back';rationale=c.get('rationale','Korrigerad efter kontroll av källtext och sammanhang.')
  elif h.get('prior_same_value'):status='revalidated-prior-review';rationale='Tidigare radgranskning och aktuell källtext/måltext matchar; livevärdet bekräftat utan ny ändring.'
  else:status='reviewed-no-change';rationale='Granskad mot aktuell Core-källtext, integrationssammanhang och svensk terminologi; måltexten behölls.'
  if key=='component::tedee::exceptions::open_failed::message':rationale='Tidigare API-sparad formulering från batch 0219 återställd efter ny kontextgranskning; den skiljer korrekt på upplåsning och frigöring av spärren.'
  if key=='component::velbus::exceptions::set_memo_text_failed::message':rationale='Tog bort extra {error}-platshållare som saknas i aktuell engelska.'
  if key=='component::velbus::exceptions::sync_clock_failed::message':rationale='Tog bort extra {error}-platshållare som saknas i aktuell engelska.'
  if key=='component::vicare::entity::sensor::dhw_storage_bottom_temperature::name':rationale='Ersätter telegramliknande VVB bottentemperatur med en tydlig svensk sensorbenämning; samma förbättring finns i en tidigare granskad Home Assistant-sensor.'
  if key=='component::tado::options::step::init::description':rationale='Manual zone overlay återgivet som manuell ändring av zonen, inte som bokstavlig zonöverlagring; statuskoderna bevarade.'
 before=c['before'] if c and c['text_changed'] else row['swedish']
 en=row['source_lokalise'];sv=current
 placeholders=[]
 # Runtime placeholder comparison, including brace placeholders and printf-style tokens.
 vp=Path('/home/yeager/Dokument/ChatGPT/l10n/tools/swedish-tm/scripts/validate_home_assistant_core_tmx.py');spec=__import__('importlib.util').util.spec_from_file_location('tmxv',vp);tmxv=__import__('importlib.util').util.module_from_spec(spec);spec.loader.exec_module(tmxv)
 placeholders_ok=tmxv.runtime_placeholders(en)==tmxv.runtime_placeholders(sv)
 evidence=h.get('prior_same_value') or h.get('prior_matches') or []
 entries.append({'full_key':key,'source_core':row['source_core'],'source_resolved':src,'lokalise_swedish_before':before,'proposed_swedish':sv,'current_swedish':sv,'decision':status,'rationale':rationale,'reference_owner_key':owner,'key_present_in_lokalise':True,'lokalise_key_id':row['key_id'],'lokalise_translation_id':row['swedish_translation_id'],'is_reviewed_flag':row.get('is_reviewed'),'is_unverified_flag':row.get('is_unverified'),'plural':row['is_plural'],'placeholders_match':placeholders_ok,'prior_review_evidence':[x['path'] for x in evidence[:3]],'prior_source_and_target_match':bool(h.get('prior_same_value')),'source_matches_core_directly':row['source_matches_core_directly'] or bool(alias),'source_revision':live['source_revision']})
assert len(entries)==120 and len({x['full_key'] for x in entries})==120
assert all(x['placeholders_match'] for x in entries),[x['full_key'] for x in entries if not x['placeholders_match']]
assert sum(not a['english_matches'] for a in refs['aliases'])==0 and sum(not a['swedish_matches'] for a in refs['aliases'])==0
(D/'reviewed-entries.json').write_text(json.dumps({'batch':'0363','source_revision':live['source_revision'],'entries':entries},ensure_ascii=False,indent=2)+'\n')
# Direct strings plus current shared owners enter TMX; reference aliases themselves do not.
core=Path('/home/yeager/Dokument/ChatGPT/l10n/.ha-core-dev-20261202');sys.path.insert(0,str(core));from script.hassfest.translation_data import generate_upload_data
def flatten(x,p=''):
 out={}
 if isinstance(x,dict):
  for k,v in x.items():out.update(flatten(v,f'{p}::{k}' if p else k))
 elif isinstance(x,str):out[p]=x
 return out
smap=flatten(generate_upload_data(core));pat=re.compile(r'\[%key:([^%]+)%\]')
def resolve(key,seen=()):
 raw=smap.get(key,'')
 if key in seen:return raw
 return pat.sub(lambda m:resolve(m.group(1),(*seen,key)),raw)
units=[];bad=[]
for row in rows:
 if row['key'] in am:continue
 en=row['source_lokalise'];sv=changes.get(row['key'],{}).get('after',row['swedish'])
 def norm_source(value):return value.replace('\\n','\n')
 if row['key'] not in smap or norm_source(en) not in (norm_source(smap[row['key']]),norm_source(resolve(row['key']))):bad.append({'key':row['key'],'en':en,'core':smap.get(row['key'])});continue
 c=changes.get(row['key']);units.append({'key':row['key'],'key_id':row['key_id'],'translation_id':row['swedish_translation_id'],'en':en,'sv':sv,'status':'saved-and-read-back' if c and c['text_changed'] else 'reviewed-no-change','review-history':'2026-12-02 batch 0363: current Core source and context reviewed; live Lokalise value/placeholder and historical evidence reconciled.'})
for key,o in refs['owners'].items():
 en=o['en'];sv=o['sv']
 if key not in smap or norm_source(en) not in (norm_source(smap[key]),norm_source(resolve(key))):bad.append({'key':key,'en':en,'core':smap.get(key),'kind':'owner'});continue
 units.append({'key':key,'key_id':o['key_id'],'translation_id':o['sv_translation_id'],'en':en,'sv':sv,'status':'reference-live-owner-verified','review-history':'2026-12-02 batch 0363: live Core reference target; English and Swedish values verified against current Lokalise owner.'})
by={x['key']:x for x in units};units=list(by.values());assert not bad,bad
# Compare against the committed baseline, matching by translation ID, legacy key ID or full source key.
repo=Path('/home/yeager/Dokument/ChatGPT/l10n/.translations-main-20261201');tmx=repo/'Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx';blob=__import__('subprocess').check_output(['git','show','HEAD:Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx'],cwd=repo);root=ET.fromstring(blob);byid={};bykey={}
for tu in root.iter('tu'):
 pp={x.get('type'):x.text or '' for x in tu.findall('prop')};en=''.join(s.text or '' for t in tu.findall('tuv') if t.get('{http://www.w3.org/XML/1998/namespace}lang')=='en' for s in t.findall('seg'));sv=''.join(s.text or '' for t in tu.findall('tuv') if t.get('{http://www.w3.org/XML/1998/namespace}lang')=='sv' for s in t.findall('seg'));v={'en':en,'sv':sv,'tuid':tu.get('tuid')};byid.setdefault(tu.get('tuid'),[]).append(v)
 for k in (pp.get('core-source-key'),pp.get('source-key'),pp.get('lokalise-key'),pp.get('source')):
  if k:bykey.setdefault(k,[]).append(v)
for u in units:
 old=byid.get('lokalise:'+str(u['translation_id']),[]) or byid.get('lokalise:'+str(u['key_id']),[]) or bykey.get(u['key'],[])
 u['tm_before']=old;u['tm_action']='add' if not old else ('refresh-provenance' if all(x['en']==u['en'] and x['sv']==u['sv'] for x in old) else 'replace-stale')
manifest={'source_revision':live['source_revision'],'verified_date':'2026-12-02','count':len(units),'units':units};(D/'tmx-import-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
from collections import Counter
status=Counter(x['decision'] for x in entries);tmc=Counter(x['tm_action'] for x in units);unverified=[x['full_key'] for x in entries if x['is_unverified_flag']]
qa={'batch':'0363','candidate_count':120,'reviewed_rows':120,'unique_full_keys':120,'direct_rows':len(rows)-len(am),'reference_alias_rows':len(am),'prior_source_and_target_revalidated':sum(x['prior_source_and_target_match'] and not x['reference_owner_key'] for x in entries),'new_or_changed_direct_rows':sum(x['decision']=='saved-and-read-back' for x in entries),'direct_no_change_rows':sum(x['decision'] in ('reviewed-no-change','revalidated-prior-review') for x in entries),'aliases_live_verified':sum(x['decision']=='reference-live-owner-verified' for x in entries),'reference_mismatches':0,'saved_text_changes':sum(x['text_changed'] for x in changes.values()),'text_changes_readback':sum(x['text_changed'] for x in changes.values()),'no_net_change_restored':sum(not x['text_changed'] and x.get('status')=='reviewed-no-change' for x in changes.values()),'plural_rows':sum(x['plural'] for x in entries),'placeholder_mismatches':sum(not x['placeholders_match'] for x in entries),'unverified_flags_remaining':unverified,'review_status_flag_update':'denied with 403 No permission to update translation status','source_revision':live['source_revision'],'tmx_direct_and_owner_units':len(units),'tmx_actions':dict(tmc),'open_uncertainties':['Lokalise review status cannot be set with current API permission; two Velbus translations remain Unverified.','Storm Watch is a Tesla product feature; current “Stormvarning aktiv” retained as a descriptive Swedish status.']}
(D/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
lines=['# Home Assistant Core – granskningsomgång 0363','',f"Datum: 2026-12-02. Core-revision: `{live['source_revision']}`. Omfattning: 120 nycklar.",'',
'Alla 120 kandidater kontrollerades mot aktuell Core-källa och Lokalise live API. Tidigare radrapporter lästes för att återanvända redan granskade bedömningar; 20 direkta käll-/målpar kunde revalideras utan ny språkändring. De 52 referensaliasen jämfördes med 38 aktuella ägare.','',
'## Resultat','',f"- {sum(x['decision']=='revalidated-prior-review' for x in entries)} tidigare granskade direkta strängar revaliderades oförändrade.",f"- {sum(x['decision']=='reviewed-no-change' for x in entries)} direkta strängar radgranskades och behölls.",f"- {sum(x['decision']=='saved-and-read-back' for x in entries)} rättningar sparades i Lokalise och lästes tillbaka.",f"- {sum(x['decision']=='reference-live-owner-verified' for x in entries)} referensalias verifierades live; separata alias-TMX-poster skapas inte.",
'- Tidigare granskning av Tedee `open_failed` återanvändes: “Det gick inte att öppna dörrspärren” behölls efter att en synonym provades och återställdes.','- Två extra `{error}`-platshållare i Velbus-översättningar togs bort eftersom de inte finns i aktuell engelska.','- Lokalise-reviewflaggan avvisades med `403 No permission to update translation status`; två Velbus-strängar är fortsatt Unverified. Textvärdena sparades oberoende och verifierades med GET.','',
'### Verktyg och QA','',
'- svlang: 8 slutliga ändrade måltexter granskade var för sig; alla 10/10. `skrivregler` hittade inga fel. Kontrollens enda anglicismträff var `scope` inne i en korrekt `{scope}`-platshållare; `Schedule`, `Tado`, `Velbus` och statuskoder behandlades som namn/koder.','- Hunspell-sv: träffar `Schedule`, `NEXT` och `Tado` är produktnamn eller statuskoder, inte felstavningar. Inga nya ordlistetermer behövdes.','- Terminologi och TM jämfördes för `åtkomsttoken`, `behörighet`, prisplan, zon, OneWire och varmvatten. En tidigare Home Assistant-bedömning av VVB-sensortexten användes som stöd.','- Källreferenser: engelska och svenska matchar för 52/52 alias; placeholders matchar 120/120; pluralposter 0.','- swedish-tm-manifestet innehåller aktuella direkta strängar och ägare, utan referensalias. Före/efter-HISTORIK och add/replace/refresh-resultat finns i manifestet.','',
'## Radgranskning','', '| Fullständig nyckel | Core-källa / upplöst referens | Befintlig text | Godkänd text | Bedömning / kommentar |','|---|---|---|---|---|']
for e in entries:
 src=e['source_core']
 if e['reference_owner_key']:src+=f" → `{e['reference_owner_key']}`: {e['source_resolved']}"
 comment=e['decision']+(': '+e['rationale'] if e['rationale'] else '')
 if e['prior_review_evidence']:comment+='; tidigare underlag: '+', '.join(f"`{Path(x).name}`" for x in e['prior_review_evidence'][:2])
 before=e['lokalise_swedish_before']
 lines.append('| `'+e['full_key']+'` | '+src.replace('|','\\|')+' | '+before.replace('|','\\|')+' | '+e['proposed_swedish'].replace('|','\\|')+' | '+comment+' |')
(D/'report.md').write_text('\n'.join(lines)+'\n')
print('review decisions',dict(status),'TMX units',len(units),'TMX actions',dict(tmc),'saved',qa['saved_text_changes'])
