from pathlib import Path
from babel.messages.pofile import read_po
import json,hashlib,shutil,difflib
root=Path.cwd(); archive=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning')
module=archive/'gimp-help/master/dialogs'; batch=module/'batch-195'; batch.mkdir(parents=True,exist_ok=True)
src=root/'reviews/gnome-progress/batch-195'
for name in ['original.po','reviewed.po','keys.txt','reviewed-text.txt','changed-text.txt','latest.pot','activity.html','l10n-lint-batch.json','l10n-lint-full-catalog.json','format-check.json','hunspell-input.txt','hunspell-unknown.txt','hunspell-sv-undantag.md','README.md','gradient-dialog.xml','fonts-dialog.xml','file-xwd-export.xml']:
 shutil.copy2(src/name,batch/name)
original=(batch/'original.po').read_text(); reviewed=(batch/'reviewed.po').read_text()
(batch/'batch.diff').write_text(''.join(difflib.unified_diff(original.splitlines(True),reviewed.splitlines(True),fromfile='original.po',tofile='reviewed.po')))
# Keep root module snapshot and report current to latest review state.
shutil.copy2(root/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po',module/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(src/'latest.pot',module/'latest-2026-11-30.pot'); shutil.copy2(src/'activity.html',module/'latest-activity-2026-11-30.html')
full0=(module/'gimp-help.master.dialogs.sv.original.po').read_text(errors='replace').splitlines(True)
full1=(module/'gimp-help.master.dialogs.sv.reviewed.po').read_text(errors='replace').splitlines(True)
(module/'gimp-help.master.dialogs.sv.review.diff').write_text(''.join(difflib.unified_diff(full0,full1,fromfile='original.po',tofile='reviewed.po')))
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
audit={'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'line-review continuation; no GNOME submission','activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':sha(src/'latest.pot'),'current_activity_sha256':sha(src/'activity.html'),'upstream_activity':{'trans':271,'fuzzy':834,'untrans':2302,'total':3407},'entries_reviewed':20,'translatable_reviewed_entries':19,'new_translations_in_batch':0,'corrected_existing_translations':0,'fuzzy_entries_resolved':0,'reviewed_entries_included_in_tm':19,'current_catalog_line_review':{'translatable_entries':3172,'reviewed_entries':2824,'remaining_entries':348,'historical_reviewed_keys_not_in_current_catalog':210},'remaining_untranslated_in_work_catalog':0,'remaining_line_review_in_current_catalog':348,'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},'reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-195-tm.po','source_files':['gradient-dialog.xml','fonts-dialog.xml','file-xwd-export.xml'],'note':'20 entries reviewed against current POT and source. 19 translatable entries; one exact CSS code sample is nontranslatable and no-wrap. Existing translations are correct; no edits. No GNOME submission.','validation':{'l10n_lint_errors':0,'l10n_lint_warnings':1,'l10n_lint_info':2,'l10n_lint_exception':'CSS code sample is identical source and target; percent tokens are code, not prose','full_catalog_l10n_lint_errors':0,'full_catalog_l10n_lint_warnings':7,'placeholder_mismatches':0,'markup_mismatches':0,'newline_mismatches':0,'msgcmp':'complete working catalog matches latest POT','msgfmt':'msgfmt --check --check-format passed on complete working catalog','hunspell_swedish':'ran on the reviewed batch; XML element names, technical identifiers and product/format names documented'},'hunspell_exceptions':['DocBook elements and identifiers: menuchoice, guimenu, guisubmenu, guimenuitem, link, quote, linkend, tab-menus, placeholder-1','dockningsbar and flikmenyknappen: Swedish inflected UI terms','POV-Ray, XWD, XPM, xwd: product or format names'],'structural_checks':{'entries':20,'markup_placeholders_newlines':'passed'}}
(root/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-195.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
# module summary
rp=module/'README.md'; txt=rp.read_text(); txt=txt.replace('2 804 av 3 172','2 824 av 3 172').replace('368 poster återstår','348 poster återstår').replace('151–194 har granskat 940 strängar och rättat 141 befintliga texter; inga nya översättningar.','151–195 har granskat 960 katalogposter (19 översättningsbara i batch 195) och rättat 141 befintliga texter; inga nya översättningar i batch 195.').replace('Batch 194: l10n-lint 0 fel/0 varningar/0 info; hel katalog 0 fel/7 befintliga varningar;','Batch 195: l10n-lint 0 fel/1 dokumenterad kodvarning/2 informationsnotiser; hel katalog 0 fel/7 befintliga varningar;')
txt+='\n## Batch 195 — 2026-11-30\n\n20 katalogposter granskades (19 översättningsbara textposter och en oförändrad CSS-kodsträng). Inga fel hittades; 0 ändringar. Batchens l10n-lint har 0 fel, 1 dokumenterad varning om procenttecken i kod och 2 informationsnotiser. Full katalog: 0 fel och 7 befintliga varningar. `msgcmp`, `msgfmt --check --check-format` och egen markup-/platshållarkontroll passerar. Hunspell-undantag dokumenterade. 2 824/3 172 poster radgranskade; 348 återstår. Ingen GNOME-inskickning.\n'
rp.write_text(txt)
# index row
idx=archive/'index.json'; data=json.loads(idx.read_text())
for e in data['reviews']:
 if e.get('path')=='gimp-help/master/dialogs' and e.get('branch')=='master':
  e['date']='2026-11-30';e['latest_pot']='latest-2026-11-30.pot';e['verified_current_pot']=True;e['change_count']=141
  e['note']='Senaste POT 2026-11-30: 3 407 poster; Damned Lies 271/834/2 302. Lokal arbetsfil 3 407/0/0. 2 824 av 3 172 översättningsbara poster radgranskade; 348 återstår. Batch 147–149 och 151–195 har granskat 960 poster, varav 19 texter i batch 195; 141 befintliga texter har rättats, inga nya översättningar. Batch 195 l10n-lint: 0 fel, 1 dokumenterad kodvarning, 2 infos; hel katalog 0 fel/7 befintliga varningar. msgcmp, msgfmt och markupkontroller godkända. Ingen GNOME-inskickning.'
  break
else: raise SystemExit('index row missing')
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
# Sync to local user-facing report workspace.
local=Path('/home/yeager/Dokument/ChatGPT/l10n/translations/GNOME-granskning'); shutil.copy2(idx,local/'index.json')
ld=local/'gimp-help/master/dialogs'
for name in ['README.md','gimp-help.master.dialogs.sv.reviewed.po','gimp-help.master.dialogs.sv.review.diff','latest-2026-11-30.pot','latest-activity-2026-11-30.html']:
 shutil.copy2(module/name,ld/name)
shutil.copytree(batch,ld/'batch-195',dirs_exist_ok=True)
print('Archived batch 195; indexed 2,824/3,172; 348 remain.')
