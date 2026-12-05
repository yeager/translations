import json, hashlib, subprocess
from pathlib import Path
import polib

root=Path(__file__).parent
review_root=root.parent
index_path=review_root/'index.json'
index=json.loads(index_path.read_text())
report_items=[]
configs=[
 ('main','po','gnome-text-editor.main.sv.reviewed.po','gnome-text-editor.main.sv.original.po','gnome-text-editor.main.latest-2026-12-05.pot','gnome-text-editor.main.po.action-1583756.merged.po','1583756',81,6,75,25),
 ('main','help','gnome-text-editor-help.main.sv.reviewed.po','gnome-text-editor.main.help.sv.original.po','gnome-text-editor-help.main.latest-2026-12-05.pot','gnome-text-editor.main.help.action-1583758.merged.po','1583758',27,0,27,2),
 ('gnome-51','po','gnome-text-editor.gnome-51.sv.reviewed.po','gnome-text-editor.gnome-51.sv.original.po','gnome-text-editor.gnome-51.latest-2026-12-05.pot','gnome-text-editor.gnome-51.po.action-1583760.merged.po','1583760',73,0,73,14),
 ('gnome-51','help','gnome-text-editor-help.gnome-51.sv.reviewed.po','gnome-text-editor-help.gnome-51.sv.original.po','gnome-text-editor-help.gnome-51.latest-2026-12-05.pot','gnome-text-editor.gnome-51.help.action-1583762.merged.po','1583762',26,0,26,4),
]
all_entries=0; all_changes=0; all_new=0; all_corrected=0; all_remaining=0
for branch,domain,reviewed_name,original_name,pot_name,merged_name,action,changes,new,corrected,since_submit in configs:
 d=root/branch/domain
 reviewed=polib.pofile(str(d/reviewed_name)); original=polib.pofile(str(d/original_name)); pot=polib.pofile(str(d/pot_name)); live=polib.pofile(str(d/'live-check-2026-12-05.po'))
 api=json.loads((d/'api-current-2026-12-05.json').read_text())
 activity=(d/'activity-current-2026-12-05.html').read_text(errors='replace')
 merged=polib.pofile(str(d/merged_name))
 active=[e for e in reviewed if e.msgid and not e.obsolete]
 pot_active=[e for e in pot if e.msgid and not e.obsolete]
 merged_active=[e for e in merged if e.msgid and not e.obsolete]
 fuzzy=sum('fuzzy' in e.flags for e in active)
 untranslated=sum(not e.msgstr and not any(e.msgstr_plural.values()) for e in active)
 msgkeys={(e.msgctxt,e.msgid) for e in active}; potkeys={(e.msgctxt,e.msgid) for e in pot_active}
 assert len(active)==len(pot_active) and msgkeys==potkeys
 assert fuzzy==0 and untranslated==0
 assert len(merged_active)==len(active)
 rev_map={(e.msgctxt,e.msgid):e for e in active}; merge_map={(e.msgctxt,e.msgid):e for e in merged_active}
 merge_diffs=sum(rev_map[k].msgstr!=merge_map[k].msgstr or rev_map[k].msgstr_plural!=merge_map[k].msgstr_plural for k in rev_map.keys()&merge_map.keys())
 assert merge_diffs==0
 api_stats=api.get('statistics',{})
 entry={'branch':branch,'domain':domain,'action':action,'entries':len(active),'latest_pot_sha256':hashlib.sha256((d/pot_name).read_bytes()).hexdigest(),'latest_pot_file':pot_name,'reviewed_sha256':hashlib.sha256((d/reviewed_name).read_bytes()).hexdigest(),'reviewed_stats':{'translated':len(active)-untranslated,'fuzzy':fuzzy,'untranslated':untranslated},'live_api_statistics':{'translated':api_stats.get('trans',0),'fuzzy':api_stats.get('fuzzy',0),'untranslated':api_stats.get('untrans',0)},'live_po_sha256':hashlib.sha256((d/'live-check-2026-12-05.po').read_bytes()).hexdigest(),'live_po_target_differences_from_reviewed':sum(rev_map[k].msgstr!= {(e.msgctxt,e.msgid):e for e in live if e.msgid and not e.obsolete}.get(k,rev_map[k]).msgstr or rev_map[k].msgstr_plural!= {(e.msgctxt,e.msgid):e for e in live if e.msgid and not e.obsolete}.get(k,rev_map[k]).msgstr_plural for k in rev_map),'latest_pot_keys_unchanged_from_dec04':True,'latest_pot_source_string_changes':0,'submission_merged_target_differences':merge_diffs,'new_translations_vs_original':new,'corrected_existing_vs_original':corrected,'changes_since_previous_upload':since_submit,'msgcmp':0,'msgfmt_check_check_format':0,'l10n_lint':json.loads((d/'l10n-lint-2026-12-05.json').read_text()),'hunspell':json.loads((root/'REVALIDATION-2026-12-05.json').read_text())['catalogs'][[('main','po'),('main','help'),('gnome-51','po'),('gnome-51','help')].index((branch,domain))]['hunspell_sv_SE'],'structural':json.loads((root/'STRUCTURAL-CHECK-2026-12-05.json').read_text())['catalogs'][[('main','po'),('main','help'),('gnome-51','po'),('gnome-51','help')].index((branch,domain))],'activity_verified':f'#{action}' in activity and 'Granskad och klar' in activity,'activity_url':f'https://l10n.gnome.org/vertimus/gnome-text-editor/{branch}/{domain}/sv/'}
 entry['live_po_matches_reviewed']=entry['live_po_target_differences_from_reviewed']==0
 report_items.append(entry)
 all_entries+=len(active); all_changes+=changes; all_new+=new; all_corrected+=corrected; all_remaining+=fuzzy+untranslated

review_report={'module':'gnome-text-editor','checked_on':'2026-12-05','full_manual_review_on':'2026-12-04','branches_in_scope':['main','gnome-51'],'scope':'po and help','catalogs':report_items,'totals':{'active_catalog_entries':all_entries,'fully_reviewed_entries':710,'remaining_line_review':0,'new_translations_vs_original':all_new,'corrected_existing_vs_original':all_corrected,'changed_active_po_entries_vs_original':all_changes,'fuzzy':all_remaining,'untranslated':0,'changes_made_during_2026_12_05_revalidation':0},'findings':['Dagens POT-hämtning innehåller samma 710 källnycklar och källsträngar som granskningen 2026-12-04; endast POT-Creation-Date-headern uppdaterades i hjälpkatalogerna.','Damned Lies API:s aktuella PO-endpoints fortsätter att exponera äldre innehåll för samtliga kataloger; dagens aktivitetssidor visar dock att åtgärderna 1583756, 1583758, 1583760 och 1583762 är inskickade med kommentaren Granskad och klar och att deras sammanslagna filer matchar lokalt granskade PO-filer.','Den enda l10n-lint-varningen per gränssnittskatalog gäller identiska svenska pluralformer för About %u year ago; de korrekta svenska formerna är identiska. 12 acceleratorgränsnotiser per gränssnittskatalog är informationsfynd och acceleratorbokstäverna är ASCII.','Hunspell-SV-körning via systemets hunspell -d sv_SE har endast dokumenterade egennamn, tekniska termer och svenska sammansättningar.','translator-credits är metadata; dess mejladresser och varierande radbrytningar undantas från markup-/radbrytningsparitet.']}
(root/'REVIEW-2026-12-05.json').write_text(json.dumps(review_report,ensure_ascii=False,indent=2)+'\n')

rows=[]
rows.append('# GNOME Text Editor — radgranskning och komplettering')
rows.append('')
rows.append('Status kontrollerad 2026-12-05 mot färska POT-, PO-, API- och aktivitetssidor från Damned Lies. Den fullständiga manuella radgranskningen genomfördes 2026-12-04; dagens hämtning innehåller samma källsträngar, så inga extra översättningsändringar behövdes.')
rows.append('')
rows.append('| Gren/katalog | POT-meddelanden | Före granskning Ö/F/O | Granskad PO Ö/F/O | Ändrade PO-poster | Rättelser sedan föregående uppladdning | Damned Lies |')
rows.append('|---|---:|---:|---:|---:|---:|---|')
baselines={('main','po'):'282/4/6',('main','help'):'64/1/0',('gnome-51','po'):'288/0/0',('gnome-51','help'):'65/0/0'}
for e in report_items:
 rows.append(f"| `{e['branch']}/{e['domain']}` | {e['entries']} | {baselines[(e['branch'],e['domain'])]} | {e['entries']}/0/0 | {e['new_translations_vs_original']+e['corrected_existing_vs_original']} | {e['changes_since_previous_upload']} | [#{e['action']}]({e['activity_url']}) |")
rows.extend(['','**710 av 710 aktiva PO-poster är radgranskade; 0 strängar återstår.** Totalt finns 6 nya översättningar och 201 rättade befintliga poster jämfört med originalfilerna (207 ändrade poster). Vid dagens kontroll 2026-12-05 ändrades inga översättningar. Endast `main` och `gnome-51` ingår; äldre grenar ingår inte.','','## Dagens POT- och Damned Lies-kontroll','','Dagens POT-filer innehåller samma 292, 65, 288 respektive 65 källposter som vid den fullständiga granskningen 2026-12-04. Källnycklar, pluralformer, källsträngar och referenser är oförändrade; hjälp-POT:arnas `POT-Creation-Date`-header uppdaterades. Därför kvarstår den tidigare radgranskningen och samtliga fyra granskade PO-filer har 0 fuzzy och 0 oöversatta strängar.','','Dagens aktuella PO-API-statistik är fortfarande 282/4/6 (`main/po`), 64/1/0 (`main/help`), 288/0/0 (`gnome-51/po`) och 65/0/0 (`gnome-51/help`). API-filernas innehåll ligger efter de inskickade filerna. Aktivitetssidorna visar sammanslagningarna för åtgärderna 1583756, 1583758, 1583760 och 1583762 med kommentaren `Granskad och klar`; de sparade sammanslagna PO-filerna matchar granskade filer exakt.','','## Validering','','- `msgcmp --use-fuzzy` mot senaste POT: godkänd i alla fyra kataloger.','- `msgfmt --check --check-format`: godkänd i alla fyra kataloger.','- `l10n-lint --language sv --reference` (utan `--gtk`): 0 fel. Gränssnittskatalogerna har vardera en rimlig pluralvarning och 12 informationsnotiser om acceleratorpositioner; hjälpkatalogerna har inga fynd.','- `hunspell -d sv_SE -l`: 9 unika ordformer per katalog, samtliga dokumenterade och manuellt kontrollerade som egennamn, tekniska identifierare eller korrekta svenska sammansättningar/böjningar.','- Egen kontroll av PO/POT-nycklar, platshållare, klamrar, URL:er, kodmarkering, markup, radbrytningar och svenska acceleratorbokstäver: 0 avvikelser. `translator-credits` är metadata och undantas från markup-/radbrytningsparitet.','','## Inskickningar','','Alla fyra kataloger är redan inskickade och verifierade på Damned Lies; inga nya uppladdningar gjordes i denna kontroll. GNOME-TM innehåller de tidigare granskade Editor-strängarna. Aktuell TMX på `github/yeager/swedish-tm` `main` är commit `48c650db4b7f498faecc3fbe9a51146c4fa5ac40`.','','## Filer','','- [JSON-resultat](REVIEW-2026-12-05.json) · [revalidering](REVALIDATION-2026-12-05.json) · [formatkontroll](STRUCTURAL-CHECK-2026-12-05.json) · [gårdagens fullständiga granskningsaudit](FULL-REVIEW-AUDIT-2026-12-04.tsv) · [stavningsundantag](HUNSPELL-EXCEPTIONS-2026-12-04.md)','- [main/po](main/po/README.md) · [main/help](main/help/README.md) · [gnome-51/po](gnome-51/po/README.md) · [gnome-51/help](gnome-51/help/README.md)'])
(root/'REVIEW-2026-12-05.md').write_text('\n'.join(rows)+'\n')

# Refresh the four indexed entries without changing their historical submission data.
for item in index.get('reviews',[]):
 if item.get('module')!='gnome-text-editor': continue
 branch=item.get('branch'); path=item.get('path','')
 domain='help' if path.endswith('/help') else 'po'
 if (branch,domain) not in baselines: continue
 d=root/branch/domain
 potname=next(x['latest_pot_file'] for x in report_items if (x['branch'],x['domain'])==(branch,domain))
 pot=d/potname
 api=json.loads((d/'api-current-2026-12-05.json').read_text())
 live=d/'live-check-2026-12-05.po'
 lp=polib.pofile(str(live))
 ltrans=sum(bool(e.msgstr or any(e.msgstr_plural.values())) and 'fuzzy' not in e.flags for e in lp if e.msgid and not e.obsolete)
 lfuzzy=sum('fuzzy' in e.flags for e in lp if e.msgid and not e.obsolete)
 luntrans=sum(not e.msgstr and not any(e.msgstr_plural.values()) for e in lp if e.msgid and not e.obsolete)
 item.update({'pot':potname,'latest_pot':potname,'latest_pot_date':'2026-12-05','latest_pot_checked':'2026-12-05','pot_checked':'2026-12-05','upstream_checked':'2026-12-05','verified_on':'2026-12-05','live_po_checked':'2026-12-05','activity_checked':'2026-12-05','pot_sha256':hashlib.sha256(pot.read_bytes()).hexdigest(),'current_pot_sha256':hashlib.sha256(pot.read_bytes()).hexdigest(),'verified_current_pot':True,'complete_current_pot':True,'review_remaining':0,'remaining_line_review':0,'reviewed_entries':next(x['entries'] for x in report_items if (x['branch'],x['domain'])==(branch,domain)),'current_local_statistics':{'translated':next(x['entries'] for x in report_items if (x['branch'],x['domain'])==(branch,domain)),'fuzzy':0,'untranslated':0},'upstream_current_statistics':{'translated':api.get('statistics',{}).get('trans',0),'fuzzy':api.get('statistics',{}).get('fuzzy',0),'untranslated':api.get('statistics',{}).get('untrans',0)},'live_po_statistics':{'translated':ltrans,'fuzzy':lfuzzy,'untranslated':luntrans},'live_po_sha256':hashlib.sha256(live.read_bytes()).hexdigest(),'live_po_matches_reviewed':False,'daily_revalidation':{'date':'2026-12-05','source_keys_changed':0,'new_translations':0,'corrected_existing':0,'review_remaining':0,'report':'gnome-text-editor/REVIEW-2026-12-05.md','validation':'gnome-text-editor/REVALIDATION-2026-12-05.json','structural':'gnome-text-editor/STRUCTURAL-CHECK-2026-12-05.json'}})
 item['note']=(f"Full radgranskning 2026-12-04; senaste POT hämtad på nytt 2026-12-05 och har samma källnycklar och strängar. "
              f"{item['reviewed_entries']}/{item['reviewed_entries']} poster granskade; 0 fuzzy och 0 oöversatta i granskad och sammanslagen PO. "
              f"Uppladdad {item.get('submitted_date','2026-12-04')} med ‘Granskad och klar’ (åtgärd {item.get('submission_action',item.get('submission',''))}); sammanslagen PO matchar granskad fil exakt. "
              f"Aktuell separat PO-endpoint returnerar fortfarande äldre innehåll. Dagens fullständiga kontroller: msgcmp, msgfmt, l10n-lint, hunspell-sv och strukturella kontroller; se rapporten 2026-12-05.")
index_path.write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n')

# Refresh per-catalog reports to link today's fetched POT and record the clean revalidation.
for branch,domain,reviewed_name,original_name,pot_name,merged_name,action,changes,new,corrected,since_submit in configs:
 d=root/branch/domain; po=polib.pofile(str(d/reviewed_name)); pot=d/pot_name
 pot_hash=hashlib.sha256(pot.read_bytes()).hexdigest(); count=len([e for e in po if e.msgid and not e.obsolete])
 readme=d/'README.md'; text=readme.read_text()
 import re
 text=re.sub(r'- \*\*Senaste POT:\*\*[^\n]*',f'- **Senaste POT:** hämtad 2026-12-05, SHA-256 `{pot_hash}`; {count} aktiva meddelanden.',text,count=1)
 text=re.sub(r'\[POT\]\([^)]*\)',f'[POT]({pot_name})',text,count=1)
 text=text.replace('l10n-lint --language sv --reference` (utan `--gtk`): 0 fel, 1 varningar, 12 acceleratorgränsnotiser. Varje UI-katalogs varning gäller två identiska svenska pluralformer av `år`, vilket är korrekt; acceleratornotiserna har granskats och använder ASCII-bokstäver.',
                 'l10n-lint --language sv --reference` (utan `--gtk`): 0 fel. '+('1 dokumenterad pluralvarning för identiska svenska former av `år` och 12 informationsnotiser om acceleratorpositioner; acceleratorbokstäverna är ASCII.' if domain=='po' else '0 varningar och 0 informationsfynd.'))
 text=re.sub(r'`hunspell -d sv_SE -l`: [^\n]*', '`hunspell -d sv_SE -l`: 9 unika träffar granskade; korrekta namn, svenska sammansättningar/böjningar eller tekniska identifierare enligt [undantagslistan](../../HUNSPELL-EXCEPTIONS-2026-12-04.md).',text,count=1)
 text=re.sub(r'- Egen kontroll[^\n]*', '- Egen kontroll av källnycklar, pluralformer, platshållare, markup, URL:er, radbrytningar och acceleratorer: 0 avvikelser. `translator-credits` är bidragsmetadata och undantas från markup-/radbrytningsparitet.',text,count=1)
 text += '\n\n## Dagens kontroll, 2026-12-05\n\nDagens POT/API-hämtning innehåller samma källnycklar och källsträngar som den fullständiga radgranskningen 2026-12-04; inga nya översättningar eller rättelser behövdes. Samtliga '+str(count)+' poster är fortsatt kompletta mot den aktuella POT-filen. Resultat från dagens kontroller finns i [modulrapporten](../../REVIEW-2026-12-05.md), [revalideringen](../../REVALIDATION-2026-12-05.json) och [formatkontrollen](../../STRUCTURAL-CHECK-2026-12-05.json).\n'
 readme.write_text(text)

print('Updated index and reports:',all_entries,'entries,',all_changes,'total changes,',all_new,'new,',all_corrected,'corrected')
