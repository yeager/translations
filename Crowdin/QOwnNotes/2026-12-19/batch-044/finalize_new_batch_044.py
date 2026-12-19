import json,shutil,hashlib
from pathlib import Path
D=Path(__file__).parent
P=D/'archive-package-new-batch-044'
if P.exists(): shutil.rmtree(P)
P.mkdir()
prev=D/'archive-package-new-batch-043'
for src in prev.rglob('*'):
    if src.is_file():
        dest=P/'previous-batch-043'/src.relative_to(prev)
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(src,dest)
files=[
'QA-POLICY.md','STATUS.md','STATUS-batch-044.md','batch-report-new-batch-044.md',
'catalog.json','source-download.json','source-release-v26.12.10-2026-12-19.ts','source-release-en.ts','terminology.tsv','terms.tbx',
'RELEASE-latest-check-new-batch-044.json','component-before-new-batch-044.json','component-after-new-batch-044.json','component-after-final-044.json','component-before-fuzzy-review-044.json','component-after-fuzzy-review-044.json',
'preflight-source-new-batch-044.json','source-context-source-manifest-new-batch-044.json','source-context-submodules-new-batch-044.json','tm-audit-new-batch-044.json','tm-audit-fuzzy-new-batch-044.json','decisions-new-batch-044.json','new-batch-044-review.json','new-batch-044-proposed.json','new-batch-044-delta.po','existing-reviewed-with-corrections-new-batch-044.po','reviewed-full-diff-new-batch-044.diff','reviewed-file-change-count-new-batch-044.json','checksum-deltas-new-batch-044.sha256',
'fuzzy-review-list-new-batch-044.json','fuzzy-row-review-new-batch-044.json','fuzzy-corrections-new-batch-044.json','fuzzy-corrections-new-batch-044.delta.po','fuzzy-correction-upload-receipts-new-batch-044.json','upload-receipts-new-batch-044.json','readback-new-batch-044.json','readback-correction-27890-new-batch-044.json','correction-27890-new-batch-044.json','correction-27890-new-batch-044.delta.po','restore-prior-translations-report-new-batch-044.json','restored-prior-translations-batch-028-and-030-044.delta.po',
'structural-check-new-batch-044.json','structural-check-fuzzy-review-044.json','structural-check-restored-prior-044.json','structural-check-reviewed-full-fuzzy-044.json','structural-check-reviewed-full-new-batch-044.json',
'msgfmt-delta-new-batch-044.log','msgfmt-delta-fuzzy-review-044.log','msgfmt-delta-restored-prior-044.log','msgfmt-correction-27890-new-batch-044.log','msgfmt-reviewed-full-new-batch-044.log','msgfmt-full-fuzzy-review-044.log','msgfmt-full-restored-prior-044.log','msgfmt-reviewed-full-correction-27890-new-batch-044.log',
'l10n-lint-delta-new-batch-044.json','l10n-lint-delta-fuzzy-review-044.json','l10n-lint-delta-restored-prior-044.json','l10n-lint-delta-terminology-new-batch-044.json','l10n-lint-delta-terminology-fuzzy-review-044.json','l10n-lint-delta-terminology-restored-prior-044.json','l10n-lint-correction-27890-new-batch-044.json','l10n-lint-correction-27890-terminology-new-batch-044.json','l10n-lint-full-final-044.json','l10n-lint-full-terminology-final-044.json',
'hunspell-new-batch-044-raw.txt','hunspell-correction-27890-new-batch-044.txt','hunspell-correction-27890-new-batch-044-output.txt','hunspell-restored-prior-044.txt','hunspell-fuzzy-review-044.txt','spelling-exceptions-new-batch-044.md','spelling-exceptions-fuzzy-review-044.md',
'tbx-structure-check-new-batch-044.json','tbx-term-check-new-batch-044.json','tbx-term-check-fuzzy-review-044.json','tbx-term-check-restored-prior-044.json','tbx-term-check-full-restored-prior-044.json','tbx-term-check-reviewed-full-fuzzy-044.json','tbx-term-check-reviewed-full-new-batch-044.json',
'svlang-check-new-batch-044.json','svlang-natural-fuzzy-review-044.json','svlang-natural-individual-new-batch-044.json','svlang-natural-restored-prior-044.json','svlang-correction-27890-new-batch-044.json','validation-summary-new-batch-044.json','validation-summary-fuzzy-review-044.json','validation-summary-restored-prior-044.json',
'crowdin-qa-preupload-new-batch-044.json','crowdin-qa-final-new-batch-044.json','qa-reviewed-preupload-new-batch-044.json','qa-reviewed-postupload-fuzzy-review-044.json','crowdin-qa-final-fuzzy-review-044.json','crowdin-qa-restored-prior-translations-new-batch-044.json','qa-reviewed-restored-prior-translations-new-batch-044.json','preflight-correction-27890-new-batch-044.json','crowdin-qa-final-correction-27890-new-batch-044.json',
'gitleaks-final-new-batch-044.json',
'gitleaks-final-postpackage-044.json',
'preflight_new_batch_044.py','build_new_batch_044.py','validate_new_batch_044.py','preupload_new_batch_044.py','upload_new_batch_044.py','build_fuzzy_review_044.py','validate_fuzzy_review_044.py','preflight_fuzzy_review_044.py','upload_fuzzy_corrections_044.py','verify_fuzzy_corrections_044.py','restore_prior_verified_translations_044.py','validate_restored_prior_044.py','qa_restored_prior_translations_044.py','preflight_correction_27890_044.py','upload_correction_27890_044.py','full_checks_new_batch_044.py','finalize_new_batch_044.py',
]
missing=[]
for name in files:
    src=D/name
    if not src.exists(): missing.append(name); continue
    dest=P/name; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dest)
for dirname in ['source-context-new-batch-044','fuzzy-source-context-new-batch-044']:
    srcroot=D/dirname
    if srcroot.exists():
        for src in srcroot.rglob('*'):
            if src.is_file():
                dest=P/dirname/src.relative_to(srcroot);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
if missing: raise SystemExit('missing archive files: '+repr(missing))
allfiles=sorted(x for x in P.rglob('*') if x.is_file());entries=[]
for f in allfiles:
    raw=f.read_bytes();entries.append({'path':f.relative_to(P).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
inv={'batch':44,'createdAt':'2026-12-19','sourceFileDownloadedTodayOnce':True,'fullSourceTSReusedFromBatch':'034','priorReviewedArchiveIncluded':'previous-batch-043/','fileCount':len(entries)+1,'files':entries}
(P/'ARCHIVE-INVENTORY.json').write_text(json.dumps(inv,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(entries)+1,'bytes':sum(x['bytes'] for x in entries),'missing':missing},ensure_ascii=False))
