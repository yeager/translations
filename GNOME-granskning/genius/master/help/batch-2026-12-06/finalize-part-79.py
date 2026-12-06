import json, hashlib, re, subprocess
from pathlib import Path
from difflib import unified_diff
root=Path('GNOME-granskning/genius/master/help')
b=root/'batch-2026-12-06'
def read(p): return p.read_text(encoding='utf-8')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
reviewed=root/'genius.master.help.sv.reviewed.po'
original=root/'genius.master.help.sv.original.po'
pot=root/'genius.master.help.pot'
base=b/'review-baseline-part-79.po'
(b/'review-diff-part-79.patch').write_text(''.join(unified_diff(base.read_text().splitlines(True),reviewed.read_text().splitlines(True),fromfile='genius.master.help.sv.reviewed.po before batch 79',tofile='genius.master.help.sv.reviewed.po after batch 79')),encoding='utf-8')
(b/'full-review-diff-part-79.patch').write_text(''.join(unified_diff(original.read_text().splitlines(True),reviewed.read_text().splitlines(True),fromfile='genius.master.help.sv.original.po',tofile='genius.master.help.sv.reviewed.po')),encoding='utf-8')
fmt=json.loads(read(b/'format-validation-part-79.json'))
tm=json.loads(read(b/'tm-update-part-79.json'))
# read previous report to carry snapshots and update cumulative counts
prev=json.loads(read(b/'report-part-78.json'))
report={
 'component':'genius/master/help','branch':'master','review_date':'2026-12-06','batch':79,
 'gnome_activity_url':'https://l10n.gnome.org/vertimus/genius/master/help/sv/',
 'upstream_commit':prev['upstream_commit'],'pot_sha256':prev['pot_sha256'],
 'current_damned_lies_po_sha256':prev['current_damned_lies_po_sha256'],'latest_activity_checked':prev['latest_activity_checked'],
 'reviewed_entries_range':'1951–1975','entries_reviewed':25,'semantic_entries_reviewed':9,'technical_entries_reviewed':16,
 'new_translations':0,'existing_translations_corrected':7,'technical_identifiers_restored':0,'entries_changed_this_batch':7,
 'entries_changed_cumulative':689,'reviewed_cumulative':1975,'entries_remaining_for_review':491,
 'original_file_statistics':prev['original_file_statistics'],'current_damned_lies_statistics':prev['current_damned_lies_statistics'],
 'current_damned_lies_state':prev['current_damned_lies_state'],'active_reservation':prev['active_reservation'],
 'reviewed_file_statistics':prev['reviewed_file_statistics'],
 'validation':{'msgcmp':'passed','markup_attributes_urls_inline_values_placeholders_newlines':'passed (25/25)','technical_identifiers':'preserved exactly (16/16)','l10n_lint':'0 errors, 22 warnings unchanged from batch baseline; --gtk not used','hunspell_sv':'Dirichletkärna documented as a mathematical compound','gitleaks_tmx_findings':0,'msgfmt_check':'deferred until entire PO review is complete'},
 'hunspell_exceptions':['Dirichletkärna'],
 'source_notes':['The source documents Bessel functions of the first and second kind; the Swedish descriptions preserve the order parameter and implementation limitation.'],
 'tm':{'semantic_pairs_reviewed':9,'semantic_pairs_verified':9,'pairs_updated':7,'unchanged_pairs':2,'new_pairs':0,'tmx_sha256':sha(Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')),'tmx_commit':'8fd9437d4fc94131367f7c6ae36a1922e3b543eb','pushed_to_main':True},
 'submitted_to_damned_lies':False,'note':'No upload: Genius help remains under line-by-line review; 491 entries remain.'}
(b/'report-part-79.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# Update catalog README headline, progress, and add batch section before existing batch 78
rp=root/'README.md'; s=read(rp)
s=s.replace('Granskade **1 950 av 2 466** katalogposter i följd; **516 återstår**. Batch 78 omfattade posterna 1926–1950: 10 användarsynliga poster granskades (7 rättades, 3 behölls) och 15 tekniska poster kontrollerades och bevarades. Kumulativt skiljer sig **682 katalogposter** från originalfilen.', 'Granskade **1 975 av 2 466** katalogposter i följd; **491 återstår**. Batch 79 omfattade posterna 1951–1975: 9 användarsynliga poster granskades (7 rättades, 2 behölls) och 16 tekniska poster kontrollerades och bevarades. Kumulativt skiljer sig **689 katalogposter** från originalfilen.')
marker='## Batch 78\n'
section='''## Batch 79\n\n- [Batchrapport](batch-2026-12-06/report-part-79.json) · [radgranskning](batch-2026-12-06/row-review-part-79.json) · [rättelser](batch-2026-12-06/review-changes-part-79.json) · [TM-uppdatering](batch-2026-12-06/tm-update-part-79.json) · [validering](batch-2026-12-06/format-validation-part-79.json) · [l10n-lint](batch-2026-12-06/l10n-lint-reviewed-part-79.json) · [Hunspell-okända ord](batch-2026-12-06/hunspell-part-79-unknown.txt) · [TMX Gitleaks-rapport](batch-2026-12-06/gitleaks-tmx-part-79.json) · [radvis diff](batch-2026-12-06/review-diff-part-79.patch) · [baslinje](batch-2026-12-06/review-baseline-part-79.po)\n\nBatch 79 granskade posterna 1951–1975: sju svenska texter rättades, två behölls och 16 tekniska poster bevarades. Totalt 1 975/2 466 rader granskade, 491 återstår och 689 poster skiljer sig från originalet. l10n-lint: 0 fel, 22 oförändrade baslinjevarningar och 0 nya; `--gtk` användes inte. TM uppdaterades med sju par och pushades till `main`: [8fd9437d4fc9](https://github.com/yeager/swedish-tm/commit/8fd9437d4fc94131367f7c6ae36a1922e3b543eb). Gitleaks: 0 fynd. Ingen inlämning eftersom katalogen inte är färdiggranskad.\n\n'''
if '## Batch 79\n' not in s: s=s.replace(marker,section+marker)
rp.write_text(s)
# Update index item
ip=Path('GNOME-granskning/index.json'); data=json.loads(read(ip))
for x in data['reviews']:
 if x.get('module')=='genius' and x.get('path')=='genius/master/help':
  x.update({'reviewed_label':'arbetsfil · 1975/2466 poster granskade','note':'GNOME master; senaste källcommit cd4f69c499c3e5714b6d01a23403fbf4df912747, POT verifierad 2026-12-06T21:54:09+00:00. Batch 79 granskade posterna 1951–1975: 7 svenska texter rättades, 2 semantiska texter behölls och 16 tekniska poster bevarades. Kumulativt 1975/2466 granskade, 491 återstår, 689 ändrade poster. Aktuell Damned Lies-statistik 2465/1/0; ingen aktiv reservation. TM uppdaterad och pushad till main. Ingen inlämning eftersom katalogen inte är färdiggranskad.','change_count':689,'entries_reviewed_this_pass':25,'entries_remaining_for_line_review':491,'entries_reviewed_total':1975,'tmx_units_verified':310166,'latest_review_batch':79,'tmx_commit':'8fd9437d4fc94131367f7c6ae36a1922e3b543eb'})
ip.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
# append daily log note
log=Path('GNOME-granskning/DL-INSKICK-2026-12-06.md'); ls=read(log)
ls += '\n\n## Genius help\n\nGenius help `master` har granskats till och med 1 975/2 466 poster (491 återstår). Ingen uppladdning: katalogen är inte komplett, trots att Damned Lies just nu visar 2 465 översatta, 1 fuzzy och 0 oöversatta.\n'
log.write_text(ls)
# update TM coverage
cp=Path('GNOME-granskning/GNOME-TM-coverage-2026-12-06.json'); cov=json.loads(read(cp)); cov['last_component_update']={'component':'genius/master/help (pågående delgranskning, batch 79)','reviewed_catalog_entries':25,'corrected_catalog_entries':7,'technical_identifier_fixes':0,'new_translations':0,'translatable_pairs_checked':9,'translatable_pairs_verified':9,'metadata_pairs_excluded':0,'project_units_added':0,'project_units_updated':7,'previously_reviewed_targets_updated':0,'missing_reviewed_pairs':0,'tmx_commit':'8fd9437d4fc94131367f7c6ae36a1922e3b543eb','tmx_sha256':report['tm']['tmx_sha256']}; cov['in_progress_catalogs']=49
cp.write_text(json.dumps(cov,ensure_ascii=False,indent=2)+'\n')
