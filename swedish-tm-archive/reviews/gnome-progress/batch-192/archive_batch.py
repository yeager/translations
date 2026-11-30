from pathlib import Path
import json, hashlib, shutil, difflib
from datetime import date
root=Path.cwd(); archive=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning')
module=archive/'gimp-help/master/dialogs'; bsrc=root/'reviews/gnome-progress/batch-192'; bref=bsrc/'gimp-help-master-dialogs-2026-11-30-batch-192'; dest=module/'batch-192'; dest.mkdir(parents=True,exist_ok=True)
# Batch evidence
for name in ['original.po','reviewed.po','import-file-formats.xml','images-dialog.xml','gimp.master.sv.po','latest.pot','activity.html','l10n-lint.json','hunspell-sv-okanda.txt','changed-text.txt','keys.txt']:
 shutil.copy2(bref/name,dest/name)
shutil.copy2(bsrc/'gimp-help-master-dialogs-2026-11-30-batch-192/hunspell-sv-okanda.txt',dest/'hunspell-sv-okanda.txt')
# batch diff
orig=(dest/'original.po').read_text(); rev=(dest/'reviewed.po').read_text()
diff=''.join(difflib.unified_diff(orig.splitlines(True),rev.splitlines(True),fromfile='original.po',tofile='reviewed.po'))
(dest/'batch.diff').write_text(diff)
# full current catalog and current POT/activity snapshots
shutil.copy2(root/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po',module/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(bsrc/'dialogs.master.pot',module/'latest-2026-11-30.pot')
shutil.copy2(bsrc/'activity.html',module/'latest-activity-2026-11-30.html')
orig_full=(module/'gimp-help.master.dialogs.sv.original.po').read_text(errors='replace').splitlines(True)
rev_full=(module/'gimp-help.master.dialogs.sv.reviewed.po').read_text(errors='replace').splitlines(True)
(module/'gimp-help.master.dialogs.sv.review.diff').write_text(''.join(difflib.unified_diff(orig_full,rev_full,fromfile='original.po',tofile='reviewed.po')))
# Batch-level README and Hunspell exceptions
notes='''# Batch 192 — gimp-help/master/dialogs — 2026-11-30\n\n20 rader om PDF- och PostScript-import samt bilddialogen granskades mot aktuell POT och upstream-filerna `import-file-formats.xml` och `images-dialog.xml`. 16 befintliga översättningar rättades, 0 nya översättningar. Bland rättelserna finns PostScript-stavning, PDF-etiketter och instruktionen för begränsningsram. Buntens `l10n-lint`: 0 fel, 0 varningar och 0 info. Full katalog: 0 fel och 7 varningar (befintliga poster utanför bunten). Markupkontroll, `msgcmp` mot senaste POT och `msgfmt --check --check-format` passerar. Hunspell-SV flaggade endast PostScript-termer. Ingen inskickning till GNOME.\n'''
(dest/'README.md').write_text(notes)
(dest/'hunspell-sv-undantag.md').write_text('''# Hunspell-SV-undantag — batch 192\n\n- `PostScript`, `PostScript-bild`, `PostScript-import`: etablerat namn på sidbeskrivningsspråket/formatet; bevaras som egennamn och sammansättningar.\n''')
# root batch artifact used by TM importer
rootbatch=root/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-192.po'
shutil.copy2(dest/'reviewed.po',rootbatch)
# batch audit
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
audit={
 'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs',
 'status':'line-review continuation; no GNOME submission','activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/',
 'latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':sha(bsrc/'dialogs.master.pot'),
 'current_activity_sha256':sha(bsrc/'activity.html'),'upstream_activity':{'trans':271,'fuzzy':834,'untrans':2302},
 'entries_reviewed':20,'new_translations_in_batch':0,'corrected_existing_translations':16,'fuzzy_entries_resolved':0,'reviewed_entries_included_in_tm':20,
 'current_catalog_line_review':{'translatable_entries':3172,'reviewed_entries':2764,'remaining_entries':408,'historical_reviewed_keys_not_in_current_catalog':210},
 'remaining_untranslated_in_work_catalog':0,'remaining_line_review_in_current_catalog':408,
 'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},
 'reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-192.po',
 'source_files':['import-file-formats.xml','images-dialog.xml','gimp.master.sv.po'],
 'source_file_sha256_raw':{x:sha(dest/x) for x in ['import-file-formats.xml','images-dialog.xml','gimp.master.sv.po']},
 'note':'Reviewed 20 PDF/PostScript import and Images dialog strings against latest POT and upstream DocBook. Corrected 16 existing translations; no new translations. No GNOME submission.',
 'validation':{'l10n_lint_errors':0,'l10n_lint_warnings':0,'l10n_lint_info':0,'full_catalog_l10n_lint_errors':0,'full_catalog_l10n_lint_warnings':7,'placeholder_mismatches':0,'markup_mismatches':0,'nontext_entity_mismatches':0,'linebreak_mismatches':0,'msgcmp':'complete working catalog matches latest POT','msgfmt':'msgfmt --check --check-format passed on complete working catalog','hunspell_swedish':'ran on changed translations; only PostScript product/format terms flagged'},
 'hunspell_exceptions':['PostScript: established format name','PostScript-bild and PostScript-import: valid Swedish compounds with proper name'],
 'structural_checks':{'markup':20,'nontext_entities':0,'printf_placeholders':0,'named_placeholders':0,'linebreaks':20,'keycap_sequence':0}
}
Path('reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-192.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
# Update index entry
ip=archive/'index.json'; data=json.loads(ip.read_text())
for e in data['reviews']:
 if e.get('module','').startswith('gimp-help') and e.get('branch')=='master' and e.get('path')=='gimp-help/master/dialogs':
  e['date']='2026-11-30'; e['latest_pot']='latest-2026-11-30.pot';e['verified_current_pot']=True;e['change_count']=122
  e['note']='Senaste POT 2026-11-30: 3 407 poster; Damned Lies 271/834/2 302. Lokal arbetsfil 3 407/0/0. 2 764 av 3 172 översättningsbara poster radgranskade; 408 återstår. Batch 147–149 och 151–192 har granskat 900 strängar och rättat 122 befintliga texter; inga nya översättningar. Batch 192: bunt-lint 0 fel/0 varningar/0 info; hel katalog 0 fel/7 befintliga varningar; msgcmp, msgfmt och markupkontroller godkända. Ingen GNOME-inskickning.'
  break
else: raise SystemExit('GNOME index entry not found')
ip.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
# append module note
readme=module/'README.md'; text=readme.read_text()
text=text.replace('2 744 av 3 172 översättningsbara poster','2 764 av 3 172 översättningsbara poster').replace('428 poster återstår','408 poster återstår').replace('Batch 147–149 och 151–191 har granskat 880 strängar och rättat 106 befintliga texter','Batch 147–149 och 151–192 har granskat 900 strängar och rättat 122 befintliga texter')
text += '\n## Batch 192 — 2026-11-30\n\n20 strängar om PDF-/PostScript-import och bilddialogen granskades mot senaste POT och källfiler. 16 befintliga översättningar rättades; 0 nya översättningar. Buntens l10n-lint: 0 fel/0 varningar/0 info. Full katalog: 0 fel/7 befintliga varningar. `msgcmp`, `msgfmt --check --check-format` och markupkontroller godkända. Hunspell-undantag för `PostScript` och dess sammansättningar dokumenterade. 2 764/3 172 poster radgranskade; 408 återstår. Ingen GNOME-inskickning.\n'
readme.write_text(text)
