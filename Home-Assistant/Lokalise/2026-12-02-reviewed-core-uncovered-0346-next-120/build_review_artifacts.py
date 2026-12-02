import json, hashlib, re
from pathlib import Path
D=Path(__file__).parent
source_revision=json.loads((D/'live-readback.json').read_text())['source_revision']
rows=json.loads((D/'live-readback.json').read_text())['rows']
corrections=json.loads((D/'changes-readback.json').read_text())
extra=json.loads((D/'additional-reference-alias-readback.json').read_text())
aliases=json.loads((D/'invalid-host-aliases-live.json').read_text())
update_by={x['key']:x for x in corrections+extra}
owner=next(x for x in corrections if x['key']=='common::config_flow::error::invalid_host')
reviewed=[]
for x in rows:
 key=x['key']; upd=update_by.get(key); final=upd['after'] if upd else x['swedish']
 reviewed.append({'key':key,'key_id':x['key_id'],'translation_id':x['swedish_translation_id'],'en':x['source_lokalise'],'existing_sv':x['swedish'],'reviewed_sv':final,'status':'saved-and-read-back' if upd else 'verified-existing','comment':upd['comment'] if upd else 'Granskad rad för rad mot aktuell Core-källa, sammanhang och eventuella referenser; befintlig formulering behålls.','source_core':x['source_core'],'is_plural':x['is_plural'],'is_unverified':x['is_unverified']})
# Include every current Core alias to the shared invalid-host reference, regardless of the stale key-order snapshot.
for a in aliases:
 if a.get('missing_from_key_order'): raise RuntimeError(f"No live API identity for {a['key']}")
 key=a['key']
 upd=update_by.get(key)
 final=upd['after'] if upd else a['sv']
 if key not in {x['key'] for x in reviewed}:
  reviewed.append({'key':key,'key_id':a['key_id'],'translation_id':a['translation_id'],'en':a['en'],'existing_sv':a['sv'],'reviewed_sv':final,'status':'saved-and-read-back' if upd else 'verified-existing','comment':upd['comment'] if upd else 'Referensmålet kontrollerades mot den gemensamma ägarnyckeln; befintlig text är synkroniserad.','source_core':a['source_ref'],'is_plural':False,'is_unverified':a['is_unverified']})
# The shared owner is also included as a traceable TM unit.
if owner['key'] not in {x['key'] for x in reviewed}:
 reviewed.append({'key':owner['key'],'key_id':owner['key_id'],'translation_id':owner['translation_id'],'en':owner['en'],'existing_sv':owner['before'],'reviewed_sv':owner['after'],'status':'saved-and-read-back','comment':owner['comment'],'source_core':owner['en'],'is_plural':False,'is_unverified':False})
(D/'reviewed-entries.json').write_text(json.dumps(reviewed,ensure_ascii=False,indent=2)+'\n')
manifest=[]
for x in reviewed:
 manifest.append({'key':x['key'],'key_id':x['key_id'],'translation_id':x['translation_id'],'en':x['en'],'sv':x['reviewed_sv'],'verification_method':'Lokalise API live read; current Home Assistant Core source/context/reference review; saved-value readback for changed strings','verified_date':'2026-12-02','status':x['status'],'source_revision':source_revision})
(D/'tmx-import-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
# Audit aliases: assert complete exact source identity, matching live target, no omissions.
expected={x['key'] for x in aliases}; assert len(expected)==len(aliases)
assert all(x.get('is_unverified') is False for x in aliases)
finals={x['key']:x['reviewed_sv'] for x in reviewed}
assert owner['after']=='Värdadressen är ogiltig.'
assert all(finals[x['key']]=='Värdadressen är ogiltig.' for x in aliases)
assert len(rows)==120 and all(x['name_matches'] and x['cached_key_id_matches'] for x in rows)
assert all(x['swedish'] and not x['is_plural'] and not x['is_unverified'] for x in rows)
ph=lambda s:sorted(re.findall(r'\{[^{}]+\}',s or ''))
assert all(ph(x['en'])==ph(x['reviewed_sv']) for x in reviewed),("placeholder mismatch",[(x['key'],ph(x['en']),ph(x['reviewed_sv'])) for x in reviewed if ph(x['en'])!=ph(x['reviewed_sv'])])
# Plain text for language QA.
(D/'reviewed-swedish.txt').write_text('\n'.join(x['reviewed_sv'] for x in reviewed)+'\n')
# Report.
esc=lambda s:(s or '').replace('|','\\|').replace('\n','<br>')
lines=['# Home Assistant Core – radgranskning, batch 0346','',f'Datum: 2026-12-02. Källrevision: `{source_revision}`. Granskningen omfattar de 120 aktuella Core-nycklar som saknade radgranskningsspår efter batch 0345. Källtexter och mål kontrollerades live via Lokalise API; nycklarna jämfördes med aktuell Home Assistant Core-källa.','',f'**Resultat:** {sum(x["status"]=="saved-and-read-back" for x in reviewed)} ändringar sparades och lästes tillbaka, inklusive delade referenser; {len(reviewed)-sum(x["status"]=="saved-and-read-back" for x in reviewed)} granskade befintliga texter behölls. De 120 batchnycklarna är identifierade; alla är ifyllda, icke-plural och verifierade. Platshållare matchar.','', '## Radgranskning','', '| Fullständig nyckel | Engelsk källtext | Befintlig svenska | Ändrat resultat / förslag | Kommentar |','|---|---|---|---|---|']
for x in rows:
 item=next(z for z in reviewed if z['key']==x['key'])
 proposed=item['reviewed_sv'] if item['status']=='saved-and-read-back' else '—'
 lines.append('| `'+esc(x['key'])+'` | '+esc(x['source_lokalise'])+' | '+esc(x['swedish'])+' | '+esc(proposed)+' | '+esc(item['comment'])+' |')
lines+=['','## Referensgranskning: `common::config_flow::error::invalid_host`','','Den tidigare granskade ägaröversättningen `Värdadressen är ogiltig.` hade skrivits över med `Ange ett giltigt värdnamn eller en giltig IP-adress.`. Den förstnämnda återställdes i den gemensamma ägarnyckeln och Genius Hub-raden. Samtliga referenser i aktuell Core-källa identifierades; de två ytterligare avvikelserna i Zimi och Paperless NGX korrigerades. Övriga referensmål kontrollerades och var redan synkroniserade. En Core-nyckel för iZone saknades i den äldre Lokalise-nyckelordningen, men hittades via live-API och verifierades.','','| Referensnyckel | Svenska före | Svenska efter | Status / kommentar |','|---|---|---|---|']
for a in aliases:
 key=a['key']; upd=update_by.get(key); bef=a['sv']; aft=upd['after'] if upd else bef
 if key in {x['key'] for x in rows}: bef=next(x['swedish'] for x in rows if x['key']==key)
 status='Rättad och återläst.' if upd else 'Liveverifierad; matchar referensägaren.'
 lines.append('| `'+esc(key)+'` | '+esc(bef)+' | '+esc(aft)+' | '+status+' |')
lines.append('| `'+esc(owner['key'])+'` (referensägare) | '+esc(owner['before'])+' | '+esc(owner['after'])+' | Rättad och återläst. |')
lines+=['','## Verifiering','','- 120/120 batchnycklar har matchande Lokalise-ID och nyckelnamn.','- Samtliga batchmål är ifyllda, verifierade och icke-plurala.','- Platshållaruppsättningar matchar för alla importerade TM-enheter.','- Alla aktuella Core-referenser till den gemensamma värdadressnyckeln är livekontrollerade och har nu samma måltext.','- `svlang` och Hunspell-kontroll redovisas i `qa.json`.','- `tmx-import-manifest.json` omfattar granskade batchposter samt den berörda referensägaren och samtliga alias.','','Osäkra fall och källuppföljningar: inga kvarstår i den här batchen.']
(D/'report.md').write_text('\n'.join(lines)+'\n')
print('reviewed',len(reviewed),'TM units',len(manifest),'batch corrections',sum(x['status']=='saved-and-read-back' for x in reviewed),'alias refs',len(aliases),'sha manifest',hashlib.sha256((D/'tmx-import-manifest.json').read_bytes()).hexdigest())
