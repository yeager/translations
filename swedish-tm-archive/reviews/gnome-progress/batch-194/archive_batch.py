from pathlib import Path
from babel.messages.pofile import read_po
from babel.messages.catalog import Catalog
from babel.messages.pofile import write_po
import json,hashlib,shutil,difflib
root=Path.cwd();archive=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning')
module=archive/'gimp-help/master/dialogs';batch=module/'batch-194';batch.mkdir(parents=True,exist_ok=True)
bdir=root/'reviews/gnome-progress/batch-194';evidence=bdir/'gimp-help-master-dialogs-2026-11-30-batch-194'
for name in ['original.po','reviewed.po','keys.txt','changed-text.txt','histogram-dialog.xml','heif-avif-common-options.xml','gradient-editor-dialog.xml','gradient-dialog.xml','gimp.master.sv.po','latest.pot','activity.html','l10n-lint.json','hunspell-sv-okanda.txt']:
 shutil.copy2(evidence/name,batch/name)
shutil.copy2(bdir/'l10n-lint-full-catalog.json',batch/'l10n-lint-full-catalog.json')
original=(batch/'original.po').read_text();reviewed=(batch/'reviewed.po').read_text()
(batch/'batch.diff').write_text(''.join(difflib.unified_diff(original.splitlines(True),reviewed.splitlines(True),fromfile='original.po',tofile='reviewed.po')))
(batch/'README.md').write_text('''# Batch 194 — gimp-help/master/dialogs — 2026-11-30\n\n20 strängar vid slutet av histogramdialogen, i exportalternativ och i gradientredigeraren radgranskades mot senaste POT, GIMP:s svenska gränssnittskatalog och aktuella DocBook-källor. Tio befintliga felöversättningar rättades: histogramknappsetiketter, pixelformat-/metadataetiketter, förgrunds-/bakgrundsfärg och gradientkommandot. 0 nya översättningar. Buntens l10n-lint: 0 fel/0 varningar/0 info. Full katalog: 0 fel/7 befintliga varningar. `msgcmp` mot senaste POT och `msgfmt --check --check-format` passerar. Markup och platshållare matchar. Hunspell-SV flaggade endast `Exif` och `XMP`, standardiserade metadataformat som dokumenteras nedan. Ingen GNOME-inskickning.\n''')
(batch/'hunspell-sv-undantag.md').write_text('''# Hunspell-SV-undantag — batch 194\n\n- `Exif`: etablerat namn på metadataformatet.\n- `XMP`: etablerat namn på metadataformatet.\n''')
# current complete reviewed PO and diff are already aligned to the same POT; refresh their snapshots.
shutil.copy2(root/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po',module/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(bdir/'dialogs.master.pot',module/'latest-2026-11-30.pot')
shutil.copy2(bdir/'activity.html',module/'latest-activity-2026-11-30.html')
full0=(module/'gimp-help.master.dialogs.sv.original.po').read_text(errors='replace').splitlines(True)
full1=(module/'gimp-help.master.dialogs.sv.reviewed.po').read_text(errors='replace').splitlines(True)
(module/'gimp-help.master.dialogs.sv.review.diff').write_text(''.join(difflib.unified_diff(full0,full1,fromfile='original.po',tofile='reviewed.po')))
# TM import source
rootbatch=root/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-194.po';shutil.copy2(batch/'reviewed.po',rootbatch)
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
audit={'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'line-review continuation; no GNOME submission','activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':sha(bdir/'dialogs.master.pot'),'current_activity_sha256':sha(bdir/'activity.html'),'upstream_activity':{'trans':271,'fuzzy':834,'untrans':2302},'entries_reviewed':20,'new_translations_in_batch':0,'corrected_existing_translations':10,'fuzzy_entries_resolved':0,'reviewed_entries_included_in_tm':20,'current_catalog_line_review':{'translatable_entries':3172,'reviewed_entries':2804,'remaining_entries':368,'historical_reviewed_keys_not_in_current_catalog':210},'remaining_untranslated_in_work_catalog':0,'remaining_line_review_in_current_catalog':368,'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},'reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-194.po','source_files':['histogram-dialog.xml','heif-avif-common-options.xml','gradient-editor-dialog.xml','gradient-dialog.xml','gimp.master.sv.po'],'source_file_sha256_raw':{n:sha(batch/n) for n in ['histogram-dialog.xml','heif-avif-common-options.xml','gradient-editor-dialog.xml','gradient-dialog.xml','gimp.master.sv.po']},'note':'Reviewed 20 histogram, export and gradient editor strings against latest POT, current GIMP Swedish UI and upstream DocBook. Corrected ten existing translations; no new translations. No GNOME submission.','validation':{'l10n_lint_errors':0,'l10n_lint_warnings':0,'l10n_lint_info':0,'full_catalog_l10n_lint_errors':0,'full_catalog_l10n_lint_warnings':7,'placeholder_mismatches':0,'markup_mismatches':0,'nontext_entity_mismatches':0,'linebreak_mismatches':0,'msgcmp':'complete working catalog matches latest POT','msgfmt':'msgfmt --check --check-format passed on complete working catalog','hunspell_swedish':'ran on changed translations; Exif and XMP documented as proper metadata format names'},'hunspell_exceptions':['Exif: established metadata format name','XMP: established metadata format name'],'structural_checks':{'markup':20,'nontext_entities':0,'printf_placeholders':0,'named_placeholders':0,'linebreaks':20,'keycap_sequence':0}}
(root/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-194.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
# index
idx=archive/'index.json';data=json.loads(idx.read_text())
for e in data['reviews']:
 if e.get('path')=='gimp-help/master/dialogs' and e.get('branch')=='master' and e.get('module','').startswith('gimp-help'):
  e['date']='2026-11-30';e['latest_pot']='latest-2026-11-30.pot';e['verified_current_pot']=True;e['change_count']=141
  e['note']='Senaste POT 2026-11-30: 3 407 poster; Damned Lies 271/834/2 302. Lokal arbetsfil 3 407/0/0. 2 804 av 3 172 översättningsbara poster radgranskade; 368 återstår. Batch 147–149 och 151–194 har granskat 940 strängar och rättat 141 befintliga texter; inga nya översättningar. Batch 194: l10n-lint 0 fel/0 varningar/0 info; hel katalog 0 fel/7 befintliga varningar; msgcmp, msgfmt och markupkontroller godkända. Ingen GNOME-inskickning.'
  break
else:raise SystemExit('index row not found')
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
# module report
rp=module/'README.md';text=rp.read_text().replace('2 784 av 3 172','2 804 av 3 172').replace('151–193 har granskat 920 poster; 131 befintliga','151–194 har granskat 940 poster; 141 befintliga').replace('388 poster återstår','368 poster återstår').replace('senast `batch-193/`','senast `batch-194/`')
text+='\n## Batch 194 — 2026-11-30\n\n20 strängar i histogram-, export- och gradientdialogerna radgranskades mot senaste POT och upstream-källor. Tio befintliga översättningar rättades; 0 nya översättningar. Buntens l10n-lint: 0 fel/0 varningar/0 info. Full katalog: 0 fel/7 befintliga varningar. `msgcmp`, `msgfmt --check --check-format` och markupkontroller godkända. Hunspell-undantag för Exif och XMP dokumenterade. 2 804/3 172 poster radgranskade; 368 återstår. Ingen GNOME-inskickning.\n'
rp.write_text(text)
# sync report source tree
local=Path('/home/yeager/Dokument/ChatGPT/l10n/translations/GNOME-granskning');shutil.copy2(idx,local/'index.json')
ld=local/'gimp-help/master/dialogs'
for name in ['README.md','gimp-help.master.dialogs.sv.reviewed.po','gimp-help.master.dialogs.sv.review.diff','latest-2026-11-30.pot','latest-activity-2026-11-30.html']:
 shutil.copy2(module/name,ld/name)
shutil.copytree(batch,ld/'batch-194',dirs_exist_ok=True)
