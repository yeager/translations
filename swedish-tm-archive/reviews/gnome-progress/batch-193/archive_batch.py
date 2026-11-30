from pathlib import Path
from babel.messages.pofile import read_po,write_po
from babel.messages.catalog import Catalog
import json,hashlib,shutil,difflib
root=Path.cwd(); archive=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning')
module=archive/'gimp-help/master/dialogs'; batch=module/'batch-193'; batch.mkdir(parents=True,exist_ok=True)
bdir=root/'reviews/gnome-progress/batch-193'; evidence=bdir/'gimp-help-master-dialogs-2026-11-30-batch-193'
for n in ['original.po','reviewed.po','keys.txt','changed-text.txt','images-dialog.xml','histogram-dialog.xml','gimp.master.sv.po','latest.pot','activity.html','l10n-lint.json','hunspell-sv-okanda.txt']:
 shutil.copy2(evidence/n,batch/n)
shutil.copy2(bdir/'l10n-lint-full-catalog.json',batch/'l10n-lint-full-catalog.json')
orig=(batch/'original.po').read_text();reviewed=(batch/'reviewed.po').read_text()
(batch/'batch.diff').write_text(''.join(difflib.unified_diff(orig.splitlines(True),reviewed.splitlines(True),fromfile='original.po',tofile='reviewed.po')))
(batch/'README.md').write_text('''# Batch 193 — gimp-help/master/dialogs — 2026-11-30\n\n20 strängar i bild- och histogramdialogerna granskades mot senaste POT, GIMP:s svenska gränssnittskatalog och upstream-filerna `images-dialog.xml` och `histogram-dialog.xml`. Nio befintliga översättningar rättades: huvudmenyvägarna, bilddialogens ny-vy-knapp och histogramdialogens etiketter. 0 nya översättningar. Buntens l10n-lint: 0 fel/0 varningar/0 info. Full katalog: 0 fel/7 befintliga varningar. `msgcmp` mot senaste POT och `msgfmt --check --check-format` passerar. Markup och platshållare matchar. Hunspell-SV flaggade `dockningsbar` och `flikmenyknappen`, dokumenterade som korrekta sammansättningar. Ingen GNOME-inskickning.\n''')
(batch/'hunspell-sv-undantag.md').write_text('''# Hunspell-SV-undantag — batch 193\n\n- `dockningsbar`: korrekt avledning av `dockning` med suffixet `-bar`.\n- `flikmenyknappen`: korrekt sammansättning av `flik`, `meny`, `knapp` och bestämd form.\n''')
shutil.copy2(root/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po',module/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(bdir/'dialogs.master.pot',module/'latest-2026-11-30.pot')
shutil.copy2(bdir/'activity.html',module/'latest-activity-2026-11-30.html')
full0=(module/'gimp-help.master.dialogs.sv.original.po').read_text(errors='replace').splitlines(True)
full1=(module/'gimp-help.master.dialogs.sv.reviewed.po').read_text(errors='replace').splitlines(True)
(module/'gimp-help.master.dialogs.sv.review.diff').write_text(''.join(difflib.unified_diff(full0,full1,fromfile='original.po',tofile='reviewed.po')))
# Record this reviewed batch for the TM importer.
rootbatch=root/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-193.po'
shutil.copy2(batch/'reviewed.po',rootbatch)
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
audit={'created_at':'2026-11-30','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'line-review continuation; no GNOME submission','activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':sha(bdir/'dialogs.master.pot'),'current_activity_sha256':sha(bdir/'activity.html'),'upstream_activity':{'trans':271,'fuzzy':834,'untrans':2302},'entries_reviewed':20,'new_translations_in_batch':0,'corrected_existing_translations':9,'fuzzy_entries_resolved':0,'reviewed_entries_included_in_tm':20,'current_catalog_line_review':{'translatable_entries':3172,'reviewed_entries':2784,'remaining_entries':388,'historical_reviewed_keys_not_in_current_catalog':210},'remaining_untranslated_in_work_catalog':0,'remaining_line_review_in_current_catalog':388,'local_work_catalog':{'active':3407,'translated_nonfuzzy':3407,'fuzzy':0,'untranslated':0},'reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-193.po','source_files':['images-dialog.xml','histogram-dialog.xml','gimp.master.sv.po'],'source_file_sha256_raw':{n:sha(batch/n) for n in ['images-dialog.xml','histogram-dialog.xml','gimp.master.sv.po']},'note':'Reviewed 20 images/histogram dialog entries against latest POT, current GIMP Swedish UI and upstream DocBook sources. Corrected nine existing translations; no new translations. No GNOME submission.','validation':{'l10n_lint_errors':0,'l10n_lint_warnings':0,'l10n_lint_info':0,'full_catalog_l10n_lint_errors':0,'full_catalog_l10n_lint_warnings':7,'placeholder_mismatches':0,'markup_mismatches':0,'nontext_entity_mismatches':0,'linebreak_mismatches':0,'msgcmp':'complete working catalog matches latest POT','msgfmt':'msgfmt --check --check-format passed on complete working catalog','hunspell_swedish':'ran on changed translations; two valid compounds documented'},'hunspell_exceptions':['dockningsbar: valid Swedish derivative','flikmenyknappen: valid Swedish compound in definite form'],'structural_checks':{'markup':20,'nontext_entities':0,'printf_placeholders':0,'named_placeholders':0,'linebreaks':20,'keycap_sequence':0}}
(root/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-193.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
# update index entry
idx=archive/'index.json'; data=json.loads(idx.read_text())
for e in data['reviews']:
 if e.get('path')=='gimp-help/master/dialogs' and e.get('branch')=='master' and e.get('module','').startswith('gimp-help'):
  e['date']='2026-11-30';e['latest_pot']='latest-2026-11-30.pot';e['verified_current_pot']=True;e['change_count']=131
  e['note']='Senaste POT 2026-11-30: 3 407 poster; Damned Lies 271/834/2 302. Lokal arbetsfil 3 407/0/0. 2 784 av 3 172 översättningsbara poster radgranskade; 388 återstår. Batch 147–149 och 151–193 har granskat 920 strängar och rättat 131 befintliga texter; inga nya översättningar. Batch 193: l10n-lint 0 fel/0 varningar/0 info; hel katalog 0 fel/7 befintliga varningar; msgcmp, msgfmt och markupkontroller godkända. Ingen GNOME-inskickning.'
  break
else:raise SystemExit('index row not found')
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
# Update module report counts and append batch.
rp=module/'README.md';text=rp.read_text().replace('2 764 av 3 172','2 784 av 3 172').replace('900 poster; 122 befintliga','920 poster; 131 befintliga').replace('408 poster återstår','388 poster återstår')
text+='\n## Batch 193 — 2026-11-30\n\n20 strängar i bild- och histogramdialogerna granskades mot senaste POT och upstream-källor. Nio befintliga översättningar rättades; 0 nya översättningar. Buntens l10n-lint: 0 fel/0 varningar/0 info. Full katalog: 0 fel/7 befintliga varningar. `msgcmp`, `msgfmt --check --check-format` och markupkontroller godkända. Hunspell-undantag dokumenterade. 2 784/3 172 poster radgranskade; 388 återstår. Ingen GNOME-inskickning.\n'
rp.write_text(text)
# sync worktree artifacts to report source tree for regeneration
local=Path('/home/yeager/Dokument/ChatGPT/l10n/translations/GNOME-granskning')
shutil.copy2(idx,local/'index.json')
ld=local/'gimp-help/master/dialogs';ld.mkdir(parents=True,exist_ok=True)
for name in ['README.md','gimp-help.master.dialogs.sv.reviewed.po','gimp-help.master.dialogs.sv.review.diff','latest-2026-11-30.pot','latest-activity-2026-11-30.html']:
 shutil.copy2(module/name,ld/name)
shutil.copytree(batch,ld/'batch-193',dirs_exist_ok=True)
shutil.copytree(batch,Path('/home/yeager/Dokument/ChatGPT/l10n/translations/GNOME-granskning/gimp-help/master/dialogs/batch-193'),dirs_exist_ok=True)
