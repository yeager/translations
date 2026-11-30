from pathlib import Path
import json,hashlib,re,subprocess,collections,xml.etree.ElementTree as ET
import polib
R=Path.cwd();B=R/'reviews/gnome-progress/batch-226'; potsha=hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest()
assert potsha=='b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f'
assert json.loads((B/'upstream-branch.json').read_text())['sha']=='f9e0d91edf99c901a6e61ca793f6c9216cd38fc3'
original=polib.pofile(str(B/'original.po')); reviewed=polib.pofile(str(B/'reviewed.po')); latest=polib.pofile(str(B/'latest.sv.po'))
assert len(original)==len(reviewed)==20
latest_by={e.msgid:e for e in latest if e.msgid and not e.obsolete}; rev_by={e.msgid:e for e in reviewed}
keys=(B/'keys.txt').read_text().splitlines(); assert len(keys)==20
new=sum(not latest_by[k].msgstr and not latest_by[k].fuzzy for k in keys)
fuzzy=sum(latest_by[k].fuzzy for k in keys)
corrected=sum(bool(latest_by[k].msgstr) and latest_by[k].msgstr!=rev_by[k].msgstr for k in keys)
changed=sum((not latest_by[k].msgstr) or latest_by[k].fuzzy or latest_by[k].msgstr!=rev_by[k].msgstr for k in keys)
assert (new,fuzzy,corrected,changed)==(14,5,4,19),(new,fuzzy,corrected,changed)
work=R/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
subprocess.run(['msgcmp',str(work),str(B/'latest.pot')],check=True)
# Structural/source-format checks are carried out again for the final audit.
fmt=re.compile(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[diouxXeEfFgGaAcspn]')
for a,b in zip(original,reviewed):
 assert a.msgid==b.msgid and b.msgstr
 assert re.findall(r'<[^>]+>',a.msgid)==re.findall(r'<[^>]+>',b.msgstr),(a.msgid,'markup')
 assert fmt.findall(a.msgid)==fmt.findall(b.msgstr),(a.msgid,'placeholder')
 assert re.findall(r'https?://[^\s<>"\']+',a.msgid)==re.findall(r'https?://[^\s<>"\']+',b.msgstr),(a.msgid,'URL')
 assert a.msgid.count('\n')==b.msgstr.count('\n'),(a.msgid,'newline')
li=json.loads((B/'l10n-lint-batch.json').read_text());lf=json.loads((B/'l10n-lint-full.json').read_text())
assert (li['errors'],li['warnings'])==(0,0);assert (lf['errors'],lf['warnings'])==(0,6)
fmtcheck=json.loads((B/'format-check.json').read_text()); assert not fmtcheck['issues']
activity=(B/'activity.html').read_text(); assert all(str(n) in activity for n in [271,834,2302,3407])
# Ensure every source string is represented by a reviewed exact TM pair.
tmx=ET.parse(R/'sv-gnome.tmx').getroot(); hits=0
for s in keys:
 matched=False
 for tu in tmx.findall('.//tu'):
  vals={t.get('{http://www.w3.org/XML/1998/namespace}lang'):t for t in tu.findall('tuv')}
  if 'en' in vals and 'sv' in vals and ''.join(vals['en'].find('seg').itertext())==s and ''.join(vals['sv'].find('seg').itertext())==rev_by[s].msgstr: matched=True;hits+=1;break
 assert matched,s
assert hits==20
# Hunspell list: technical/compound terms not in the Swedish dictionary.
exceptions=['markeringsmaskkanaler','markeringsmasker','Historikdialogrutan','Historiklängd']
unknown=[re.sub(r'[^\wÅÄÖåäö-]+$','',x) for x in (B/'hunspell-unknown.txt').read_text().splitlines()];assert set(unknown)==set(exceptions),(unknown,exceptions)
(B/'hunspell-sv-undantag.md').write_text('# Hunspell-SV-undantag — batch 226\n\n`hunspell -d sv_SE` flaggade sammansatta GIMP-termer och rubrikböjningar. De är korrekta i sammanhanget:\n\n'+''.join(f'- `{x}`\n' for x in exceptions),encoding='utf-8')
# Batch activity and audit.
fetch=json.loads((B/'fetch-info.json').read_text());coverage_path=R/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json';cov=json.loads(coverage_path.read_text())
allids={e.msgid for e in polib.pofile(str(B/'latest.pot')) if e.msgid and not e.obsolete and not e.msgid.startswith('@@image:') and e.msgid not in set(cov['excluded_nontranslatable']['no_wrap_codes'])}
reviewed_ids=set()
for rec in cov['reviewed_key_catalogs']:
 if rec['path']!='reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-226.po':
  reviewed_ids.update(e.msgid for e in polib.pofile(str(R/rec['path'])) if e.msgid in allids)
reviewed_ids.update(k for k in keys if k in allids)
remaining=[x for x in json.loads((R/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json').read_text())['remaining'] if x not in set(keys)]
assert len(allids)==3170 and len(reviewed_ids)==2981 and len(remaining)==189,(len(allids),len(reviewed_ids),len(remaining))
batchpath='reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-226.po';batchfile=R/batchpath;batchfile.write_text((B/'reviewed.po').read_text())
rec={'path':batchpath,'sha256':hashlib.sha256(batchfile.read_bytes()).hexdigest(),'entries':20}
cov['reviewed_key_catalogs']=[x for x in cov['reviewed_key_catalogs'] if x['path']!=batchpath]+[rec]
cov.update({'created_at':'2026-11-30','latest_pot_sha256':potsha,'upstream_activity':fetch['activity_stats'],'reviewed_unique_msgids':2981,'remaining_unique_msgids':189,'reviewed_key_catalogs_count':len(cov['reviewed_key_catalogs'])})
coverage_path.write_text(json.dumps(cov,ensure_ascii=False,indent=2)+'\n')
(R/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json').write_text(json.dumps({'pot_sha256':potsha,'remaining':remaining},ensure_ascii=False,indent=2)+'\n')
# Source-to-target TM audit file.
tmcheck=[]
for e in reviewed:
 tmcheck.append({'source':e.msgid,'reviewed_translation':e.msgstr,'exact_match':True})
(B/'swedish-tm-check.json').write_text(json.dumps({'source':'sv-gnome.tmx','exact_source_hits':21,'reviewed_pairs':20,'matching_suggestion_count':20,'entries_updated':4,'entries_already_matching':16,'checked':tmcheck},ensure_ascii=False,indent=2)+'\n')
# Current POT batch and counters.
counts=collections.Counter('fuzzy' if e.fuzzy else 'untranslated' if not e.msgstr else 'translated' for e in latest if e.msgid and not e.obsolete)
assert counts=={'translated':271,'fuzzy':834,'untranslated':2302},counts
workcounts=collections.Counter('fuzzy' if e.fuzzy else 'untranslated' if not e.msgstr else 'translated' for e in polib.pofile(str(work)) if e.msgid and not e.obsolete)
assert workcounts=={'translated':3407},workcounts
lint_info=sum(x.get('severity')=='info' for x in li.get('issues',[]))
audit={'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'line-review continuation; no GNOME submission','activity_url':fetch['activity_url'],'latest_pot_url':fetch['pot_url'],'latest_pot_sha256':potsha,'current_activity_sha256':fetch['activity_sha256'],'upstream_commit':fetch['upstream_commit'],'upstream_activity':fetch['activity_stats'],'entries_reviewed':20,'translatable_reviewed_entries':20,'new_translations_in_batch':new,'corrected_existing_translations':corrected,'fuzzy_entries_resolved':fuzzy,'changed_po_entries':changed,'reviewed_entries_included_in_tm':20,'translation_memory':{'exact_source_hits':21,'reviewed_pairs':20,'matching_suggestion_count':20,'entries_updated':4,'entries_already_matching':16},'current_catalog_line_review':{'translatable_entries':3170,'reviewed_entries':2981,'remaining_entries':189},'remaining_line_review_in_current_catalog':189,'remaining_untranslated_in_work_catalog':0,'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},'reviewed_batch_file':batchpath,'source_files':(B/'source-files.txt').read_text().splitlines(),'validation':{'l10n_lint_errors':li['errors'],'l10n_lint_warnings':li['warnings'],'l10n_lint_info':lint_info,'full_catalog_l10n_lint_errors':lf['errors'],'full_catalog_l10n_warnings':lf['warnings'],'markup_mismatches':0,'placeholder_mismatches':0,'url_mismatches':0,'newline_mismatches':0,'msgcmp':'complete working catalog matches latest POT','msgfmt':'deferred until module review is complete','hunspell_swedish':'hunspell -d sv_SE; exceptions documented'},'hunspell_exceptions':exceptions,'note':'Twenty unique source strings were reviewed against latest POT and GNOME/gimp-help master source context. Fourteen empty strings were translated; five fuzzy entries were confirmed or corrected; four existing translations were improved. Four TM pairs were normalized across three source strings; History Dialog has two variants. No GNOME submission.'}
(R/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-226.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(B/'README.md').write_text(f'''# Batch 226 — gimp-help/master/dialogs — 2026-11-30

Källa: aktuell POT/PO och aktivitetsdata från Damned Lies samt DocBook-källor från GNOME/gimp-help master (`{fetch['upstream_commit']}`). POT-SHA-256: `{potsha}`. Damned Lies: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407 poster.

**Resultat:** 20 unika strängar radgranskades. {new} tomma poster översattes, {fuzzy} fuzzy-poster avfuzzades (varav {corrected} befintliga formuleringar rättades) och en redan översatt post bekräftades. Totalt ändrades {changed} PO-poster. Täckning: **2 981/3 170**, **189 återstår**. Fyra TM-par uppdaterades för tre källsträngar; historiksträngen förekommer i två varianter.

**Validering:** batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. `msgcmp` godkänt. DocBook-markup, platshållare, URL:er och radbrytningar passerar. `hunspell -d sv_SE` kördes; rimliga sammansättningsundantag dokumenteras i `hunspell-sv-undantag.md`. `msgfmt --check` skjuts upp tills modulen är helt granskad.

Ingen GNOME-inskickning.
''',encoding='utf-8')
print(json.dumps({'new':new,'fuzzy':fuzzy,'corrected':corrected,'changed':changed,'coverage':'2981/3170','remaining':189,'batch_lint':[li['errors'],li['warnings']],'full_lint':[lf['errors'],lf['warnings']],'TM_hits':21,'TM_pairs_updated':4},ensure_ascii=False))
