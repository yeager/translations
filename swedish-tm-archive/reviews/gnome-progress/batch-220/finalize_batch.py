from pathlib import Path
import json, hashlib, re, subprocess, xml.etree.ElementTree as ET, difflib
import polib
ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-220'
POT=polib.pofile(str(B/'latest.pot')); OFF=polib.pofile(str(B/'latest.sv.po')); REV=polib.pofile(str(B/'reviewed.po'))
potsha=hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest()
assert potsha=='b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f'
branch=json.loads((B/'upstream-branch.json').read_text()); assert branch['commit']['id']=='f9e0d91edf99c901a6e61ca793f6c9216cd38fc3'
active=[e for e in OFF if e.msgid and not e.obsolete]; counts={'translated':0,'fuzzy':0,'untranslated':0}
for e in active: counts['fuzzy' if e.fuzzy else 'untranslated' if not e.msgstr and not e.msgstr_plural else 'translated']+=1
assert len(active)==3407 and counts=={'translated':271,'fuzzy':834,'untranslated':2302}
remaining_path=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json'
coverage_path=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json'
remaining=json.loads(remaining_path.read_text())['remaining']; keys=(B/'keys.txt').read_text().splitlines()
assert len(keys)==len(REV)==20 and (keys==remaining[:20] or not set(keys)&set(remaining))
ob={e.msgid:e for e in active}; rb={e.msgid:e for e in REV}
new=sum(not ob[k].msgstr and not ob[k].fuzzy for k in keys)
fuzzy=sum(ob[k].fuzzy for k in keys)
corrected=sum(bool(ob[k].msgstr) and ob[k].msgstr!=rb[k].msgstr for k in keys)
changed=sum(not ob[k].msgstr or ob[k].fuzzy or ob[k].msgstr!=rb[k].msgstr for k in keys)
assert (new,fuzzy,corrected,changed)==(14,5,2,19),(new,fuzzy,corrected,changed)
work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
subprocess.run(['msgcmp',str(work),str(B/'latest.pot')],check=True)
problems=[];fmt=r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[diouxXeEfFgGaAcspn]'
for o,t in zip(polib.pofile(str(B/'original.po')),REV):
 if o.msgid!=t.msgid:problems.append('source key mismatch')
 if re.findall(r'<[^>]+>',o.msgid)!=re.findall(r'<[^>]+>',t.msgstr):problems.append('DocBook markup mismatch')
 if o.msgid.count('\n')!=t.msgstr.count('\n'):problems.append('newline mismatch')
 if re.findall(r'url="([^"]+)"',o.msgid)!=re.findall(r'url="([^"]+)"',t.msgstr):problems.append('URL mismatch')
 if re.findall(fmt,o.msgid)!=re.findall(fmt,t.msgstr):problems.append('printf placeholder mismatch')
assert not problems,problems
li=json.loads((B/'l10n-lint-batch.json').read_text()); lf=json.loads((B/'l10n-lint-full.json').read_text())
assert li['errors']==0 and li['warnings']==0 and lf['errors']==0 and lf['warnings']==6
cov=json.loads(coverage_path.read_text())
allids={e.msgid for e in POT if e.msgid and not e.obsolete and not e.msgid.startswith('@@image:') and e.msgid not in set(cov['excluded_nontranslatable']['no_wrap_codes'])}
reviewed=set(); batchpath='reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-220.po'
for r in cov['reviewed_key_catalogs']:
 if r['path']!=batchpath: reviewed.update(e.msgid for e in polib.pofile(str(ROOT/r['path'])) if e.msgid in allids)
newids={e.msgid for e in REV if e.msgid in allids}-reviewed
assert len(allids)==3170 and len(reviewed)==2841 and len(newids)==20,(len(allids),len(reviewed),len(newids))
remaining=[x for x in remaining if x not in newids]
batchfile=ROOT/batchpath; batchfile.write_text((B/'reviewed.po').read_text())
rec={'path':batchpath,'sha256':hashlib.sha256(batchfile.read_bytes()).hexdigest(),'entries':20}
records=[x for x in cov['reviewed_key_catalogs'] if x['path']==batchpath]
if records: assert len(records)==1; records[0].update(rec)
else: cov['reviewed_key_catalogs'].append(rec)
cov.update({'created_at':'2026-11-30','latest_pot_sha256':potsha,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'total':3407},'reviewed_unique_msgids':2861,'remaining_unique_msgids':309,'local_work_catalog':{'translated':3407,'fuzzy':0,'untranslated':0},'reviewed_key_catalogs_count':len(cov['reviewed_key_catalogs'])})
coverage_path.write_text(json.dumps(cov,ensure_ascii=False,indent=2)+'\n'); remaining_path.write_text(json.dumps({'pot_sha256':potsha,'remaining':remaining},ensure_ascii=False,indent=2)+'\n')
exceptions=['avoptimera','kanalmask','låsattribut','markeringsmasker','replace']
assert set((B/'hunspell-unknown.txt').read_text().splitlines())==set(exceptions)
(B/'format-check.json').write_text(json.dumps({'entries':20,'DocBook_markup':'pass','printf_placeholders':'pass','URLs':'pass','newlines':'pass'},ensure_ascii=False,indent=2)+'\n')
tmx=ET.parse(ROOT/'sv-gnome.tmx').getroot(); units={}
for tu in tmx.findall('.//tu'):
 vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):''.join(x.find('seg').itertext()) if x.find('seg') is not None else '' for x in tu.findall('tuv')}
 if 'en' in vals and 'sv' in vals: units.setdefault(vals['en'],[]).append(vals['sv'])
rows=[]
for o,t in zip(polib.pofile(str(B/'original.po')),REV):
 hits=units.get(o.msgid,[]); rows.append({'source':o.msgid,'tm_suggestions':hits,'reviewed_translation':t.msgstr,'exact_source':bool(hits),'differs_from_all_suggestions':bool(hits and t.msgstr not in hits)})
assert len(rows)==20 and all(x['exact_source'] for x in rows)
TM={'queried':20,'exact_source_hits':20,'reviewed_pairs':20,'unchanged_exact_matches':sum(not x['differs_from_all_suggestions'] for x in rows),'reviewed_improvements_over_tm':sum(x['differs_from_all_suggestions'] for x in rows),'matches':rows}
(B/'swedish-tm-check.json').write_text(json.dumps(TM,ensure_ascii=False,indent=2)+'\n')
(B/'changed-text.txt').write_text(''.join(f'EN: {k}\nNuvarande: {ob[k].msgstr or "(oöversatt)"}'+(' [fuzzy]' if ob[k].fuzzy else '')+f'\nGranskad: {rb[k].msgstr}\n\n' for k in keys if not ob[k].msgstr or ob[k].fuzzy or ob[k].msgstr!=rb[k].msgstr),encoding='utf-8')
with (B/'reviewed.diff').open('w',encoding='utf-8') as f: f.writelines(difflib.unified_diff((B/'original.po').read_text().splitlines(True),(B/'reviewed.po').read_text().splitlines(True),fromfile='original.po',tofile='reviewed.po'))
audit={'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'line-review continuation; no GNOME submission','activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':potsha,'current_activity_sha256':hashlib.sha256((B/'activity.html').read_bytes()).hexdigest(),'upstream_commit':branch['commit']['id'],'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'total':3407},'entries_reviewed':20,'translatable_reviewed_entries':20,'new_translations_in_batch':14,'corrected_existing_translations':2,'fuzzy_entries_resolved':5,'changed_po_entries':19,'reviewed_entries_included_in_tm':20,'translation_memory':{'exact_source_hits':20,'reviewed_pairs':20,'unchanged_exact_matches':TM['unchanged_exact_matches'],'reviewed_improvements_over_tm':TM['reviewed_improvements_over_tm']},'current_catalog_line_review':{'translatable_entries':3170,'reviewed_entries':2861,'remaining_entries':309,'historical_reviewed_keys_not_in_current_catalog':0},'remaining_line_review_in_current_catalog':309,'remaining_untranslated_in_work_catalog':0,'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},'reviewed_batch_file':str(batchfile.relative_to(ROOT)),'source_files':sorted(p.name for p in (B/'source').glob('*.xml')),'note':'Fourteen empty entries were translated; five fuzzy entries were resolved, including two corrections; one correct translation was retained. The Color tag term was corrected to Färgtagg. No GNOME upload.','validation':{'l10n_lint_errors':li['errors'],'l10n_lint_warnings':li['warnings'],'l10n_lint_info':sum(x.get('severity')=='info' for x in li.get('issues',[])),'full_catalog_l10n_lint_errors':lf['errors'],'full_catalog_l10n_lint_warnings':lf['warnings'],'markup_mismatches':0,'placeholder_mismatches':0,'url_mismatches':0,'newline_mismatches':0,'msgcmp':'complete working catalog matches latest POT','msgfmt':'deferred until module review is complete, per instruction','hunspell_swedish':'hunspell -d sv_SE; exceptions documented'},'hunspell_exceptions':exceptions,'structural_checks':{'entries':20,'DocBook_markup':'passed','placeholders':'passed','URLs':'passed','newlines':'passed'}}
previous_audit=ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-220.json'
if previous_audit.exists():
 previous_tm=json.loads(previous_audit.read_text()).get('translation_memory',{})
 for key in ('batch_import','shared_override_updated_generic_entry'):
  if key in previous_tm: audit['translation_memory'][key]=previous_tm[key]
(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-220.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(B/'README.md').write_text(f'''# Batch 220 — gimp-help/master/dialogs — 2026-11-30

20 strängar granskades mot färsk POT och PO från Damned Lies, GNOME-TM och källfiler från `GNOME/gimp-help` master (`{branch['commit']['id']}`). Alla 20 hade exakta TM-träffar; formuleringarna kontrollerades mot aktuell källkontext.

**Resultat:** 14 tomma strängar översattes, 5 fuzzy-poster avfuzzades och 2 fuzzy-översättningar korrigerades. 1 korrekt svensk text behölls. Totalt ändrades 19 PO-poster. “Color tag” rättades till **färgtagg**. Unik radgranskning: **2 861/3 170; 309 återstår**.

**Validering:** batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. `msgcmp` godkänt. DocBook-taggar, platshållare, URL:er och radbrytningar kontrollerade. Hunspell-SV kördes med `sv_SE`; undantag dokumenteras i `hunspell-sv-undantag.md`. `msgfmt --check` körs när hela modulen är klar.

Damned Lies före arbetet: 271 översatta / 834 fuzzy / 2 302 oöversatta av 3 407. Den lokala arbetsfilen har 3 407 översatta, 0 fuzzy och 0 oöversatta. **Ingen GNOME-inskickning.**
''',encoding='utf-8')
print(json.dumps({'new':new,'fuzzy':fuzzy,'corrected':corrected,'changed':changed,'coverage':'2861/3170','remaining':309,'lint_batch':[li['errors'],li['warnings']],'full_lint':[lf['errors'],lf['warnings']],'TM_hits':20},ensure_ascii=False))
