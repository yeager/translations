import json,shutil,hashlib
from pathlib import Path
D=Path(__file__).parent;P=D/'archive-package-new-batch-043'
if P.exists():shutil.rmtree(P)
P.mkdir();prev=D/'archive-package-new-batch-042'
for src in prev.rglob('*'):
 if src.is_file():
  rel=Path('previous-batch-042')/src.relative_to(prev);dest=P/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
files=['STATUS.md','QA-POLICY.md','catalog.json','source-download.json','source-release-v26.12.10-2026-12-19.ts','terminology.tsv','terms.tbx','RELEASE-latest-check-new-batch-043.json','component-before-new-batch-043.json','component-after-new-batch-043.json','preflight-source-new-batch-043.json','source-context-source-manifest-new-batch-043.json','tm-audit-new-batch-043.json','source-context-submodules-new-batch-043.json','source-context-source-manifest-new-batch-043.json','source-context-source-manifest-new-batch-043.json','decisions-new-batch-043.json','new-batch-043-review.json','new-batch-043-proposed.json','new-batch-043-delta.po','existing-reviewed-with-corrections-new-batch-043.po','reviewed-full-diff-new-batch-043.diff','reviewed-file-change-count-new-batch-043.json','structural-check-new-batch-043.json','structural-check-reviewed-full-new-batch-043.json','msgfmt-delta-new-batch-043.log','msgfmt-reviewed-full-new-batch-043.log','l10n-lint-delta-new-batch-043.json','l10n-lint-delta-terminology-new-batch-043.json','l10n-lint-full-new-batch-043.json','l10n-lint-full-terminology-new-batch-043.json','hunspell-new-batch-043-raw.txt','hunspell-reviewed-full-new-batch-043-input.txt','hunspell-reviewed-full-delta-new-batch-043.json','hunspell-reviewed-full-flags-new-batch-043.txt','spelling-exceptions-new-batch-043.md','tbx-structure-check-new-batch-043.json','tbx-term-check-new-batch-043.json','tbx-term-check-reviewed-full-new-batch-043.json','svlang-natural-individual-new-batch-043.json','svlang-check-new-batch-043.json','svlang-check-reviewed-full-new-batch-043.json','new-batch-043-svlang-input.txt','validation-summary-new-batch-043.json','validation-console-new-batch-043.txt','crowdin-qa-preupload-new-batch-043.json','crowdin-qa-final-new-batch-043.json','qa-reviewed-preupload-new-batch-043.json','qa-reviewed-postupload-new-batch-043.json','upload-receipts-new-batch-043.json','readback-new-batch-043.json','batch-report-new-batch-043.md','STATUS-batch-043.md','preflight_new_batch_043.py','fetch_context_new_batch_043.py','tm_audit_new_batch_043.py','build_new_batch_043.py','validate_new_batch_043.py','preupload_new_batch_043.py','upload_new_batch_043.py','crowdin_qa_final_new_batch_043.py','verify_new_batch_043_final.py','full_checks_new_batch_043.py','finalize_new_batch_043.py',]
missing=[]
for name in files:
 src=D/name
 if not src.exists():missing.append(name);continue
 dest=P/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
ctx=D/'source-context-new-batch-043'
for src in ctx.rglob('*'):
 if src.is_file():
  dest=P/'source-context-new-batch-043'/src.relative_to(ctx);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
assert not missing,missing
allfiles=sorted(x for x in P.rglob('*') if x.is_file());entries=[]
for f in allfiles:
 raw=f.read_bytes();entries.append({'path':f.relative_to(P).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
(P/'ARCHIVE-INVENTORY.json').write_text(json.dumps({'batch':43,'createdAt':'2026-12-19','sourceFileDownloadedTodayOnce':True,'fullSourceTSReusedFromBatch':'034','priorReviewedArchiveIncluded':'previous-batch-042/','fileCount':len(entries)+1,'files':entries},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(entries)+1,'bytes':sum(x['bytes'] for x in entries),'missing':missing},ensure_ascii=False))
