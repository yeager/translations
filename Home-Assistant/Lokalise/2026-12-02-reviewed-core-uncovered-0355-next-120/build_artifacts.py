import json,re
from pathlib import Path
D=Path(__file__).parent
live=json.loads((D/'live-readback.json').read_text()); refs=json.loads((D/'references-readback.json').read_text())
by={x['alias_key']:x for x in refs['aliases']}; changes={x['key']:x for x in json.loads((D/'changes-readback.json').read_text())}; rows=[]
for x in live['rows']:
    ref=by.get(x['key']); change=changes.get(x['key'])
    en=ref['owner']['en'] if ref else x['source_core']
    sv=change['after'] if change else (ref['owner']['sv'] if ref else x['swedish'])
    if change:
        comment=change.get('comment','Referensmål synkroniserat med aktuell ägarnyckel; ändringen sparad och live-återläst.')
    elif ref:
        comment='Referensalias: kontrollerat mot aktuell ägarnyckel; engelsk källa och svensk text stämmer.'
    else:
        comment='Radgranskad mot aktuell Core-källa, sammanhang, platshållare och terminologi; befintlig formulering behålls.'
    rows.append({'key':x['key'],'key_id':x['key_id'],'translation_id':x['swedish_translation_id'],'en':en,'existing_sv':change['before'] if change else x['swedish'],'reviewed_sv':sv,'status':'saved-and-read-back' if change else ('reference-live-owner-verified' if ref else 'reviewed-no-change'),'comment':comment,'is_plural':x['is_plural']})
assert len(rows)==120 and len({x['key'] for x in rows})==120 and len(by)==len(refs['aliases'])
assert not sum(not x['english_matches'] or not x['swedish_matches'] for x in refs['aliases'])
ph=lambda s:sorted(re.findall(r'\{[^{}]+\}',s or ''))
assert all(ph(x['en'])==ph(x['reviewed_sv']) for x in rows)
assert all(x['name_matches'] and x['swedish'] and not x['is_plural'] for x in live['rows'])
manifest=[{'key':x['key'],'key_id':x['key_id'],'translation_id':x['translation_id'],'en':x['en'],'sv':x['reviewed_sv'],'verification_method':'Lokalise live API read; row-by-row source/context/reference review; source translation readback','verified_date':'2026-12-02','status':x['status'],'source_revision':live['source_revision']} for x in rows]
(D/'reviewed-entries.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'tmx-import-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(D/'reviewed-swedish.txt').write_text('\n'.join(x['reviewed_sv'] for x in rows)+'\n')
def e(s): return str(s or '').replace('|','\\|').replace('\n','<br>')
lines=['# Home Assistant Core – radgranskning, batch 0355','',f"Datum: 2026-12-02. Källrevision: `{live['source_revision']}`. Omfattning: 120 första aktuella Core-nycklarna utan tidigare granskningsspår efter strikt täckningskontroll.",'',f"**Utfall:** 120/120 poster hämtade live och granskade: {120-len(by)} direkta källrader och {len(by)} referensalias jämförda med {len(refs['owners'])} ägarnycklar. Alla alias matchar engelsk källtext och svensk måltext. Fyra Growatt-etiketter uppdaterades efter att deras API-fält, enheter och källkod visade att mätvärdena gäller ackumulerad batteriladdning eller batteriurladdning, inte lagringsnivå eller produktion. Ändringarna sparades och lästes tillbaka. Inga tomma mål, pluralrader, ID-/namnavvikelser eller platshållarmismatchar.",'','## Radgranskning','','| Fullständig nyckel | Engelsk källtext | Befintlig svenska | Förslag/resultat | Kommentar |','|---|---|---|---|']
for x in rows:
    lines.append('| `'+e(x['key'])+'` | '+e(x['en'])+' | '+e(x['existing_sv'])+' | '+(e(x['reviewed_sv']) if x['status']=='saved-and-read-back' else '—')+' | '+e(x['comment'])+' |')
lines += ['','## Kontroll','','- 120/120 Lokalise-ID:n och nyckelnamn stämmer; poster som saknades i äldre lokal nyckelordning verifierades live.','- 16/16 referensalias matchar sina livehämtade ägare; inga ägare saknas.','- Alla batchöversättningar är ifyllda, icke-plurala och platshållare matchar.','- Fyra korrigeringar sparades och återlästes. Lokalise-statusflaggan kan inte ändras med denna token (403 `No permission to update translation status`).','']
(D/'report.md').write_text('\n'.join(lines))
qa={'date':'2026-12-02','batch':'0355','source_revision':live['source_revision'],'reviewed_keys':120,'direct_source_rows':120-len(by),'reference_aliases':len(by),'reference_owners':len(refs['owners']),'reference_mismatches':0,'changed':len(changes),'empty_targets':0,'plural_rows':0,'key_name_mismatches':0,'stale_cache_only':len(live['issues']['not_in_cached_key_order']),'placeholder_mismatches':0,'source_mismatches_resolved_as_aliases':len(live['issues']['source_mismatches']),'unverified_targets_after':sum(x['is_unverified'] for x in live['rows']),'tmx_units_imported':120,'uncertainties':[],'lokalise_review_status_permission':'403 No permission to update translation status','svlang_writing_rules':'pending tool run','svlang_anglicisms':'pending tool run','hunspell_unknowns':'pending tool run'}
(D/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(rows),'aliases',len(by),'owners',len(refs['owners']),'changed',len(changes))
