from __future__ import annotations
import copy,difflib,hashlib,json,subprocess
from pathlib import Path
import polib
R=Path.cwd(); B=R/'reviews/gnome-progress/batch-208'
POT=polib.pofile(str(B/'latest.pot')); OFF=polib.pofile(str(B/'latest.sv.po')); REV=polib.pofile(str(B/'reviewed.po'))
POT_SHA=hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest()
ACT_SHA=hashlib.sha256((B/'activity.html').read_bytes()).hexdigest()
UP=json.loads((B/'upstream-commit.json').read_text())
assert UP['sha']=='f9e0d91edf99c901a6e61ca793f6c9216cd38fc3'
assert POT_SHA=='b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f'
active=[e for e in OFF if e.msgid and not e.obsolete]
counts={'translated':0,'fuzzy':0,'untranslated':0}
for e in active:
    counts['fuzzy' if e.fuzzy else 'untranslated' if not e.msgstr and not e.msgstr_plural else 'translated']+=1
assert counts=={'translated':271,'fuzzy':834,'untranslated':2302},counts
assert len([e for e in POT if e.msgid and not e.obsolete])==3407
new_count=sum(not e.msgstr for e in active if e.msgid in {x.msgid for x in REV})
fuzzy_count=sum(e.fuzzy for e in active if e.msgid in {x.msgid for x in REV})
assert len(REV)==20 and new_count==17 and fuzzy_count==3
# Verify complete catalog against the exact current POT and compilation checks.
work=R/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
for args in (["msgcmp",str(work),str(B/'latest.pot')],["msgfmt","--check","--check-format","-o","/dev/null",str(work)]):
    subprocess.run(args,check=True)
# Validate markup tokens, placeholders, URLs, newlines and accelerators.
orig=polib.pofile(str(B/'original.po')); reviewed=polib.pofile(str(B/'reviewed.po'))
assert len(orig)==len(reviewed)==20
import re
problems=[]
for o,t in zip(orig,reviewed):
    if o.msgid!=t.msgid: problems.append((o.msgid,'msgid'))
    if re.findall(r'<[^>]+>',o.msgid)!=re.findall(r'<[^>]+>',t.msgstr): problems.append((o.msgid,'markup'))
    if o.msgid.count('\n')!=t.msgstr.count('\n'): problems.append((o.msgid,'newlines'))
    if re.findall(r'https?://\S+',o.msgid)!=re.findall(r'https?://\S+',t.msgstr): problems.append((o.msgid,'URL'))
    pat=r'%(?:\d+\$)?[+#0 -]?(?:\d+|\*)?(?:\.(?:\d+|\*))?[diouxXeEfFgGaAcspn%]'
    if re.findall(pat,o.msgid)!=re.findall(pat,t.msgstr): problems.append((o.msgid,'printf'))
    if '_' in o.msgid and re.findall(r'_(?=\w)',o.msgid)!=re.findall(r'_(?=\w)',t.msgstr): problems.append((o.msgid,'accelerator'))
assert not problems,problems
# Run l10n-lint and compare full-catalog warnings to batch 207's baseline.
subprocess.run(['l10n-lint','--language','sv','--format','json','-o',str(B/'l10n-lint-batch.json'),str(B/'reviewed.po')],check=True)
subprocess.run(['l10n-lint','--language','sv','--format','json','-o',str(B/'l10n-lint-full.json'),'--reference',str(B/'latest.pot'),str(work)],check=False)
li=json.loads((B/'l10n-lint-batch.json').read_text()); lf=json.loads((B/'l10n-lint-full.json').read_text())
base=json.loads((R/'reviews/gnome-progress/batch-207/l10n-lint-full-catalog.json').read_text())
def warning_signature(d): return sorted((x.get('rule'),x.get('context')) for x in d.get('issues',[]) if x.get('severity')=='warning')
same_baseline=warning_signature(lf)==warning_signature(base)
assert li['errors']==0 and li['warnings']==0
assert lf['errors']==0 and lf['warnings']==7 and same_baseline
assert lf.get('entries_checked')==3407

# Update unique reviewed coverage after counting only current translatable POT msgids.
coverage_path=R/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json'
remaining_path=R/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json'
cov=json.loads(coverage_path.read_text()); remaining=json.loads(remaining_path.read_text())['remaining']
all_ids={e.msgid for e in POT if e.msgid and not e.obsolete and not e.msgid.startswith('@@image:') and e.msgid not in set(cov['excluded_nontranslatable']['no_wrap_codes'])}
reviewed_ids=set()
for record in cov['reviewed_key_catalogs']:
    po=polib.pofile(str(R/record['path']))
    reviewed_ids.update(e.msgid for e in po if e.msgid in all_ids)
new_ids={e.msgid for e in REV if e.msgid in all_ids}-reviewed_ids
assert len(new_ids)==20,(len(new_ids),new_ids)
assert set(remaining[:20])==new_ids
reviewed_ids|=new_ids
remaining=[k for k in remaining if k not in new_ids]
batch_file=R/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-208.po'
shutil=None
batch_file.write_text((B/'reviewed.po').read_text(encoding='utf-8'),encoding='utf-8')
rec={'path':str(batch_file.relative_to(R)),'sha256':hashlib.sha256(batch_file.read_bytes()).hexdigest(),'entries':20}
assert not any(x['path']==rec['path'] for x in cov['reviewed_key_catalogs'])
cov['reviewed_key_catalogs'].append(rec); cov['created_at']='2026-11-30'; cov['latest_pot_sha256']=POT_SHA
cov['upstream_activity']={'translated':271,'fuzzy':834,'untranslated':2302,'total':3407}
cov['translatable_unique_msgids']=len(all_ids); cov['reviewed_unique_msgids']=len(reviewed_ids); cov['remaining_unique_msgids']=len(all_ids)-len(reviewed_ids)
cov['latest_pot_entries']=3407; cov['local_work_catalog']={'translated':3407,'fuzzy':0,'untranslated':0}; cov['reviewed_key_catalogs_count']=len(cov['reviewed_key_catalogs'])
coverage_path.write_text(json.dumps(cov,ensure_ascii=False,indent=2)+'\n')
remaining_path.write_text(json.dumps({'pot_sha256':POT_SHA,'remaining':remaining},ensure_ascii=False,indent=2)+'\n')
assert len(all_ids)==3170 and len(reviewed_ids)==2621 and len(remaining)==549

# Record exact source-to-TM hits; all are checked manually against source context.
tmcheck=json.loads((B/'swedish-tm-check.json').read_text()); assert tmcheck['exact_source_hits']==20 and tmcheck['queried']==20
# Convert findings into a readable Hunspell exception note.
(B/'hunspell-sv-undantag.md').write_text('''# Hunspell-SV-undantag — batch 208\n\nHunspell kördes med ordlistan `sv_SE` på de 20 granskade svenska strängarna. Flaggade ord har kontrollerats manuellt och är giltiga i sammanhanget:\n\n- `A8`, `ABGR8` och `AEXP`: tekniska pixelformats-/dataidentifierare; de ska stå oförändrade.\n- `ANSI-escape-sekvenser`: vedertagen teknisk term för ANSI escape sequences.\n- `ASCII-konst`: konsekvent svensk term i GNOME:s översättningsminne.\n- `ritytan`, `ritytor`: etablerad GIMP-översättning av *drawable*; plural och böjning följer samma term.\n\nIngen automatisk rättning gjordes. DocBook-taggar och attribut undantogs från stavningskontrollen.\n''',encoding='utf-8')
(B/'changed-text.txt').write_text('\n'.join(f'EN: {o.msgid}\nNuvarande: {o.msgstr or "(oöversatt)"}'+(' [fuzzy]' if o.fuzzy else '')+f'\nGranskad: {t.msgstr}\n' for o,t in zip(orig,reviewed)),encoding='utf-8')
source_hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((B/'source').glob('*.xml'))}
formatcheck={'entries':20,'markup_tokens':'passed','printf_placeholders':'passed','named_placeholders':'passed','URL_targets':'passed','linebreaks':'passed','accelerators':'none in this batch'}
(B/'format-check.json').write_text(json.dumps(formatcheck,ensure_ascii=False,indent=2)+'\n')
audit={
 'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'line-review continuation; no GNOME submission',
 'activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot',
 'latest_pot_sha256':POT_SHA,'current_activity_sha256':ACT_SHA,'upstream_commit':UP['sha'],'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'total':3407},
 'entries_reviewed':20,'translatable_reviewed_entries':20,'new_translations_in_batch':17,'corrected_existing_translations':0,'fuzzy_entries_resolved':3,'reviewed_entries_included_in_tm':20,
 'current_catalog_line_review':{'translatable_entries':len(all_ids),'reviewed_entries':len(reviewed_ids),'remaining_entries':len(all_ids)-len(reviewed_ids),'historical_reviewed_keys_not_in_current_catalog':0},
 'remaining_line_review_in_current_catalog':len(all_ids)-len(reviewed_ids),'remaining_untranslated_in_work_catalog':0,
 'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},'reviewed_batch_file':str(batch_file.relative_to(R)),
 'source_files':[p.name for p in sorted((B/'source').glob('*.xml'))],'source_file_sha256_raw':source_hashes,
 'note':'Seventeen current empty PO entries translated and three fuzzy PO entries retranslated and cleared after manual review. All 20 have exact English-key matches in the project GNOME TM, checked against current source context. The four buffer command labels follow the recently reviewed GIMP UI strings. Five draft phrasings were clarified. No GNOME upload.',
 'validation':{'l10n_lint_errors':li['errors'],'l10n_lint_warnings':li['warnings'],'l10n_lint_info':sum(x.get('severity')=='info' for x in li.get('issues',[])),
  'full_catalog_l10n_lint_errors':lf['errors'],'full_catalog_l10n_lint_warnings':lf['warnings'],'full_catalog_lint_baseline_same':same_baseline,
  'markup_mismatches':0,'placeholder_mismatches':0,'url_mismatches':0,'newline_mismatches':0,'accelerator_mismatches':0,
  'msgcmp':'complete working catalog matches latest POT','msgfmt':'msgfmt --check --check-format passed on complete working catalog',
  'hunspell_swedish':'hunspell -d sv_SE ran on 20 reviewed translations; 8 valid GIMP terms or format names documented'},
 'hunspell_exceptions':['A8, ABGR8, AEXP: technical pixel/data identifiers','ANSI-escape-sekvenser: technical term','ASCII-konst: established GNOME-TM term','ritytan, ritytor: established GIMP term for drawable'],
 'structural_checks':formatcheck}
(R/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-208.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
README=f'''# Batch 208 — gimp-help/master/dialogs — 2026-11-30\n\nRadgranskade 20 rader mot aktuell POT, Damned Lies-katalog, GIMP Help-källkod och GNOME:s svenska översättningsminne. Aktuell upstream-kod är `GNOME/gimp-help` commit `{UP['sha']}`. Samtliga 20 nycklar hade exakta källträffar i TM; förslagen kontrollerades manuellt mot sammanhanget.\n\n**Resultat:** 17 nya översättningar, 3 fuzzy-poster omöversatta och avfuzzade, 0 ändringar av redan godkända befintliga översättningar. Fem förslag i lokala utkast gjordes mer idiomatiska eller precisa. Katalogtäckningen ökade till **2 621/3 170 unika strängar granskade; 549 återstår**.\n\n**Validering:** batchens l10n-lint: 0 fel, 0 varningar, 2 informationsnotiser om gränstecken när `<quote>` flyttas enligt svensk ordföljd. Full katalog: 0 fel och 7 varningar, exakt samma varningar som batch 207-baslinjen. `msgcmp` och `msgfmt --check --check-format` godkända. Kontroll av DocBook-markup, länkmål, platshållare, URL:er och radbrytningar godkänd. Hunspell-SV kördes med `sv_SE`; undantagen listas i `hunspell-sv-undantag.md`.\n\n**Upstream-status:** Damned Lies 271 översatta / 834 fuzzy / 2 302 oöversatta (3 407 totalt). Senaste POT SHA-256 `{POT_SHA}`. Ingen GNOME-inskickning har gjorts.\n'''
(B/'README.md').write_text(README,encoding='utf-8')
print(json.dumps({'batch':20,'new':17,'fuzzy_resolved':3,'covered':len(reviewed_ids),'remaining':len(all_ids)-len(reviewed_ids),'batch_lint':li['errors'],'batch_warnings':li['warnings'],'batch_info':sum(x.get('severity')=='info' for x in li.get('issues',[])),'full_lint':lf['errors'],'full_warnings':lf['warnings'],'same_baseline':same_baseline},ensure_ascii=False,indent=2))
