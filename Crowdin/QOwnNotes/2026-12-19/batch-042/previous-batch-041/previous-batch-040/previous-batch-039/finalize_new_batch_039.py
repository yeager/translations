import json,shutil,hashlib
from pathlib import Path
D=Path(__file__).parent;P=D/'archive-package-new-batch-039'
if P.exists():shutil.rmtree(P)
P.mkdir()
prev=D/'archive-package-new-batch-038'
for src in prev.rglob('*'):
 if src.is_file():
  rel=Path('previous-batch-038')/src.relative_to(prev);dest=P/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
files=['STATUS.md','QA-POLICY.md','catalog.json','source-download.json','source-release-v26.12.10-2026-12-19.ts','terminology.tsv','terms.tbx','RELEASE-latest-check-new-batch-039.json','component-before-new-batch-039.json','component-after-new-batch-039.json','preflight-source-new-batch-039.json','source-context-source-manifest-new-batch-039.json','tm-audit-new-batch-039.json','tm-audit-output-new-batch-039.txt','decisions-new-batch-039.json','new-batch-039-review.json','new-batch-039-proposed.json','new-batch-039-delta.po','existing-reviewed-with-corrections-new-batch-039.po','reviewed-full-diff-new-batch-039.diff','reviewed-file-change-count-new-batch-039.json','structural-check-new-batch-039.json','structural-check-reviewed-full-new-batch-039.json','msgfmt-delta-new-batch-039.log','msgfmt-reviewed-full-new-batch-039.log','l10n-lint-delta-new-batch-039.json','l10n-lint-delta-terminology-new-batch-039.json','l10n-lint-full-new-batch-039.json','l10n-lint-full-terminology-new-batch-039.json','hunspell-new-batch-039-raw.txt','hunspell-reviewed-full-new-batch-039-input.txt','hunspell-reviewed-full-delta-new-batch-039.json','hunspell-reviewed-full-flags-new-batch-039.txt','hunspell-reviewed-full-new-batch-039-input.txt','spelling-exceptions-new-batch-039.md','tbx-structure-check-new-batch-039.json','tbx-term-check-new-batch-039.json','tbx-term-check-reviewed-full-new-batch-039.json','svlang-natural-individual-new-batch-039.json','svlang-check-new-batch-039.json','svlang-check-reviewed-full-new-batch-039.json','new-batch-039-svlang-input.txt','validation-summary-new-batch-039.json','validation-console-new-batch-039.txt','crowdin-qa-preupload-new-batch-039.json','crowdin-qa-final-new-batch-039.json','qa-reviewed-preupload-new-batch-039.json','qa-reviewed-postupload-new-batch-039.json','upload-receipts-new-batch-039.json','readback-new-batch-039.json','correction-receipt-new-batch-039-30407.json','batch-report-new-batch-039.md','STATUS-batch-039.md','preflight_new_batch_039.py','fetch_context_new_batch_039.py','tm_audit_new_batch_039.py','build_new_batch_039.py','validate_new_batch_039.py','preupload_new_batch_039.py','upload_new_batch_039.py','crowdin_qa_final_new_batch_039.py','verify_new_batch_039_final.py','correct_30407_batch_039.py','full_checks_new_batch_039.py','finalize_new_batch_039.py']
missing=[]
for name in files:
 src=D/name
 if not src.exists():missing.append(name);continue
 dest=P/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
ctx=D/'source-context-new-batch-039'
for src in ctx.rglob('*'):
 if src.is_file():
  dest=P/'source-context-new-batch-039'/src.relative_to(ctx);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
assert not missing,missing
allfiles=sorted(x for x in P.rglob('*') if x.is_file())
entries=[]
for f in allfiles:
 raw=f.read_bytes();entries.append({'path':f.relative_to(P).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
inv={'batch':39,'createdAt':'2026-12-19','sourceFileDownloadedTodayOnce':True,'fullSourceTSReusedFromBatch':'034','priorReviewedArchiveIncluded':'previous-batch-038/','fileCount':len(entries)+1,'files':entries}
(P/'ARCHIVE-INVENTORY.json').write_text(json.dumps(inv,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(entries)+1,'bytes':sum(x['bytes'] for x in entries),'missing':missing},ensure_ascii=False))
