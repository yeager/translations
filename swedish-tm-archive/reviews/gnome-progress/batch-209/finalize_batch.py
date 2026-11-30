from __future__ import annotations
import difflib,hashlib,json,re,subprocess
from pathlib import Path
import polib
ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-209'
POT=polib.pofile(str(B/'latest.pot')); OFF=polib.pofile(str(B/'latest.sv.po')); REV=polib.pofile(str(B/'reviewed.po'))
POT_SHA=hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest(); ACT_SHA=hashlib.sha256((B/'activity.html').read_bytes()).hexdigest()
UP=json.loads((B/'upstream-commit.json').read_text()); assert UP['sha']=='f9e0d91edf99c901a6e61ca793f6c9216cd38fc3'
assert POT_SHA=='b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f'
active=[e for e in OFF if e.msgid and not e.obsolete]
counts={'translated':0,'fuzzy':0,'untranslated':0}
for e in active: counts['fuzzy' if e.fuzzy else 'untranslated' if not e.msgstr and not e.msgstr_plural else 'translated']+=1
assert counts=={'translated':271,'fuzzy':834,'untranslated':2302} and len(active)==3407
remaining_path=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json'
coverage_path=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json'
coverage=json.loads(coverage_path.read_text()); remaining=json.loads(remaining_path.read_text())['remaining']; keys=remaining[:20]
off={e.msgid:e for e in active}; reviewed={e.msgid:e for e in REV}
assert len(keys)==len(REV)==20 and set(keys)==set(reviewed)
new_count=sum(not off[k].msgstr for k in keys); fuzzy_count=sum(off[k].fuzzy for k in keys)
corrected=sum(bool(off[k].msgstr) and off[k].msgstr!=reviewed[k].msgstr for k in keys)
assert (new_count,fuzzy_count,corrected)==(13,3,2)
work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
subprocess.run(['msgcmp',str(work),str(B/'latest.pot')],check=True)
subprocess.run(['msgfmt','--check','--check-format','-o','/dev/null',str(work)],check=True)
# Structural parity including exact DocBook tag/attribute spellings.
issues=[]; fmt=r'%(?:\d+\$)?[+#0 -]?(?:\d+|\*)?(?:\.(?:\d+|\*))?[diouxXeEfFgGaAcspn%]'
for o,t in zip(polib.pofile(str(B/'original.po')),REV):
 if o.msgid!=t.msgid: issues.append((o.msgid,'msgid'))
 if re.findall(r'<[^>]+>',o.msgid)!=re.findall(r'<[^>]+>',t.msgstr): issues.append((o.msgid,'markup'))
 if o.msgid.count('\n')!=t.msgstr.count('\n'): issues.append((o.msgid,'newlines'))
 if re.findall(r'https?://\S+',o.msgid)!=re.findall(r'https?://\S+',t.msgstr): issues.append((o.msgid,'URL'))
 if re.findall(fmt,o.msgid)!=re.findall(fmt,t.msgstr): issues.append((o.msgid,'printf'))
 if '_' in o.msgid and re.findall(r'_(?=\w)',o.msgid)!=re.findall(r'_(?=\w)',t.msgstr): issues.append((o.msgid,'accelerator'))
assert not issues,issues
# Include the full-catalog lint result and verify the seven warnings are unchanged.
subprocess.run(['l10n-lint','--language','sv','--format','json','-o',str(B/'l10n-lint-batch.json'),str(B/'reviewed.po')],check=True)
subprocess.run(['l10n-lint','--language','sv','--format','json','-o',str(B/'l10n-lint-full.json'),'--reference',str(B/'latest.pot'),str(work)],check=False)
li=json.loads((B/'l10n-lint-batch.json').read_text()); lf=json.loads((B/'l10n-lint-full.json').read_text()); base=json.loads((ROOT/'reviews/gnome-progress/batch-208/l10n-lint-full.json').read_text())
sig=lambda d: sorted((x.get('rule'),x.get('context')) for x in d.get('issues',[]) if x.get('severity')=='warning')
same=sig(lf)==sig(base)
assert li['errors']==0 and li['warnings']==0 and lf['errors']==0 and lf['warnings']==7 and same
assert lf.get('entries_checked')==3407
# Coverage is based on unique translatable msgids in the latest POT.
allids={e.msgid for e in POT if e.msgid and not e.obsolete and not e.msgid.startswith('@@image:') and e.msgid not in set(coverage['excluded_nontranslatable']['no_wrap_codes'])}
reviewed_ids=set()
for rec in coverage['reviewed_key_catalogs']:
 p=ROOT/rec['path']; reviewed_ids.update(e.msgid for e in polib.pofile(str(p)) if e.msgid in allids)
new_ids={e.msgid for e in REV if e.msgid in allids}-reviewed_ids
assert len(allids)==3170 and len(reviewed_ids)==2621 and len(new_ids)==20
reviewed_ids|=new_ids; remaining=[x for x in remaining if x not in new_ids]
batchfile=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-209.po'
batchfile.write_text((B/'reviewed.po').read_text(encoding='utf-8'),encoding='utf-8')
record={'path':str(batchfile.relative_to(ROOT)),'sha256':hashlib.sha256(batchfile.read_bytes()).hexdigest(),'entries':20}
assert not any(x['path']==record['path'] for x in coverage['reviewed_key_catalogs'])
coverage['reviewed_key_catalogs'].append(record); coverage['created_at']='2026-11-30'; coverage['latest_pot_sha256']=POT_SHA
coverage['upstream_activity']={'translated':271,'fuzzy':834,'untranslated':2302,'total':3407}; coverage['translatable_unique_msgids']=3170
coverage['reviewed_unique_msgids']=len(reviewed_ids); coverage['remaining_unique_msgids']=3170-len(reviewed_ids); coverage['latest_pot_entries']=3407
coverage['local_work_catalog']={'translated':3407,'fuzzy':0,'untranslated':0}; coverage['reviewed_key_catalogs_count']=len(coverage['reviewed_key_catalogs'])
coverage_path.write_text(json.dumps(coverage,ensure_ascii=False,indent=2)+'\n')
remaining_path.write_text(json.dumps({'pot_sha256':POT_SHA,'remaining':remaining},ensure_ascii=False,indent=2)+'\n')
assert len(reviewed_ids)==2641 and len(remaining)==529
# Save the reviewed TM snapshot.
tmcheck=json.loads((B/'swedish-tm-check.json').read_text()); assert tmcheck['exact_source_hits']==20 and tmcheck['queried']==20
# Hunspell results were generated with sv_SE; all flagged tokens are reviewed exceptions.
unknown=(B/'hunspell-unknown.txt').read_text().splitlines()
assert set(unknown)=={'BGR8','CMYK-färgprofilen.','CMYK-reglagen','WebP','gimprc','markeringsmask','markeringsmasker.'},unknown
(B/'hunspell-sv-undantag.md').write_text('''# Hunspell-SV-undantag — batch 209\n\nHunspell kördes med ordlistan `sv_SE` på de 20 granskade strängarna. Flaggade former kontrollerades manuellt:\n\n- `BGR8`: teknisk pixelformatsidentifierare som ska stå oförändrad.\n- `CMYK-färgprofilen`, `CMYK-reglagen`: korrekta sammansättningar i CMYK-sammanhang.\n- `WebP`: namn på bildformat.\n- `gimprc`: GIMPs inställningsfil och kommandonamn.\n- `markeringsmask`, `markeringsmasker`: etablerad GIMP-term; punkten i `markeringsmasker.` är interpunktion.\n\nIngen automatisk rättning gjordes. DocBook-taggar och attribut ingick inte i stavningskontrollen.\n''',encoding='utf-8')
(B/'changed-text.txt').write_text('\n'.join(f'EN: {o.msgid}\nNuvarande: {o.msgstr or "(oöversatt)"}'+(' [fuzzy]' if o.fuzzy else '')+f'\nGranskad: {t.msgstr}\n' for o,t in zip(polib.pofile(str(B/'original.po')),REV)),encoding='utf-8')
(B/'format-check.json').write_text(json.dumps({'entries':20,'markup':'pass','printf_placeholders':'pass','URLs':'pass','newlines':'pass','accelerators':'pass'},ensure_ascii=False,indent=2)+'\n')
sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((B/'source').glob('*.xml'))}
changes=13+3 # 13 empty entries plus 3 fuzzy flags removed; text corrections overlap fuzzy subset.
audit={'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'line-review continuation; no GNOME submission',
 'activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':POT_SHA,
 'current_activity_sha256':ACT_SHA,'upstream_commit':UP['sha'],'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'total':3407},
 'entries_reviewed':20,'translatable_reviewed_entries':20,'new_translations_in_batch':13,'corrected_existing_translations':2,'fuzzy_entries_resolved':3,'changed_po_entries':changes,'reviewed_entries_included_in_tm':20,
 'current_catalog_line_review':{'translatable_entries':3170,'reviewed_entries':2641,'remaining_entries':529,'historical_reviewed_keys_not_in_current_catalog':0},
 'remaining_line_review_in_current_catalog':529,'remaining_untranslated_in_work_catalog':0,'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},
 'reviewed_batch_file':str(batchfile.relative_to(ROOT)),'source_files':sorted(sources),'source_file_sha256_raw':sources,
 'note':'Thirteen empty active PO entries were translated. Three fuzzy entries were reviewed and cleared; two had incorrect current translations and were corrected. The third was correct after context review. All 20 English keys have exact GNOME-TM matches, checked manually against current GIMP Help source. Four already translated rows were verified and retained. No GNOME upload.',
 'validation':{'l10n_lint_errors':li['errors'],'l10n_lint_warnings':li['warnings'],'l10n_lint_info':sum(x.get('severity')=='info' for x in li.get('issues',[])),
  'full_catalog_l10n_lint_errors':lf['errors'],'full_catalog_l10n_lint_warnings':lf['warnings'],'full_catalog_lint_baseline_same':same,
  'markup_mismatches':0,'placeholder_mismatches':0,'url_mismatches':0,'newline_mismatches':0,'accelerator_mismatches':0,
  'msgcmp':'complete work catalog matches latest POT','msgfmt':'msgfmt --check --check-format passed on complete catalog','hunspell_swedish':'hunspell -d sv_SE; all flagged items documented'},
 'hunspell_exceptions':unknown,'structural_checks':{'entries':20,'markup':'passed','placeholders':'passed','urls':'passed','newlines':'passed','accelerators':'passed'}}
(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-209.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
README=f'''# Batch 209 — gimp-help/master/dialogs — 2026-11-30\n\nRadgranskade 20 rader mot senaste POT, aktuell Damned Lies-PO, GNOME-TM och källkod i `GNOME/gimp-help` commit `{UP['sha']}`. Alla 20 har exakta källnyckelträffar i TM; varje formulering kontrollerades mot källkontexten.\n\n**Resultat:** 13 nya översättningar. Tre fuzzy-rader granskades och avfuzzades; två hade felaktig svensk text och rättades, den tredje behölls efter kontroll. Fyra redan översatta rader verifierades utan ändring. 16 PO-poster ändrades (13 nya och 3 avfuzzade, varav två också rättades). Unik radgranskning: **2 641/3 170 klar; 529 återstår**.\n\n**Validering:** batch-l10n-lint 0 fel/0 varningar/0 info. Full katalog: 0 fel/7 varningar, samma sju som batch 208. `msgcmp` och `msgfmt --check --check-format` godkända; DocBook-markup, länkar, platshållare, URL:er, radbrytningar och acceleratorer matchar. Hunspell-SV kördes med `sv_SE`; undantag finns i `hunspell-sv-undantag.md`.\n\nDamned Lies före uppladdning: 271 översatta / 834 fuzzy / 2 302 oöversatta av 3 407. Lokal arbetsfil efter batchen: 3 407/0/0. **Ingen GNOME-inskickning.**\n'''
(B/'README.md').write_text(README,encoding='utf-8')
with (B/'reviewed.diff').open('w',encoding='utf-8') as f: f.writelines(difflib.unified_diff((B/'original.po').read_text().splitlines(True),(B/'reviewed.po').read_text().splitlines(True),fromfile='original.po',tofile='reviewed.po'))
print(json.dumps({'reviewed':20,'new':13,'corrections':2,'fuzzy_resolved':3,'changed_po_entries':16,'coverage':'2641/3170','remaining':529,'lint':{'batch_errors':li['errors'],'batch_warnings':li['warnings'],'full_errors':lf['errors'],'full_warnings':lf['warnings'],'same_baseline':same}},ensure_ascii=False,indent=2))
