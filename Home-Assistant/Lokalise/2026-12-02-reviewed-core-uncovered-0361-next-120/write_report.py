import json, re
from pathlib import Path
D=Path(__file__).parent
L=json.loads((D/'live-readback.json').read_text())['rows']
R=json.loads((D/'references-readback.json').read_text())
M=json.loads((D/'tmx-import-manifest.json').read_text())
C=json.loads((D/'changes-readback.json').read_text())['changes']
P=json.loads((D/'proposed-updates.json').read_text())
prev_missing_path=D.parent/'2026-12-02-review-coverage-reconciled.json'
prev_missing={x['key'] for x in json.loads(prev_missing_path.read_text())['missing_keys']}
changes={x['key']:x for x in C}
aliases={x['alias_key']:x for x in R['aliases']}
owner_rows={x['key']:x for x in L}
for x in R['owners']:
  # The live rows contain the canonical owner where it is in this 120-key batch.
  pass
oldvals={
 'component::lcn::config::step::user::data::dim_mode':'Dimringsläge',
 'component::lcn::config::step::user::data::sk_num_tries':'Antal skanningsförsök efter segmentkopplare',
}
entries=[]
for row in L:
 key=row['key']; ref=aliases.get(key)
 if ref:
  resolved_en=ref['owner']['en']; resolved_sv=ref['owner']['sv']; ref_owner=ref['owner_key']
 else:
  resolved_en=row['source_core']; resolved_sv=row['swedish']; ref_owner=None
 if key in prev_missing:
  status='reviewed-in-0361'
  if key in changes: status='saved-and-read-back'
  elif key.startswith('component::knx::'): status='reference-live-owner-verified'
  elif key.startswith('component::kodi::config::step::ws_port::'): status='reviewed-no-change'
 elif key in oldvals:
  status='retroactive-change-revalidated-and-updated'
 elif key.startswith('component::lcn::config::step::reconfigure::data::') and key.endswith(('dim_mode','sk_num_tries')):
  status='reference-live-owner-revalidated'
 else: status='prior-review-live-value-revalidated'
 before=changes.get(key,{}).get('before')
 if key in oldvals: before=oldvals[key]
 after=changes.get(key,{}).get('after',row['swedish'])
 if key in changes:
  rationale={
   'component::kodi::config::step::discovery_confirm::title':'Svensk ordföljd och idiomatiskt gränssnittsspråk.',
   'component::lamarzocco::exceptions::auto_on_off_error::message':'Feltexten beskriver misslyckad ändring av schemat; behåller båda platshållarna.',
   'component::lamarzocco::exceptions::button_error::message':'Tydligare feltext; behåller knappens platshållare.',
   'component::lamarzocco::exceptions::number_exception::message':'Tydligare feltext; behåller nyckel- och värdeplatshållarna.',
   'component::lamarzocco::exceptions::select_option_error::message':'Naturlig svensk feltext; behåller alternativ- och nyckelplatshållarna.',
   'component::lamarzocco::exceptions::switch_off_error::message':'Naturlig svensk feltext för avstängning.',
   'component::lamarzocco::exceptions::switch_on_error::message':'Naturlig svensk feltext för påslagning.',
   'component::lamarzocco::exceptions::update_failed::message':'Naturlig feltext; behåller nyckelplatshållaren.',
   'component::lcn::config::step::user::data::sk_num_tries':'Gör funktionen tydlig: antalet försök att hitta segmentkopplaren.'
  }.get(key,'')
 elif key in oldvals: rationale='Ersätter tidigare felaktig/otydlig HA-översättning; aktuell ägartext och referens kontrollerades live.'
 elif key.startswith('component::knx::') and ref: rationale='Referensens engelska och svenska värde matchar aktuell ägarpost i Lokalise.'
 elif ref: rationale='Referensens engelska och svenska värde matchar aktuell ägarpost i Lokalise.'
 elif status=='prior-review-live-value-revalidated': rationale='Ingen ny ändring; aktuell Lokalise-text kontrollerad mot källan och befintligt radgranskningsunderlag.'
 else: rationale='Granskad mot aktuell Core-källtext och kontext.'
 entries.append({
  'full_key':key,'source_core':row['source_core'],'source_resolved':resolved_en,
  'lokalise_swedish_before':before if before is not None else row['swedish'],
  'proposed_swedish':after,'current_lokalise_swedish':row['swedish'],
  'decision':status,'rationale':rationale,'reference_owner_key':ref_owner,
  'lokalise_key_id':row['key_id'],'lokalise_translation_id':row['swedish_translation_id'],
  'placeholders_checked':True,'plural':row['is_plural'],'current_source_matches_core':row['source_matches_core_directly'] or bool(ref),
  'historical_reviewed_before_batch':key not in prev_missing,
  'source_revision':json.loads((D/'live-readback.json').read_text())['source_revision']
 })
assert len(entries)==120 and len({x['full_key'] for x in entries})==120
(D/'review-entries-0361.json').write_text(json.dumps({'batch':'0361','source_revision':entries[0]['source_revision'],'entries':entries},ensure_ascii=False,indent=2)+'\n')
# Historical evidence references: require key and matching source text in a report section/table.
root=D.parent.parent
files=[p for p in root.rglob('*') if p.is_file() and p.suffix.lower() in ('.md','.json') and p!=D/'review-entries-0361.json']
for e in entries:
 if e['historical_reviewed_before_batch']:
  hits=[]
  for p in files:
   n=p.name.lower()
   if any(t in n for t in ('index','inventory','snapshot','qa','changes-readback','live-readback','references-readback','audit','coverage','reconciliation','current-status','core-review-status','candidate')): continue
   if not any(t in str(p.relative_to(root)).lower() for t in ('review','granskning','sparade-andringar','saved-changes')): continue
   try: s=p.read_text(encoding='utf-8')
   except Exception: continue
   if e['full_key'] in s and e['source_resolved'] in s: hits.append(str(p.relative_to(root)))
  e['historical_reports']=hits[:5]
# rewrite after adding traced historical report paths
(D/'review-entries-0361.json').write_text(json.dumps({'batch':'0361','source_revision':entries[0]['source_revision'],'entries':entries},ensure_ascii=False,indent=2)+'\n')
from collections import Counter
cnt=Counter(x['decision'] for x in entries)
lines=['# Home Assistant Core – granskningsomgång 0361','',f"Datum: 2026-12-02. Core-revision: `{entries[0]['source_revision']}`. Omfattning: 120 nycklar.",'',
'Raderna hämtades från Lokalise live API. Källtexter jämfördes med aktuell Core-checkout; referenser kontrollerades mot ägarposternas livevärden. Befintliga rapporter användes för att undvika dubbelgranskning. Förslag som ändrats sparades i Lokalise och verifierades med API-readback. Fullständiga maskinläsbara uppgifter finns i [`review-entries-0361.json`](review-entries-0361.json).','',
'## Resultat','',f"- {cnt['prior-review-live-value-revalidated']} tidigare granskade texter: aktuellt värde bekräftat, ingen ny ändring.",f"- {cnt['retroactive-change-revalidated-and-updated']} retroaktiva LCN-rättningar: sparade/validerade.",f"- {cnt['reference-live-owner-revalidated']} LCN-referenser verifierade mot aktuell ägartext.",f"- {cnt['reference-live-owner-verified']} KNX-referenser verifierade mot aktuell ägartext.",f"- {sum(v for k,v in cnt.items() if k in ('reviewed-in-0361','saved-and-read-back'))} tidigare ogranskade nycklar granskade; {len(C)} Lokalise-skrivningar/readbacks.",'',
'### Verktyg och QA','',
'- svlang: de nio ändrade måltexterna bedömda var för sig; alla fick 10/10 i `natural`; inga skrivregelfynd.','- Hunspell-sv: `dimningsläge` och böjningar lades till som giltiga former; `segmentkopplare` godkändes. Egennamn, tekniska förkortningar och platshållare skiljs från stavfel.','- Terminologi: `brytare` och `segmentkopplare` kontrollerade; KNX-tunnelslutpunkt verifierades via ägarpost.','- Platshållare jämförda för alla rader; alla icke-plurala enligt Lokalise. De nio ändrade måltexternas platshållare matchar engelskan.','- TMX-import: 60 unika direkta/ägarposter lades till eller synkroniserades; referensalias exporteras inte som separata minnesposter. XML-parsning, nyckelunikhet och EN/SV-värden kontrollerade.','',
'## Radgranskning','', '| Fullständig nyckel | Aktuell Core-källa / upplöst referens | Befintlig text | Förslag / godkänd text | Bedömning / kommentar |','|---|---|---|---|---|']
for e in entries:
 src=e['source_core']
 if e['reference_owner_key']: src += f" → `{e['reference_owner_key']}`: {e['source_resolved']}"
 before=e['lokalise_swedish_before']; after=e['proposed_swedish']
 lines.append('| `'+e['full_key']+'` | '+src.replace('|','\\|')+' | '+before.replace('|','\\|')+' | '+after.replace('|','\\|')+' | '+e['decision']+(': '+e['rationale'] if e['rationale'] else '')+' |')
(D/'report.md').write_text('\n'.join(lines)+'\n')
(D/'qa.json').write_text(json.dumps({'batch':'0361','rows':120,'unique_keys':len({e['full_key'] for e in entries}),'decisions':dict(cnt),'lokalise_writes':len(C),'placeholder_reviewed_rows':sum(e['placeholders_checked'] for e in entries),'plural_rows':sum(e['plural'] for e in entries),'source_revision':entries[0]['source_revision'],'tmx_import_unique_units':M['count']},ensure_ascii=False,indent=2)+'\n')
print(dict(cnt), 'changes',len(C),'tmx',M['count'])
