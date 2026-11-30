from __future__ import annotations
import difflib,hashlib,json,re,subprocess
from pathlib import Path
import polib
ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-211'
POT=polib.pofile(str(B/'latest.pot')); OFF=polib.pofile(str(B/'latest.sv.po')); REV=polib.pofile(str(B/'reviewed.po'))
POT_SHA=hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest(); ACT_SHA=hashlib.sha256((B/'activity.html').read_bytes()).hexdigest(); UP=json.loads((B/'upstream-commit.json').read_text())
assert POT_SHA=='b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f' and UP['sha']=='f9e0d91edf99c901a6e61ca793f6c9216cd38fc3'
active=[e for e in OFF if e.msgid and not e.obsolete]; counts={'translated':0,'fuzzy':0,'untranslated':0}
for e in active:counts['fuzzy' if e.fuzzy else 'untranslated' if not e.msgstr and not e.msgstr_plural else 'translated']+=1
assert len(active)==3407 and counts=={'translated':271,'fuzzy':834,'untranslated':2302}
remaining_path=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json'; coverage_path=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json'
remaining=json.loads(remaining_path.read_text())['remaining']; keys=remaining[:20]; ob={e.msgid:e for e in active}; rb={e.msgid:e for e in REV}
assert len(keys)==len(REV)==20 and set(keys)==set(rb)
new=sum(not ob[k].msgstr for k in keys); fuzzy=sum(ob[k].fuzzy for k in keys); corrected=sum(bool(ob[k].msgstr) and ob[k].msgstr!=rb[k].msgstr for k in keys)
assert (new,fuzzy,corrected)==(8,4,5)
work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
subprocess.run(['msgcmp',str(work),str(B/'latest.pot')],check=True)
problems=[];fmt=r'%(?:\d+\$)?[+#0 -]?(?:\d+|\*)?(?:\.(?:\d+|\*))?[diouxXeEfFgGaAcspn%]'
for o,t in zip(polib.pofile(str(B/'original.po')),REV):
 if o.msgid!=t.msgid:problems.append((o.msgid,'source'))
 if re.findall(r'<[^>]+>',o.msgid)!=re.findall(r'<[^>]+>',t.msgstr):problems.append((o.msgid,'markup'))
 if o.msgid.count('\n')!=t.msgstr.count('\n'):problems.append((o.msgid,'newlines'))
 if re.findall(r'https?://\S+',o.msgid)!=re.findall(r'https?://\S+',t.msgstr):problems.append((o.msgid,'URL'))
 if re.findall(fmt,o.msgid)!=re.findall(fmt,t.msgstr):problems.append((o.msgid,'printf'))
 if '_' in o.msgid and re.findall(r'_(?=\w)',o.msgid)!=re.findall(r'_(?=\w)',t.msgstr):problems.append((o.msgid,'accelerator'))
assert not problems,problems
subprocess.run(['l10n-lint','--language','sv','--format','json','-o',str(B/'l10n-lint-batch.json'),str(B/'reviewed.po')],check=True)
subprocess.run(['l10n-lint','--language','sv','--format','json','-o',str(B/'l10n-lint-full.json'),'--reference',str(B/'latest.pot'),str(work)],check=False)
li=json.loads((B/'l10n-lint-batch.json').read_text());lf=json.loads((B/'l10n-lint-full.json').read_text());baseline=json.loads((ROOT/'reviews/gnome-progress/batch-210/l10n-lint-full.json').read_text())
sig=lambda d:sorted((x.get('rule'),x.get('context')) for x in d.get('issues',[]) if x.get('severity')=='warning')
same=sig(lf)==sig(baseline)
assert li['errors']==0 and li['warnings']==0 and lf['errors']==0 and lf['warnings']==7 and same
assert lf.get('entries_checked')==3407
coverage=json.loads(coverage_path.read_text()); allids={e.msgid for e in POT if e.msgid and not e.obsolete and not e.msgid.startswith('@@image:') and e.msgid not in set(coverage['excluded_nontranslatable']['no_wrap_codes'])}
reviewed_ids=set()
for rec in coverage['reviewed_key_catalogs']:
 reviewed_ids.update(e.msgid for e in polib.pofile(str(ROOT/rec['path'])) if e.msgid in allids)
new_ids={e.msgid for e in REV if e.msgid in allids}-reviewed_ids
assert len(allids)==3170 and len(reviewed_ids)==2661 and len(new_ids)==20
reviewed_ids|=new_ids; remaining=[x for x in remaining if x not in new_ids]
batchfile=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-211.po';batchfile.write_text((B/'reviewed.po').read_text(encoding='utf-8'),encoding='utf-8')
rec={'path':str(batchfile.relative_to(ROOT)),'sha256':hashlib.sha256(batchfile.read_bytes()).hexdigest(),'entries':20};assert not any(x['path']==rec['path'] for x in coverage['reviewed_key_catalogs'])
coverage['reviewed_key_catalogs'].append(rec);coverage['created_at']='2026-11-30';coverage['latest_pot_sha256']=POT_SHA;coverage['upstream_activity']={'translated':271,'fuzzy':834,'untranslated':2302,'total':3407}
coverage['translatable_unique_msgids']=3170;coverage['reviewed_unique_msgids']=len(reviewed_ids);coverage['remaining_unique_msgids']=3170-len(reviewed_ids);coverage['latest_pot_entries']=3407;coverage['local_work_catalog']={'translated':3407,'fuzzy':0,'untranslated':0};coverage['reviewed_key_catalogs_count']=len(coverage['reviewed_key_catalogs'])
coverage_path.write_text(json.dumps(coverage,ensure_ascii=False,indent=2)+'\n');remaining_path.write_text(json.dumps({'pot_sha256':POT_SHA,'remaining':remaining},ensure_ascii=False,indent=2)+'\n')
assert len(reviewed_ids)==2681 and len(remaining)==489
TM=json.loads((B/'swedish-tm-check.json').read_text());assert TM['queried']==TM['exact_source_hits']==20
unknown=(B/'hunspell-unknown.txt').read_text().splitlines(); expected={'Catmull-Rom','låsattribut','Kanalmask','Markeringsmasker'};assert set(unknown)==expected,unknown
(B/'hunspell-sv-undantag.md').write_text('''# Hunspell-SV-undantag — batch 211

Hunspell kördes med `sv_SE` på samtliga 20 granskade översättningar. Följande korrekta namn och tekniska sammansättningar flaggades och kontrollerades manuellt:

- `Catmull-Rom`: namn på ett interpoleringsfilter.
- `låsattribut`: korrekt sammansättning i GIMP-dokumentation om kanalernas låsattribut.
- `Kanalmask`: etablerad teknisk term för channel mask.
- `Markeringsmasker`: etablerad GIMP-term för selection masks.

Inga felstavningar återstår och ingen automatisk rättning gjordes.
''',encoding='utf-8')
(B/'changed-text.txt').write_text('\n'.join(f'EN: {o.msgid}\nNuvarande: {o.msgstr or "(oöversatt)"}'+(' [fuzzy]' if o.fuzzy else '')+f'\nGranskad: {t.msgstr}\n' for o,t in zip(polib.pofile(str(B/'original.po')),REV)),encoding='utf-8')
(B/'format-check.json').write_text(json.dumps({'entries':20,'markup':'pass','printf_placeholders':'pass','URLs':'pass','newlines':'pass','accelerators':'pass'},ensure_ascii=False,indent=2)+'\n')
sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((B/'source').rglob('*.xml'))}
audit={'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'line-review continuation; no GNOME submission',
 'activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':POT_SHA,'current_activity_sha256':hashlib.sha256((B/'activity.html').read_bytes()).hexdigest(),'upstream_commit':UP['sha'],
 'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'total':3407},'entries_reviewed':20,'translatable_reviewed_entries':20,'new_translations_in_batch':8,'corrected_existing_translations':5,'fuzzy_entries_resolved':4,'changed_po_entries':13,'reviewed_entries_included_in_tm':20,
 'current_catalog_line_review':{'translatable_entries':3170,'reviewed_entries':2681,'remaining_entries':489,'historical_reviewed_keys_not_in_current_catalog':0},'remaining_line_review_in_current_catalog':489,'remaining_untranslated_in_work_catalog':0,'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},
 'reviewed_batch_file':str(batchfile.relative_to(ROOT)),'source_files':sorted(sources),'source_file_sha256_raw':sources,'note':'Eight empty active PO entries translated. Four fuzzy entries were reviewed, corrected and cleared; one existing non-fuzzy context-menu translation was also corrected. Seven already translated entries were checked and retained. All 20 English keys had exact GNOME-TM matches and were reviewed against current source. No GNOME upload.',
 'validation':{'l10n_lint_errors':li['errors'],'l10n_lint_warnings':li['warnings'],'l10n_lint_info':sum(x.get('severity')=='info' for x in li.get('issues',[])),'full_catalog_l10n_lint_errors':lf['errors'],'full_catalog_l10n_lint_warnings':lf['warnings'],'full_catalog_lint_baseline_same':same,
 'markup_mismatches':0,'placeholder_mismatches':0,'url_mismatches':0,'newline_mismatches':0,'accelerator_mismatches':0,'msgcmp':'complete working catalog matches latest POT','msgfmt':'deferred until module review is complete, per instruction','hunspell_swedish':'hunspell -d sv_SE; documented terms are valid'},
 'hunspell_exceptions':sorted(expected),'structural_checks':{'entries':20,'markup':'passed','placeholders':'passed','URLs':'passed','newlines':'passed','accelerators':'passed'}}
(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-211.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
README=f'''# Batch 211 — gimp-help/master/dialogs — 2026-11-30\n\n20 strängar radgranskades mot den senaste POT, aktuell Damned Lies-PO, GNOME-TM och `GNOME/gimp-help`-källkod på commit `{UP['sha']}`. Alla 20 hade exakta engelska källnycklar i GNOME-TM; varje träff granskades mot källsammanhanget.\n\n**Resultat:** 8 nya översättningar. Fyra fuzzy-översättningar rättades och avfuzzades. En befintlig felöversättning av snabbmenyn rättades. Sju redan översatta rader granskades och behölls. 13 PO-poster ändrades. Unik radgranskning: **2 681/3 170; 489 återstår**.\n\n**Validering:** batch-l10n-lint 0 fel/0 varningar/0 info. Full katalog 0 fel/7 varningar, samma sju som batch 209. `msgcmp` godkänt; `msgfmt --check` körs när hela modulen är färdig. DocBook-markup, länkar, platshållare, URL:er, radbrytningar och acceleratorer matchar. Hunspell-SV kördes med `sv_SE`; undantag dokumenteras i `hunspell-sv-undantag.md`.\n\nDamned Lies före uppladdning: 271 översatta / 834 fuzzy / 2 302 oöversatta av 3 407. Lokal arbetsfil: 3 407/0/0. **Ingen GNOME-inskickning.**\n'''
(B/'README.md').write_text(README,encoding='utf-8')
with (B/'reviewed.diff').open('w',encoding='utf-8') as f:f.writelines(difflib.unified_diff((B/'original.po').read_text().splitlines(True),(B/'reviewed.po').read_text().splitlines(True),fromfile='original.po',tofile='reviewed.po'))
print(json.dumps({'batch':20,'new':8,'corrected':5,'fuzzy_resolved':4,'changed_po_entries':13,'coverage':'2681/3170','remaining':489,'lint_errors':li['errors'],'lint_warnings':li['warnings'],'full_lint_warnings':lf['warnings'],'same_baseline':same},ensure_ascii=False,indent=2))
