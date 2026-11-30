from pathlib import Path
import json,hashlib,re,subprocess,collections,xml.etree.ElementTree as ET
from datetime import datetime,timezone
import polib
R=Path.cwd();B=R/'reviews/gnome-progress/batch-227';potsha=hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest()
assert potsha=='b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f'
upstream=json.loads((B/'upstream-branch.json').read_text());assert upstream['sha']=='f9e0d91edf99c901a6e61ca793f6c9216cd38fc3'
original=polib.pofile(str(B/'original.po'));reviewed=polib.pofile(str(B/'reviewed.po'));latest=polib.pofile(str(B/'latest.sv.po'));keys=(B/'keys.txt').read_text().splitlines();assert len(keys)==20
latest_by={e.msgid:e for e in latest if e.msgid and not e.obsolete};review_by={e.msgid:e for e in reviewed}
new=sum(not latest_by[k].msgstr and not latest_by[k].fuzzy for k in keys);fuzzy=sum(latest_by[k].fuzzy for k in keys);corrected=sum(bool(latest_by[k].msgstr) and latest_by[k].msgstr!=review_by[k].msgstr for k in keys);changed=sum(not latest_by[k].msgstr or latest_by[k].fuzzy or latest_by[k].msgstr!=review_by[k].msgstr for k in keys)
assert (new,fuzzy,corrected,changed)==(19,0,1,20),(new,fuzzy,corrected,changed)
work=R/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po';subprocess.run(['msgcmp',str(work),str(B/'latest.pot')],check=True)
fmt=re.compile(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[diouxXeEfFgGaAcspn]')
for a,b in zip(original,reviewed):
 assert a.msgid==b.msgid and b.msgstr
 assert re.findall(r'<[^>]+>',a.msgid)==re.findall(r'<[^>]+>',b.msgstr),(a.msgid,'markup')
 assert fmt.findall(a.msgid)==fmt.findall(b.msgstr),(a.msgid,'placeholder')
 assert re.findall(r'https?://[^\s<>"\']+',a.msgid)==re.findall(r'https?://[^\s<>"\']+',b.msgstr),(a.msgid,'URL')
 assert a.msgid.count('\n')==b.msgstr.count('\n'),(a.msgid,'newline')
li=json.loads((B/'l10n-lint-batch.json').read_text());lf=json.loads((B/'l10n-lint-full.json').read_text());assert (li['errors'],li['warnings'])==(0,0);assert (lf['errors'],lf['warnings'])==(0,6)
unknown=[re.sub(r'[^\wÅÄÖåäö-]+$','',x) for x in (B/'hunspell-unknown.txt').read_text().splitlines()];exceptions=['CMYK-profil'];assert set(unknown)==set(exceptions),(unknown,exceptions)
fetch=json.loads((B/'fetch-info.json').read_text());covpath=R/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json';cov=json.loads(covpath.read_text());allids={e.msgid for e in polib.pofile(str(B/'latest.pot')) if e.msgid and not e.obsolete and not e.msgid.startswith('@@image:') and e.msgid not in set(cov['excluded_nontranslatable']['no_wrap_codes'])}
reviewed_ids=set()
for rec in cov['reviewed_key_catalogs']:
 if rec['path']!='reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-227.po':reviewed_ids.update(e.msgid for e in polib.pofile(str(R/rec['path'])) if e.msgid in allids)
reviewed_ids.update(s for s in keys if s in allids)
remaining=[s for s in json.loads((R/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json').read_text())['remaining'] if s not in set(keys)]
assert (len(allids),len(reviewed_ids),len(remaining))==(3170,3001,169),(len(allids),len(reviewed_ids),len(remaining))
batchpath='reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-227.po';batchfile=R/batchpath;batchfile.write_text((B/'reviewed.po').read_text());rec={'path':batchpath,'sha256':hashlib.sha256(batchfile.read_bytes()).hexdigest(),'entries':20};cov['reviewed_key_catalogs']=[x for x in cov['reviewed_key_catalogs'] if x['path']!=batchpath]+[rec];cov.update({'created_at':'2026-11-30','latest_pot_sha256':potsha,'upstream_activity':fetch['activity_stats'],'reviewed_unique_msgids':3001,'remaining_unique_msgids':169,'reviewed_key_catalogs_count':len(cov['reviewed_key_catalogs'])});covpath.write_text(json.dumps(cov,ensure_ascii=False,indent=2)+'\n');(R/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json').write_text(json.dumps({'pot_sha256':potsha,'remaining':remaining},ensure_ascii=False,indent=2)+'\n')
# Check TM exact pairs after contextual/terminology review.
tmx=ET.parse(R/'sv-gnome.tmx').getroot();tm_hits=0
for s in keys:
 ok=False
 for tu in tmx.findall('.//tu'):
  vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):x for x in tu.findall('tuv')}
  if 'en' in vals and 'sv' in vals and ''.join(vals['en'].find('seg').itertext())==s and ''.join(vals['sv'].find('seg').itertext())==review_by[s].msgstr:ok=True;tm_hits+=1;break
 assert ok,s
counts=json.loads((B/'tm-counts.json').read_text());assert counts['exact_source_unit_hits']>=20 and tm_hits==20
(B/'swedish-tm-check.json').write_text(json.dumps({'source':'sv-gnome.tmx','exact_source_hits':counts['exact_source_unit_hits'],'reviewed_pairs':20,'matching_suggestion_count':20,'entries_updated':counts['tmx_pairs_updated'],'entries_already_matching':20-counts['tmx_pairs_updated'],'checked':[{'source':e.msgid,'reviewed_translation':e.msgstr,'exact_match':True} for e in reviewed]},ensure_ascii=False,indent=2)+'\n')
manifest=R/'gnome-reviewed-manifest.json';m=json.loads(manifest.read_text());m['generated_at']=datetime.now(timezone.utc).isoformat(timespec='seconds');m['updated_reviewed_pairs']=m.get('updated_reviewed_pairs',0)+counts['po_entries_updated'];m['note']+=' GNOME gimp-help master/dialogs batch 227 reviewed 20 current-POT source strings, correcting paths to the established Swedish term banor.';manifest.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
work_counts=collections.Counter('fuzzy' if e.fuzzy else 'untranslated' if not e.msgstr else 'translated' for e in polib.pofile(str(work)) if e.msgid and not e.obsolete);assert work_counts=={'translated':3407},work_counts
lint_info=sum(x.get('severity')=='info' for x in li.get('issues',[]))
audit={'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'line-review continuation; no GNOME submission','activity_url':fetch['activity_url'],'latest_pot_url':fetch['pot_url'],'latest_pot_sha256':potsha,'current_activity_sha256':fetch['activity_sha256'],'upstream_commit':fetch['upstream_commit'],'upstream_activity':fetch['activity_stats'],'entries_reviewed':20,'translatable_reviewed_entries':20,'new_translations_in_batch':new,'corrected_existing_translations':corrected,'fuzzy_entries_resolved':fuzzy,'changed_po_entries':changed,'reviewed_entries_included_in_tm':20,'translation_memory':{'exact_source_hits':counts['exact_source_unit_hits'],'reviewed_pairs':20,'matching_suggestion_count':20,'entries_updated':counts['tmx_pairs_updated'],'entries_already_matching':20-counts['tmx_pairs_updated']},'current_catalog_line_review':{'translatable_entries':3170,'reviewed_entries':3001,'remaining_entries':169},'remaining_line_review_in_current_catalog':169,'remaining_untranslated_in_work_catalog':0,'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},'reviewed_batch_file':batchpath,'source_files':(B/'source-files.txt').read_text().splitlines(),'validation':{'l10n_lint_errors':li['errors'],'l10n_lint_warnings':li['warnings'],'l10n_lint_info':lint_info,'full_catalog_l10n_lint_errors':lf['errors'],'full_catalog_l10n_warnings':lf['warnings'],'markup_mismatches':0,'placeholder_mismatches':0,'url_mismatches':0,'newline_mismatches':0,'msgcmp':'complete working catalog matches latest POT','msgfmt':'deferred until module review is complete','hunspell_swedish':'hunspell -d sv_SE; exceptions documented'},'hunspell_exceptions':exceptions,'note':'Nineteen empty translations were completed. The existing translation for the paths link was changed from “slingor” to the established GIMP term “banor”. All 20 strings were checked against master source context; no fuzzy entries were present.'}
(R/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-227.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(B/'hunspell-sv-undantag.md').write_text('# Hunspell-SV-undantag — batch 227\n\n`hunspell -d sv_SE` flaggade en korrekt svensk teknisk sammansättning:\n\n- `CMYK-profil`\n',encoding='utf-8')
(B/'README.md').write_text(f'''# Batch 227 — gimp-help/master/dialogs — 2026-11-30

Källa: aktuell POT/PO och aktivitetsdata från Damned Lies samt DocBook-filer från GNOME/gimp-help master (`{fetch['upstream_commit']}`). POT-SHA-256: `{potsha}`. Damned Lies: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407 poster.

**Resultat:** 20 unika strängar radgranskades. 19 tomma poster översattes. En befintlig översättning rättades: *paths* blev den etablerade GIMP-termen *banor* i stället för *slingor*. Ingen fuzzy-post fanns i batchen. Täckning: **3 001/3 170**, **169 återstår**.

**Validering:** batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. `msgcmp` godkänt. DocBook-markup, platshållare, URL:er och radbrytningar passerar. `hunspell -d sv_SE` kördes; undantaget `CMYK-profil` dokumenteras i `hunspell-sv-undantag.md`. `msgfmt --check` skjuts upp tills modulen är helt granskad.

GNOME-TM: {counts['exact_source_unit_hits']} exakta TM-träffar kontrollerades. {counts['tmx_pairs_updated']} TMX-par och {counts['po_entries_updated']} PO-poster uppdaterades efter radgranskning. Ingen GNOME-inskickning.
''',encoding='utf-8')
print(json.dumps({'new':new,'corrected':corrected,'changed':changed,'coverage':'3001/3170','remaining':169,'batch_lint':[li['errors'],li['warnings']],'full_lint':[lf['errors'],lf['warnings']],'TM_hits':counts['exact_source_unit_hits'],'TMX_updates':counts['tmx_pairs_updated']},ensure_ascii=False))
