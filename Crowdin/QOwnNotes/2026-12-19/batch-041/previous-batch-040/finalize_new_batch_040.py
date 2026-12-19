import json,shutil,hashlib
from pathlib import Path
D=Path(__file__).parent;P=D/'archive-package-new-batch-040'
if P.exists():shutil.rmtree(P)
P.mkdir();prev=D/'archive-package-new-batch-039'
for src in prev.rglob('*'):
 if src.is_file():
  rel=Path('previous-batch-039')/src.relative_to(prev);dest=P/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
files=['STATUS.md','QA-POLICY.md','catalog.json','source-download.json','source-release-v26.12.10-2026-12-19.ts','terminology.tsv','terms.tbx','RELEASE-latest-check-new-batch-040.json','component-before-new-batch-040.json','component-after-new-batch-040.json','preflight-source-new-batch-040.json','source-context-source-manifest-new-batch-040.json','tm-audit-new-batch-040.json','tm-audit-output-new-batch-040.txt','decisions-new-batch-040.json','new-batch-040-review.json','new-batch-040-proposed.json','new-batch-040-delta.po','existing-reviewed-with-corrections-new-batch-040.po','reviewed-full-diff-new-batch-040.diff','reviewed-file-change-count-new-batch-040.json','structural-check-new-batch-040.json','structural-check-reviewed-full-new-batch-040.json','msgfmt-delta-new-batch-040.log','msgfmt-reviewed-full-new-batch-040.log','l10n-lint-delta-new-batch-040.json','l10n-lint-delta-terminology-new-batch-040.json','l10n-lint-full-new-batch-040.json','l10n-lint-full-terminology-new-batch-040.json','hunspell-new-batch-040-raw.txt','hunspell-reviewed-full-new-batch-040-input.txt','hunspell-reviewed-full-delta-new-batch-040.json','hunspell-reviewed-full-flags-new-batch-040.txt','spelling-exceptions-new-batch-040.md','tbx-structure-check-new-batch-040.json','tbx-term-check-new-batch-040.json','tbx-term-check-reviewed-full-new-batch-040.json','svlang-natural-individual-new-batch-040.json','svlang-check-new-batch-040.json','svlang-check-reviewed-full-new-batch-040.json','new-batch-040-svlang-input.txt','validation-summary-new-batch-040.json','validation-console-new-batch-040.txt','crowdin-qa-preupload-new-batch-040.json','crowdin-qa-final-new-batch-040.json','qa-reviewed-preupload-new-batch-040.json','qa-reviewed-postupload-new-batch-040.json','upload-receipts-new-batch-040.json','readback-new-batch-040.json','batch-report-new-batch-040.md','STATUS-batch-040.md','preflight_new_batch_040.py','fetch_context_new_batch_040.py','tm_audit_new_batch_040.py','build_new_batch_040.py','validate_new_batch_040.py','preupload_new_batch_040.py','upload_new_batch_040.py','crowdin_qa_final_new_batch_040.py','verify_new_batch_040_final.py','full_checks_new_batch_040.py','finalize_new_batch_040.py']
missing=[]
for name in files:
 src=D/name
 if not src.exists():missing.append(name);continue
 dest=P/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
ctx=D/'source-context-new-batch-040'
for src in ctx.rglob('*'):
 if src.is_file():
  dest=P/'source-context-new-batch-040'/src.relative_to(ctx);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
assert not missing,missing
allfiles=sorted(x for x in P.rglob('*') if x.is_file());entries=[]
for f in allfiles:
 raw=f.read_bytes();entries.append({'path':f.relative_to(P).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
(P/'ARCHIVE-INVENTORY.json').write_text(json.dumps({'batch':40,'createdAt':'2026-12-19','sourceFileDownloadedTodayOnce':True,'fullSourceTSReusedFromBatch':'034','priorReviewedArchiveIncluded':'previous-batch-039/','fileCount':len(entries)+1,'files':entries},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(entries)+1,'bytes':sum(x['bytes'] for x in entries),'missing':missing},ensure_ascii=False))
