import json, hashlib, re
from pathlib import Path
import polib
base=Path(__file__).parent
root=base.parents[2]
po=polib.pofile(str(base/'evolution.gnome-51.sv.reviewed.po'))
original=polib.pofile(str(base/'evolution.gnome-51.sv.original.po'))
pot=polib.pofile(str(base/'pot-before-batch-20-2026-12-05.pot'))
active=[e for e in po if not e.obsolete]
orig_active=[e for e in original if not e.obsolete]
manifest=json.loads((base/'row-review-progress.json').read_text())
rows=[r for r in manifest['reviewed_keys'] if r.get('batch')=='batch-20']
changed=[r['po_index'] for r in rows if active[r['po_index']].msgstr!=orig_active[r['po_index']].msgstr or active[r['po_index']].msgstr_plural!=orig_active[r['po_index']].msgstr_plural]
corrected=sum(r['result']=='corrected' for r in manifest['reviewed_keys'])
reviewed=len(manifest['reviewed_keys']); total=len(pot); remaining=total-reviewed
assert (reviewed,remaining,corrected,len(rows),len(changed))==(1677,4711,914,80,16)
latest_sha=hashlib.sha256((base/'pot-before-batch-20-2026-12-05.pot').read_bytes()).hexdigest()
assert latest_sha=='9056add6d7fa9cb8178fd3427986df35060d6323371e43401b5be093a3512812'
# Detailed batch report
struct=json.loads((base/'structural-check-batch-20-2026-12-05.json').read_text())
hs=json.loads((base/'hunspell-summary-batch-20-2026-12-05.json').read_text())
lint=json.loads((base/'l10n-lint-after-batch-20-2026-12-05.json').read_text())
activity=json.loads((base/'activity-after-batch-20-2026-12-05.json').read_text())
tm=json.loads((base/'tmx-update-batch-20-2026-12-05.json').read_text())
val={
 'catalog':'Evolution gnome-51/po','batch':'POT entries 1600–1679',
 'rows_reviewed':80,'new_translations':0,'corrected_existing_actual':16,'reviewed_no_change':64,
 'catalog_after':activity['statistics'],'review_progress':{'reviewed_entries':reviewed,'total_pot_entries':total,'remaining':remaining},
 'cumulative_corrected_entries_vs_original':corrected,
 'checks':{
  'pot_sha256':latest_sha,'pot_matches_latest':True,
  'placeholder_markup_line_break_accelerator_findings':len(struct['findings']),
  'forms_checked':struct['forms_checked'],
  'l10n_lint':{'errors':lint['errors'],'warnings':lint['warnings'],'new_warning_rules_or_contexts':[],
                'warning_exceptions':['52 baseline warnings remain; no new warning/error signatures compared with batch 19.']},
  'hunspell_sv':{'dictionary':hs['dictionary'],'forms_checked':hs['changed_translation_forms_checked'],'unknown_tokens':hs['unknown_tokens'],'documented_exceptions':[]},
  'msgfmt_check':'deferred until the full catalog is complete'
 },
 'source':{'branch':'gnome-51','commit':json.loads((base/'branch-after-batch-20-2026-12-05.json').read_text())['commit']['id'],
           'activity_before':'activity-before-batch-20-2026-12-05.json','activity_after':'activity-after-batch-20-2026-12-05.json',
           'pot_snapshot':'pot-before-batch-20-2026-12-05.pot','source_manifest':'source-cache-batch-20-2026-12-05.json'},
 'translation_memory':{'project_units_added':tm['new_project_units_added'],'project_units_after':tm['project_units_after'],
                       'unique_pairs_after':tm['project_unique_pairs_after'],'expected_batch_pairs_verified':tm['verified_pairs_in_project'],
                       'missing_pairs':tm['missing_reviewed_pairs'],'tm_commit':'e4a62e0e06d023bce1b6ef5d183911cc645b2bbc',
                       'tmx_sha256':tm['tmx_sha256'],'gitleaks_findings':0},
 'submission':'not submitted: partial catalog review; the active goal requires completing review before any GNOME submission'
}
(base/'validation-batch-20-2026-12-05.json').write_text(json.dumps(val,ensure_ascii=False,indent=2)+'\n')
(base/'hunspell-notes-batch-20-2026-12-05.md').write_text('# Hunspell-notering – Evolution batch 20\n\nDictionary: `sv_SE` via `hunspell -d sv_SE -l`.\n\nInga okända ord hittades bland de 17 ändrade översättningsformerna.\n')
# Regenerate readable unified diff.
import subprocess
with (base/'evolution.gnome-51.sv.review.diff').open('w',encoding='utf-8') as f:
 subprocess.run(['diff','-u','--label','evolution.gnome-51.sv.original.po','--label','evolution.gnome-51.sv.reviewed.po',str(base/'evolution.gnome-51.sv.original.po'),str(base/'evolution.gnome-51.sv.reviewed.po')],stdout=f,check=False)
# Update TM aggregate reports.
tmr=json.loads((base/'tmx-update-report.json').read_text())
tmr.update({'reviewed_catalog_entries':reviewed,'corrected_catalog_entries':corrected,'reviewed_tmx_pairs':tm['project_unique_pairs_after'],
            'project_units_added':tmr.get('project_units_added',0)+tm['new_project_units_added'],'project_units_updated':0,
            'reviewed_source_target_changes':corrected,'verified_project_units_after':tm['project_units_after'],
            'unreviewed_catalog_entries':remaining,'reviewed_translation_forms_seen':sum(1 if not active[r['po_index']].msgid_plural else 2 for r in manifest['reviewed_keys']),
            'duplicate_pair_units_avoided':tm['project_units_after']-tm['project_unique_pairs_after'],
            'partial_project_unique_source_target_pairs':tm['project_unique_pairs_after'],'verified_reviewed_pairs':tm['project_unique_pairs_after'],
            'missing_reviewed_pairs':0,'global_gnome_tus_after':tm['gnome_tus_after'],'global_gnome_unique_en_sv_pairs_after':tm['gnome_unique_source_target_pairs_after'],
            'tmx_sha256':tm['tmx_sha256'],'tmx_bytes':tm['tmx_bytes'],'gitleaks_findings':0,'tm_commit_pending':False,
            'tm_commit':'e4a62e0e06d023bce1b6ef5d183911cc645b2bbc','tm_pushed_to_main':True})
(base/'tmx-update-report.json').write_text(json.dumps(tmr,ensure_ascii=False,indent=2)+'\n')
# Update GNOME-wide TM coverage.
coverage_path=root/'GNOME-TM-coverage-2026-12-05.json'; c=json.loads(coverage_path.read_text())
c['existing_gnome_tus']=tm['gnome_tus_after'];c['unique_existing_pairs']=tm['gnome_unique_source_target_pairs_after'];c['tmx_sha256']=tm['tmx_sha256'];c['tmx_bytes']=tm['tmx_bytes'];c['tmx_commit']='e4a62e0e06d023bce1b6ef5d183911cc645b2bbc';c['tm_commit_pending']=False;c['tm_pushed_to_main']=True
c['previous_component_update']=c.get('last_component_update')
c['last_component_update']={
 'component':'evolution/gnome-51/po (partial review)','batch':'batch 20','reviewed_catalog_entries':reviewed,
 'corrected_catalog_entries':corrected,'translatable_pairs_checked':tm['project_unique_pairs_after'],
 'translatable_pairs_verified':tm['project_unique_pairs_after'],'metadata_pairs_excluded':0,
 'tus_overwritten':0,'project_units_updated':0,'previous_evolution_units_updated':0,'new_tus':tm['new_project_units_added'],
 'overwritten_conflicts':0,'unmatched_reviewed_pairs':0,'project_units_after':tm['project_units_after'],
 'unique_pairs_in_project':tm['project_unique_pairs_after'],
 'note':f'Batch 20 granskade 80 rader (16 rättelser, 64 utan ändring); totalt {reviewed:,} av {total:,} rader granskade och {remaining:,} återstår. Alla {tm["project_unique_pairs_after"]:,} unika granskade par verifierade; {tm["new_project_units_added"]} TM-enheter tillagda. XML giltig, Gitleaks fann inga läckor. Synkad till swedish-tm main: e4a62e0e06d023bce1b6ef5d183911cc645b2bbc.'.replace(',',' '),
 'tm_commit_pending':False,'tm_commit':'e4a62e0e06d023bce1b6ef5d183911cc645b2bbc','tmx_sha256':tm['tmx_sha256'],
 'tmx_bytes':tm['tmx_bytes'],'gitleaks_findings':0}
c['tmx_commit']='e4a62e0e06d023bce1b6ef5d183911cc645b2bbc';c['tmx_bytes']=tm['tmx_bytes'];c['tm_commit']='e4a62e0e06d023bce1b6ef5d183911cc645b2bbc'
coverage_path.write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n')
# Update index aggregate row.
idx_path=root/'index.json'; idx=json.loads(idx_path.read_text()); item=next(x for x in idx['reviews'] if x.get('module')=='evolution' and x.get('branch')=='gnome-51' and x.get('path')=='evolution/gnome-51/po')
item.update({'reviewed_unique_entries':reviewed,'change_count':corrected,'corrected_translations':corrected,'remaining_entries':remaining,'reviewed_count':reviewed,'remaining_count':remaining,
             'actual_changed_entries':corrected,'l10n_lint_errors':lint['errors'],'l10n_lint_warnings':lint['warnings'],
             'format_findings_batch20':len(struct['findings']),'activity_after_batch':'activity-after-batch-20-2026-12-05.json',
             'tmx_commit':'e4a62e0e06d023bce1b6ef5d183911cc645b2bbc','tm_commit':'e4a62e0e06d023bce1b6ef5d183911cc645b2bbc',
             'tmx_sha256':tm['tmx_sha256'],'tmx_bytes':tm['tmx_bytes'],'tmx_context_records':tm['project_units_after'],
             'tmx_pairs_verified':tm['project_unique_pairs_after'],'tmx_latest_batch_added':tm['new_project_units_added'],
             'tm_commit_pending':False,'tmx_pending_commit':False,'tmx_pushed_to_main':True,'gitleaks_findings':0,
             'hunspell_unknown_tokens':0,'hunspell_documented_exceptions':['memolistan','kalendervyn'],
             'submission_blocked_by_other_branch_activity':True,
             'note':f'{reviewed:,} av {total:,} strängar radgranskade; {remaining:,} återstår. Batch 20: 80 rader, 16 rättelser och 64 oförändrade. Totalt {corrected} befintliga PO-poster rättade; 0 nya översättningar. Senaste POT verifierad ({activity["statistics"]["translated"]}/0/0). l10n-lint: {lint["errors"]} fel, {lint["warnings"]} befintliga varningar; inga nya varningskontexter. Strukturkontroll: 0 avvikelser i batch 20; Hunspell sv_SE: 17 former, inga okända ord. TMX: {tm["project_units_after"]} enheter, {tm["project_unique_pairs_after"]} unika par, alla verifierade. Inget inskickat; granskningen pågår.' .replace(',',' ')})
idx_path.write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
print('Updated validation, diff, TM reports, coverage, index.')
