import json, hashlib, difflib, subprocess, re
from pathlib import Path
from datetime import datetime
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-submit/translations/GNOME-granskning/genius/master/help')
d=base/'batch-2026-12-07'
reviewed=base/'genius.master.help.sv.reviewed.po'; original=base/'genius.master.help.sv.original.po'; baseline=d/'review-baseline-part-89.po'; pot=d/'live-check-003/genius-help.master.pot'; livepo=d/'live-check-003/genius-help.master.sv.po'; source=d/'live-check-003/genius.xml'; activity=d/'live-check-003/activity.html'; tmx=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
# batch and cumulative diffs
rows=json.loads((d/'row-review-part-89.json').read_text())
old=[e for e in polib.pofile(str(baseline)) if not e.obsolete]; new=[e for e in polib.pofile(str(reviewed)) if not e.obsolete]; orig=[e for e in polib.pofile(str(original)) if not e.obsolete]
keys={(e.msgid,e.msgctxt) for e in old}; assert len(old)==len(new)==len(orig)==2466
cumulative=sum(a.msgstr!=b.msgstr for a,b in zip(orig,new))
assert cumulative==757 and sum(r['changed'] for r in rows)==9
# Full and per-batch readable diffs
for path,a,b,labela,labelb in [(base/'genius.master.help.sv.review.diff',orig,new,'Original','Reviewed'),(d/'review-diff-part-89.patch',old,new,'Baseline before batch 89','Reviewed after batch 89')]:
 aa=''.join(e.__unicode__()+'\n\n' for e in a); bb=''.join(e.__unicode__()+'\n\n' for e in b)
 path.write_text(''.join(difflib.unified_diff(aa.splitlines(True),bb.splitlines(True),fromfile=labela,tofile=labelb)),encoding='utf-8')
# Correct previous erroneous cumulative total: measured original-to-review diff.
p88=d.parent/'batch-2026-12-06'/'report-part-88.json'
r88=json.loads(p88.read_text());r88['entries_changed_cumulative']=748;r88['cumulative_count_recalculated_against_original_po']=True;r88['cumulative_count_note']='Corrected from 756 to 748 by counting distinct active msgstr values that differ from genius.master.help.sv.original.po.';p88.write_text(json.dumps(r88,ensure_ascii=False,indent=2)+'\n')
# Capture live check metadata; fetched files are unchanged versus the current source snapshot.
checked='2026-12-06T23:29:29.771753+00:00'
manifest={'checked_at_utc':checked,'component':'genius/master/help','branch':'master','urls':{'activity':'https://l10n.gnome.org/vertimus/genius/master/help/sv/','pot':'https://l10n.gnome.org/POT/genius.master/docs/genius-help.master.pot','po':'https://l10n.gnome.org/POT/genius.master/docs/genius-help.master.sv.po','source':'https://gitlab.gnome.org/GNOME/genius/-/raw/cd4f69c499c3e5714b6d01a23403fbf4df912747/help/C/genius.xml'},'upstream_commit':'cd4f69c499c3e5714b6d01a23403fbf4df912747','pot_entries':len([e for e in polib.pofile(str(pot)) if not e.obsolete]),'pot_sha256':hashlib.sha256(pot.read_bytes()).hexdigest(),'po_sha256':hashlib.sha256(livepo.read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'live_po_statistics':{'translated':2465,'fuzzy':1,'untranslated':0},'active_reservation':False,'activity_page_sha256':hashlib.sha256(activity.read_bytes()).hexdigest()}
(d/'live-check-003').mkdir(exist_ok=True)
(d/'live-check-003'/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
# Hunspell exceptions reviewed manually.
hun=base/'hunspell-undantag.md'; text=hun.read_text(encoding='utf-8'); text += '\n\n## Batch 89 — 2026-12-07\n\n- `ASCIIToString`, `AlphabetToString` — Genius-funktionsnamn som lämnas oförändrade i signaturer.\n- `Hilbertfunktion` — matematisk term för funktion som beskriver dimensionerna i en graderad algebra.\n- `Macaulay-gränsen`, `Macaulayrepresentationen`, `Macaulays` — matematiska sammansättningar och genitivform bildade till Macaulays sats; stavningen följer egennamnet Macaulay.\n'
hun.write_text(text,encoding='utf-8')
# Report
l0=json.loads((d/'l10n-lint-baseline-part-89.json').read_text());l1=json.loads((d/'l10n-lint-reviewed-part-89.json').read_text());unknown=(d/'hunspell-part-89-unknown.txt').read_text().splitlines();tmr=json.loads((d/'tm-update-part-89.json').read_text());gitleaks=json.loads((d/'gitleaks-tmx-part-89.json').read_text() or '[]')
report={'component':'genius/master/help','branch':'master','review_date':'2026-12-07','batch':89,'gnome_activity_url':'https://l10n.gnome.org/vertimus/genius/master/help/sv/','upstream_commit':manifest['upstream_commit'],'pot_sha256':manifest['pot_sha256'],'current_damned_lies_po_sha256':manifest['po_sha256'],'latest_activity_checked':checked,'reviewed_entries_range':'2201–2225','entries_reviewed':25,'semantic_entries_reviewed':12,'technical_entries_reviewed':13,'new_translations':0,'existing_translations_corrected':9,'entries_changed_this_batch':9,'entries_changed_cumulative':cumulative,'reviewed_cumulative':2225,'entries_remaining_for_review':241,'original_file_statistics':{'translated':2466,'fuzzy':0,'untranslated':0},'current_damned_lies_statistics':manifest['live_po_statistics'],'current_damned_lies_state':'Translated','active_reservation':False,'reviewed_file_statistics':{'translated':2466,'fuzzy':0,'untranslated':0},'validation':{'msgcmp':'passed','markup_attributes_urls_inline_values_placeholders_newlines':'passed (25/25)','technical_identifiers':'preserved exactly (13/13)','l10n_lint':'0 errors, 21 warnings versus 22 baseline; 0 new findings and 1 removed; --gtk not used','hunspell_sv':{'unknown_words':unknown,'exceptions_documented':True},'tmx_well_formed':True,'tmx_units':tmr['tmx_units_after_update'],'tmx_gitleaks_findings':len(gitleaks),'msgfmt_check':'deferred until entire PO review is complete'},'source_notes':['MakeSet returns a vector with unique elements, not a set.','SetMinus and Union descriptions now use natural set terminology.','MacaulayBound description specifies the value at degree d+1.','GEL synopsis metavariables vec and alphabet are translated as vektor and alfabet.'],'tm':tmr,'submitted_to_damned_lies':False,'note':'No upload: 241 catalog entries remain to be reviewed.'}
(d/'report-part-89.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'report':str(d/'report-part-89.json'),'cumulative_changes':cumulative,'tmx_sha256':tmr['tmx_sha256'],'live_manifest':str(d/'live-check-003/manifest.json')},ensure_ascii=False))
