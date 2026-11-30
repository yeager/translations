from __future__ import annotations
import json,shutil,difflib,hashlib
from pathlib import Path
root=Path.cwd(); b=root/'reviews/gnome-progress/batch-207'
archive=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning')
module=archive/'gimp-help/master/dialogs'
# Update complete catalog artifacts while retaining the immutable pre-review source PO.
shutil.copy2(root/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po',module/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(root/'reviews/gnome-progress/current/gimp-help.master.dialogs.reference.pot',module/'latest-2026-11-30.pot')
shutil.copy2(root/'reviews/gnome-progress/current/gimp-help.master.dialogs.reference.pot',module/'gimp-help.master.dialogs.current.pot')
shutil.copy2(root/'reviews/gnome-progress/current/gimp-help.master.dialogs.latest-activity.html',module/'latest-activity-2026-11-30.html')
shutil.copy2(root/'reviews/gnome-progress/current/gimp-help.master.dialogs.latest-activity.html',module/'activity-latest.html')
original=(module/'gimp-help.master.dialogs.sv.original.po').read_text(encoding='utf-8').splitlines(True)
reviewed=(module/'gimp-help.master.dialogs.sv.reviewed.po').read_text(encoding='utf-8').splitlines(True)
with (module/'gimp-help.master.dialogs.sv.review.diff').open('w',encoding='utf-8') as f:
 f.writelines(difflib.unified_diff(original,reviewed,fromfile='gimp-help.master.dialogs.sv.original.po',tofile='gimp-help.master.dialogs.sv.reviewed.po'))
# Copy auditable batch evidence (no generated MO or local repair helper).
dest=module/'batch-207';dest.mkdir(exist_ok=True)
files=['README.md','activity.html','latest.pot','latest.sv.po','original.po','reviewed.po','reviewed.diff','keys.txt','reviewed-text.txt','changed-text.txt','format-check.json','hunspell-input.txt','hunspell-unknown.txt','hunspell-sv-undantag.md','l10n-lint-batch.json','l10n-lint-full-catalog.json','l10n-lint-archive-baseline.json','swedish-tm-check.json','upstream-commit.txt']
for name in files: shutil.copy2(b/name,dest/name)
shutil.copytree(b/'source',dest/'source',dirs_exist_ok=True)
# Synchronize audit and remaining keys.
shutil.copy2(root/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json',module/'coverage-audit-2026-11-30.json')
shutil.copy2(root/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json',module/'unreviewed-keys-2026-11-30.json')
# Update the inventory index entry, keeping its established status.
idx=archive/'index.json'; data=json.loads(idx.read_text(encoding='utf-8'))
record=next(x for x in data['reviews'] if x.get('path')=='gimp-help/master/dialogs' and x.get('branch')=='master')
record.update({
 'status':'Granskning pågår','date':'2026-11-30','verified_current_pot':True,
 'note':'Senaste POT 2026-11-30: 3 407 poster; Damned Lies 271/834/2 302. Lokal arbetsfil 3 407/0/0. Uniknyckel-audit: 2 601/3 170 strängar radgranskade; 569 återstår. 160 batchkataloger innehåller 3 043 poster; dubbletter räknas en gång, bildmetadata och två no-wrap-kodposter undantas. 202 befintliga översättningar rättade och 50 nya strängar tillagda (252 ändrade poster). Batch 207: 20 nya översättningar och 1 rättad tidigare granskad procentsats. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/7 varningar, oförändrad mot baslinjen. msgcmp, msgfmt --check --check-format och formatkontroller passerar. Ingen GNOME-inskickning.',
 'change_count':252,'reviewed_unique_msgids':2601,'remaining_line_review':569,'latest_batch':207,
 'latest_pot':'latest-2026-11-30.pot'
})
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('archive synchronized:',dest)
