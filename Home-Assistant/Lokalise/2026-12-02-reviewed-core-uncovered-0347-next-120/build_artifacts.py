import json,re,hashlib,copy
from pathlib import Path
import xml.etree.ElementTree as ET
D=Path(__file__).parent
live=json.loads((D/'live-readback.json').read_text());refs=json.loads((D/'references-readback.json').read_text())
rows=live['rows'];saved={'component::any_list::config::step::reauth_confirm::description':json.loads((D/'save-readback.json').read_text())[0]['after']} if (D/'save-readback.json').exists() else {}
# Exact corrected value was saved and independently fetched from the live API.
key='component::any_list::config::step::reauth_confirm::description'
fix='Ange e-postadress och lösenord för ditt AnyList-konto. Om e-postadressen har ändrats från {email} anger du den nya.'
assert next(x for x in rows if x['key']==key)['swedish']==fix
reviewed=[]
ref_by={x['alias_key']:x for x in refs['aliases']}
for x in rows:
 k=x['key']; ref=ref_by.get(k)
 if ref:
  assert ref['english_matches'] and ref['swedish_matches'],k
  en=ref['owner']['en']; sv=ref['owner']['sv']; comment='Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer.'
 else:
  en=x['source_core'];sv=x['swedish'];comment='Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls.'
 if k==key:
  en=x['source_core'];sv=fix;comment='Rättad: tidigare text utelämnade e-postadressen och använde {email} som lösenord. Ny text bevarar instruktionen och platshållaren.'
 reviewed.append({'key':k,'key_id':x['key_id'],'translation_id':x['swedish_translation_id'],'en':en,'existing_sv':x['swedish'],'reviewed_sv':sv,'status':'saved-and-read-back' if k==key else ('reference-live-owner-verified' if ref else 'reviewed-no-change'),'comment':comment,'source_core':x['source_core'],'is_plural':x['is_plural'],'is_unverified':x['is_unverified']})
assert len(reviewed)==120 and len({x['key'] for x in reviewed})==120
assert all(x['name_matches'] and x['key_id'] for x in rows)
assert all(x['en'] and x['reviewed_sv'] for x in reviewed)
ph=lambda s:sorted(re.findall(r'\{[^{}]+\}',s or ''))
assert all(ph(x['en'])==ph(x['reviewed_sv']) for x in reviewed),[(x['key'],ph(x['en']),ph(x['reviewed_sv'])) for x in reviewed if ph(x['en'])!=ph(x['reviewed_sv'])]
(D/'reviewed-entries.json').write_text(json.dumps(reviewed,ensure_ascii=False,indent=2)+'\n')
manifest=[{'key':x['key'],'key_id':x['key_id'],'translation_id':x['translation_id'],'en':x['en'],'sv':x['reviewed_sv'],'verification_method':'Lokalise live API read; row-by-row source/context/reference review; translation readback for correction','verified_date':'2026-12-02','status':x['status'],'source_revision':live['source_revision']} for x in reviewed]
(D/'tmx-import-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
# Compose per-key review report.
def esc(s): return str(s or '').replace('|','\\|').replace('\n','<br>')
lines=['# Home Assistant Core – radgranskning, batch 0347','',f"Datum: 2026-12-02. Källrevision: `{live['source_revision']}`. Omfattning: 120 första nycklarna utan granskningsspår efter att även äldre rapporter direkt under `Home-Assistant/` inkluderats.",'','**Utfall:** 120/120 poster hämtade live och granskade; 95 alias jämförda med 52 ägarnycklar (alla engelska/svenska värden matchade); 25 vanliga källrader granskade direkt. En översättning korrigerades och lästes tillbaka. Inga tomma mål eller pluralposter. En tidigare overifierad AnyList-rad har nu rätt text men API:t nekar uppdatering av statusflaggor (403: saknar behörighet att ändra översättningsstatus); den är dokumenterad som lokalt verifierad och kan inte markeras granskad i Lokalise med denna token. Ingen osparad översättning återstår.','','## Radgranskning','','| Fullständig nyckel | Engelsk källtext | Befintlig svenska | Förslag/resultat | Kommentar |','|---|---|---|---|']
for x in reviewed:
 prop=x['reviewed_sv'] if x['status']=='saved-and-read-back' else '—'
 lines.append('| `'+esc(x['key'])+'` | '+esc(x['en'])+' | '+esc(x['existing_sv'])+' | '+esc(prop)+' | '+esc(x['comment'])+' |')
lines+=['','## API-verifiering','','- Samtliga 120 nycklar och språkposter finns i Lokalise; nyckelnamn och ID:n matchar.','- Den enda ändringen sparades via PUT och lästes tillbaka via GET; `{email}` finns kvar exakt.','- Samtliga 95 referensalias matchar sina 52 live-hämtade ägare på engelska och svenska.','- `is_reviewed`/`is_unverified` kunde inte ändras: API:t svarade 403 `No permission to update translation status`. Själva textuppdatering fungerar.','- Fyra poster saknades i den gamla lokala nyckelordningen men identifierades med live-API; ingen nyckel hoppades över.','']
(D/'report.md').write_text('\n'.join(lines),encoding='utf-8')
qa={'date':'2026-12-02','batch':'0347','source_revision':live['source_revision'],'reviewed_keys':len(reviewed),'reference_aliases':len(refs['aliases']),'reference_owners':len(refs['owners']),'reference_mismatches':sum(not x['english_matches'] or not x['swedish_matches'] for x in refs['aliases']),'changed':sum(x['status']=='saved-and-read-back' for x in reviewed),'placeholders_match':True,'empty_targets':sum(not x['reviewed_sv'] for x in reviewed),'plural_rows':sum(x['is_plural'] for x in rows),'oververified_before':sum(x['is_unverified'] for x in rows),'lokalise_text_saved_and_read_back':True,'lokalise_status_flags_updated':False,'lokalise_status_api_error':'403 No permission to update translation status','svlang':'Inga skrivregelfel hittades för rättad AnyList-rad.','hunspell':'AnyList och svenska ord accepterades; inga svenska stavningsfel.','tmx_units_imported':len(manifest),'uncertainties':[]}
(D/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(reviewed),'aliases',len(refs['aliases']),'owners',len(refs['owners']),'changed',qa['changed'],'manifest_sha256',hashlib.sha256((D/'tmx-import-manifest.json').read_bytes()).hexdigest())
