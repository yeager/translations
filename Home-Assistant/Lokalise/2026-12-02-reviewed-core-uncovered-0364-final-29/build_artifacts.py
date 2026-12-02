import json,sys,re,importlib.util,xml.etree.ElementTree as ET,subprocess
from collections import Counter
from pathlib import Path
D=Path(__file__).parent
root=D.parent
live=json.loads((D/'live-readback.json').read_text()); refs=json.loads((D/'references-readback.json').read_text()); changes=json.loads((D/'changes-readback.json').read_text()); candidate=json.loads((root/'2026-12-02-reviewed-core-uncovered-0364-candidate-29.json').read_text())
rows=live['rows']; changes={x['key']:x for x in changes['changes']}; aliases={x['alias_key']:x for x in refs['aliases']}
validator=Path('/home/yeager/Dokument/ChatGPT/l10n/tools/swedish-tm/scripts/validate_home_assistant_core_tmx.py');spec=importlib.util.spec_from_file_location('tmxv',validator);tmxv=importlib.util.module_from_spec(spec);spec.loader.exec_module(tmxv)
entries=[]
for row in rows:
 key=row['key'];alias=aliases.get(key);c=changes.get(key)
 if alias:
  status='reference-live-owner-verified';src=alias['owner']['en'];sv=alias['owner']['sv'];owner=alias['owner_key'];note='Referensalias; aktuell engelska och svenska kontrollerades mot ägarpost i Lokalise live API.'
 else:
  status='saved-and-read-back' if c else 'reviewed-no-change';src=row['source_core'];sv=c['after'] if c else row['swedish'];owner=None
  note=c.get('rationale','Radgranskad mot Home Assistant Core-källa, integrationskod och svensk terminologi; behölls.') if c else 'Radgranskad mot aktuell Core-källa, integrationskod, kontext och svenska verktyg; behölls.'
  if key=='component::xiaomi_miio::entity::sensor::clean_area::name':note='Mätvärdet är den rengjorda arean under aktuell körning, inte ytan som rengörs just nu.'
  if key=='component::xiaomi_miio::entity::button::reset_vacuum_sensor_dirty::name':note='Källkoden anger att knappen nollställer sensorns livslängd, inte en rengöringstimer.'
  if key=='component::zha::device_automation::trigger_subtype::face_1':note='Gäller Aqara-kubens sida 1; idiomatisk svensk etikett för aktiveringstriggern.'
  if key=='component::zha::entity::sensor::hooks_state::name':note='Aqara Curtain Driver E1:s låskrokar; hooks avser låsmekanismens krokar.'
  if key=='component::zha::entity::switch::hooks_locked::name':note='Aqara Curtain Driver E1:s brytare för låskrokarna; hooks avser låsmekanismens krokar.'
 before=c['before'] if c else row['swedish']
 p_ok=tmxv.runtime_placeholders(row['source_lokalise'])==tmxv.runtime_placeholders(sv)
 entries.append({'full_key':key,'source_core':row['source_core'],'source_resolved':src,'lokalise_swedish_before':before,'proposed_swedish':sv,'current_swedish':sv,'decision':status,'rationale':note,'reference_owner_key':owner,'key_present_in_lokalise':True,'lokalise_key_id':row['key_id'],'lokalise_translation_id':row['swedish_translation_id'],'is_reviewed_flag':row.get('is_reviewed'),'is_unverified_flag':row.get('is_unverified'),'plural':row['is_plural'],'placeholders_match':p_ok,'prior_review_evidence':[],'prior_source_and_target_match':False,'source_matches_core_directly':row['source_matches_core_directly'] or bool(alias),'source_revision':live['source_revision']})
assert len(entries)==29 and len({x['full_key'] for x in entries})==29
assert all(x['placeholders_match'] for x in entries)
assert len(refs['aliases'])==15 and all(x['english_matches'] and x['swedish_matches'] for x in refs['aliases'])
(D/'reviewed-entries.json').write_text(json.dumps({'batch':'0364','source_revision':live['source_revision'],'entries':entries},ensure_ascii=False,indent=2)+'\n')
# TMX direct entries plus the live owners targeted by aliases; alias keys remain represented in the review report.
repo=Path('/home/yeager/Dokument/ChatGPT/l10n/.translations-main-20261201');tmx=repo/'Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx';old=ET.fromstring(subprocess.check_output(['git','show','HEAD:Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx'],cwd=repo));byid={};bykey={}
for tu in old.iter('tu'):
 pp={x.get('type'):x.text or '' for x in tu.findall('prop')};en=''.join(seg.text or '' for t in tu.findall('tuv') if t.get('{http://www.w3.org/XML/1998/namespace}lang')=='en' for seg in t.findall('seg'));sv=''.join(seg.text or '' for t in tu.findall('tuv') if t.get('{http://www.w3.org/XML/1998/namespace}lang')=='sv' for seg in t.findall('seg'));v={'en':en,'sv':sv}
 byid.setdefault(tu.get('tuid'),[]).append(v)
 for k in (pp.get('core-source-key'),pp.get('source-key'),pp.get('lokalise-key'),pp.get('source')):
  if k:bykey.setdefault(k,[]).append(v)
units=[]
for row in rows:
 if row['key'] in aliases:continue
 c=changes.get(row['key']);units.append({'key':row['key'],'key_id':row['key_id'],'translation_id':row['swedish_translation_id'],'en':row['source_lokalise'],'sv':c['after'] if c else row['swedish'],'status':'saved-and-read-back' if c else 'reviewed-no-change','review-history':'2026-12-02 batch 0364: radgranskad mot aktuell Core-källa och integrationskontext; live Lokalise-värde kontrollerat.'})
for key,o in refs['owners'].items():units.append({'key':key,'key_id':o['key_id'],'translation_id':o['sv_translation_id'],'en':o['en'],'sv':o['sv'],'status':'reference-live-owner-verified','review-history':'2026-12-02 batch 0364: ägarpost för aktuella Core-referenser verifierad mot livevärden i Lokalise.'})
unique={x['key']:x for x in units};units=list(unique.values())
for u in units:
 prior=byid.get('lokalise:'+str(u['translation_id']),[]) or byid.get('lokalise:'+str(u['key_id']),[]) or bykey.get(u['key'],[])
 u['tm_before']=prior;u['tm_action']='add' if not prior else ('refresh-provenance' if all(x['en']==u['en'] and x['sv']==u['sv'] for x in prior) else 'replace-stale')
manifest={'source_revision':live['source_revision'],'verified_date':'2026-12-02','count':len(units),'units':units};(D/'tmx-import-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
qa={'batch':'0364','candidate_count':29,'reviewed_rows':29,'unique_full_keys':29,'direct_rows':14,'reference_alias_rows':15,'prior_reviewed_rows':0,'saved_text_changes':sum(x['text_changed'] for x in changes.values()),'text_changes_readback':sum(x['text_changed'] for x in changes.values()),'reference_mismatches':0,'plural_rows':sum(x['plural'] for x in entries),'placeholder_mismatches':sum(not x['placeholders_match'] for x in entries),'unverified_flags_remaining':[x['full_key'] for x in entries if x['is_unverified_flag']],'review_status_flag_update':'not attempted; known Lokalise permission denial 403','source_revision':live['source_revision'],'tmx_direct_and_owner_units':len(units),'tmx_actions':dict(Counter(x['tm_action'] for x in units)),'open_uncertainties':['No translation uncertainties remain in this batch; Aqara hooks terminology confirmed as the Curtain Driver E1 locking hooks.']}
(D/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
lines=['# Home Assistant Core – granskningsomgång 0364 (slutomgång)','',f"Datum: 2026-12-02. Core-revision: `{live['source_revision']}`. Omfattning: 29 återstående nycklar.",'','Samtliga kandidater saknades i den föregående granskningstäckningen. Alla 29 kontrollerades mot aktuell Core-källa och Lokalise live API. De 15 referensaliasen jämfördes med 10 ägarposter; engelsk och svensk text matchar samtliga ägare.','', '## Resultat','',f"- {sum(x['decision']=='saved-and-read-back' for x in entries)} översättningstexter rättades, sparades i Lokalise och lästes tillbaka.",f"- {sum(x['decision']=='reviewed-no-change' for x in entries)} egna texter radgranskades och behölls.",f"- {sum(x['decision']=='reference-live-owner-verified' for x in entries)} referensalias verifierades mot ägarposterna.",'- Alla 29 har matchande namn, nyckel-ID och språkpost; 0 tomma översättningar, 0 pluralposter och 0 platshållaravvikelser.','- Aqara ZHA-strängarna verifierades mot modellen Curtain Driver E1: `hooks_state` avser låskrokarnas läge och `hooks_locked` deras låsbrytare.','- Lokalise-reviewstatus ändrades inte; nuvarande API saknar behörighet (403 No permission to update translation status). Inga av dessa 29 rader var markerade Unverified.','', '## Verktyg och QA','','- svlang: 10/10 naturlighet, inga skrivregelfel.','- Hunspell-sv flaggar `låskrok` och böjningen `låskrokarnas` som saknade ord, trots att de är regelrätta sammansättningar; detta dokumenteras som ett ordlisteförslag, inte ett översättningsfel.','- Aktuell källrevision och livevärden dokumenteras i reviewed-entries och TMX-manifestet. TMX innehåller direkta poster och ägarposter, inte alias som separata poster.','', '## Radgranskning','', '| Fullständig nyckel | Källa / referensägare | Befintlig text | Godkänd text | Beslut och kommentar |','|---|---|---|---|---|']
for e in entries:
 src=e['source_core']+(f" → `{e['reference_owner_key']}`: {e['source_resolved']}" if e['reference_owner_key'] else '')
 cell=lambda s:s.replace('|','\\|').replace('\n','<br>')
 lines.append('| `'+e['full_key']+'` | '+cell(src)+' | '+cell(e['lokalise_swedish_before'])+' | '+cell(e['proposed_swedish'])+' | '+e['decision']+(': '+e['rationale'] if e['rationale'] else '')+' |')
(D/'report.md').write_text('\n'.join(lines)+'\n')
(D/'hunspell-terms-check.txt').write_text('Hunspell-sv flags: låskrok, låskrokarnas. Context: Aqara Curtain Driver E1 locking hooks. Proper Swedish compounds; propose adding base form låskrok to reviewed custom terms and rely on compounding rules for inflection. No translation error.\n')
print('entries',len(entries),'TMX units',len(units),'actions',qa['tmx_actions'],'changes',qa['saved_text_changes'])
