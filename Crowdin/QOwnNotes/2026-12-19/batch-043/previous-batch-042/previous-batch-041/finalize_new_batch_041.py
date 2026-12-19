import json,shutil,hashlib
from pathlib import Path
D=Path(__file__).parent;P=D/'archive-package-new-batch-041'
if P.exists():shutil.rmtree(P)
P.mkdir();prev=D/'archive-package-new-batch-040'
for src in prev.rglob('*'):
 if src.is_file():
  rel=Path('previous-batch-040')/src.relative_to(prev);dest=P/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
files=['STATUS.md','QA-POLICY.md','catalog.json','source-download.json','source-release-v26.12.10-2026-12-19.ts','terminology.tsv','terms.tbx','RELEASE-latest-check-new-batch-041.json','component-before-new-batch-041.json','component-after-new-batch-041.json','preflight-source-new-batch-041.json','source-context-source-manifest-new-batch-041.json','tm-audit-new-batch-041.json','tm-audit-output-new-batch-041.txt','decisions-new-batch-041.json','new-batch-041-review.json','new-batch-041-proposed.json','new-batch-041-delta.po','existing-reviewed-with-corrections-new-batch-041.po','reviewed-full-diff-new-batch-041.diff','reviewed-file-change-count-new-batch-041.json','structural-check-new-batch-041.json','structural-check-reviewed-full-new-batch-041.json','msgfmt-delta-new-batch-041.log','msgfmt-reviewed-full-new-batch-041.log','l10n-lint-delta-new-batch-041.json','l10n-lint-delta-terminology-new-batch-041.json','l10n-lint-full-new-batch-041.json','l10n-lint-full-terminology-new-batch-041.json','hunspell-new-batch-041-raw.txt','hunspell-reviewed-full-new-batch-041-input.txt','hunspell-reviewed-full-delta-new-batch-041.json','hunspell-reviewed-full-flags-new-batch-041.txt','spelling-exceptions-new-batch-041.md','tbx-structure-check-new-batch-041.json','tbx-term-check-new-batch-041.json','tbx-term-check-reviewed-full-new-batch-041.json','svlang-natural-individual-new-batch-041.json','svlang-check-new-batch-041.json','svlang-check-reviewed-full-new-batch-041.json','new-batch-041-svlang-input.txt','validation-summary-new-batch-041.json','validation-console-new-batch-041.txt','crowdin-qa-preupload-new-batch-041.json','crowdin-qa-final-new-batch-041.json','qa-reviewed-preupload-new-batch-041.json','qa-reviewed-postupload-new-batch-041.json','upload-receipts-new-batch-041.json','readback-new-batch-041.json','batch-report-new-batch-041.md','STATUS-batch-041.md','preflight_new_batch_041.py','fetch_context_new_batch_041.py','tm_audit_new_batch_041.py','build_new_batch_041.py','validate_new_batch_041.py','preupload_new_batch_041.py','upload_new_batch_041.py','crowdin_qa_final_new_batch_041.py','verify_new_batch_041_final.py','full_checks_new_batch_041.py','finalize_new_batch_041.py']
missing=[]
for name in files:
 src=D/name
 if not src.exists():missing.append(name);continue
 dest=P/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
ctx=D/'source-context-new-batch-041'
for src in ctx.rglob('*'):
 if src.is_file():
  dest=P/'source-context-new-batch-041'/src.relative_to(ctx);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
assert not missing,missing
allfiles=sorted(x for x in P.rglob('*') if x.is_file());entries=[]
for f in allfiles:
 raw=f.read_bytes();entries.append({'path':f.relative_to(P).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
(P/'ARCHIVE-INVENTORY.json').write_text(json.dumps({'batch':41,'createdAt':'2026-12-19','sourceFileDownloadedTodayOnce':True,'fullSourceTSReusedFromBatch':'034','priorReviewedArchiveIncluded':'previous-batch-040/','fileCount':len(entries)+1,'files':entries},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(entries)+1,'bytes':sum(x['bytes'] for x in entries),'missing':missing},ensure_ascii=False))
