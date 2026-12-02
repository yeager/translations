import json,re
from pathlib import Path
from collections import Counter
D=Path(__file__).parent; batch=D.parent
p=D/'review-entries-0361.json'; doc=json.loads(p.read_text()); entries=doc['entries']; root=batch.parent
key_map={e['full_key']:e for e in entries}; matcher=re.compile('|'.join(re.escape(k) for k in key_map))
for e in entries:e['historical_reports']=[]
excluded=('index','inventory','snapshot','qa','changes-readback','live-readback','references-readback','audit','coverage','reconciliation','current-status','core-review-status','candidate')
for f in root.rglob('*'):
 if not f.is_file() or f.suffix.lower() not in ('.md','.json'): continue
 rel=str(f.relative_to(root)).lower()
 if not any(t in rel for t in ('review','granskning','sparade-andringar','saved-changes')) or any(t in f.name.lower() for t in excluded): continue
 try:s=f.read_text(encoding='utf-8')
 except Exception:continue
 for key in set(matcher.findall(s)):
  e=key_map[key]
  if e['historical_reviewed_before_batch'] and e['source_resolved'] in s:
   e['historical_reports'].append(str(f.relative_to(root)))
p.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
cnt=Counter(e['decision'] for e in entries)
lines=['# Home Assistant Core – granskningsomgång 0361','',f"Datum: 2026-12-02. Core-revision: `{doc['source_revision']}`. Omfattning: 120 nycklar.",'',
'Raderna hämtades från Lokalise live API. Källtexter jämfördes med aktuell Core-checkout; referenser kontrollerades mot ägarposternas livevärden. Befintliga rapporter användes för att undvika dubbelgranskning. Förslag som ändrats sparades i Lokalise och verifierades med API-readback. Fullständiga maskinläsbara uppgifter finns i [`review-entries-0361.json`](review-entries-0361.json).','',
'## Resultat','',f"- {cnt['prior-review-live-value-revalidated']} tidigare granskade texter: aktuellt värde bekräftat, ingen ny ändring.",f"- {cnt['retroactive-change-revalidated-and-updated']} retroaktiva LCN-rättningar: sparade/validerade.",f"- {cnt['reference-live-owner-revalidated']} LCN-referenser verifierade mot aktuell ägartext.",f"- {cnt['reference-live-owner-verified']} KNX-referenser verifierade mot aktuell ägartext.",f"- {sum(v for k,v in cnt.items() if k in ('reviewed-in-0361','saved-and-read-back'))} tidigare ogranskade nycklar granskade; 9 Lokalise-skrivningar/readbacks.",'',
'### Verktyg och QA','',
'- svlang: de nio ändrade måltexterna bedömda var för sig; alla fick 10/10 i `natural`; inga skrivregelfynd.','- Hunspell-sv: `dimningsläge` och böjningar lades till som giltiga former; `segmentkopplare` godkändes. Egennamn, tekniska förkortningar och platshållare skiljs från stavfel.','- Terminologi: `brytare` och `segmentkopplare` kontrollerade; KNX-tunnelslutpunkt verifierades via ägarpost.','- Platshållare jämförda för alla rader; alla icke-plurala enligt Lokalise. De nio ändrade måltexternas platshållare matchar engelskan.','- TMX-import: 60 unika direkta/ägarposter lades till eller synkroniserades; referensalias exporteras inte som separata minnesposter. XML-parsning, nyckelunikhet och EN/SV-värden kontrollerade.','',
'## Radgranskning','', '| Fullständig nyckel | Aktuell Core-källa / upplöst referens | Befintlig text | Förslag / godkänd text | Bedömning / kommentar |','|---|---|---|---|---|']
for e in entries:
 src=e['source_core']
 if e['reference_owner_key']: src += f" → `{e['reference_owner_key']}`: {e['source_resolved']}"
 before=e['lokalise_swedish_before']; after=e['proposed_swedish']
 evidence=', '.join(f"`{Path(x).name}`" for x in e.get('historical_reports',[])[:2])
 comment=e['decision']+(': '+e['rationale'] if e['rationale'] else '')
 if evidence:comment+='; tidigare underlag: '+evidence
 lines.append('| `'+e['full_key']+'` | '+src.replace('|','\\|')+' | '+before.replace('|','\\|')+' | '+after.replace('|','\\|')+' | '+comment+' |')
(D/'report.md').write_text('\n'.join(lines)+'\n')
qa={'batch':'0361','rows':120,'unique_keys':len(key_map),'decisions':dict(cnt),'lokalise_writes':9,'placeholder_reviewed_rows':sum(e['placeholders_checked'] for e in entries),'plural_rows':sum(e['plural'] for e in entries),'source_revision':doc['source_revision'],'tmx_import_unique_units':60,'historical_rows_with_matching_report':sum(bool(e.get('historical_reports')) for e in entries if e['historical_reviewed_before_batch'])}
(D/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(qa)
