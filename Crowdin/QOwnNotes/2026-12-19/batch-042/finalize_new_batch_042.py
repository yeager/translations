import json,shutil,hashlib
from pathlib import Path
D=Path(__file__).parent;P=D/'archive-package-new-batch-042'
if P.exists():shutil.rmtree(P)
P.mkdir();prev=D/'archive-package-new-batch-041'
for src in prev.rglob('*'):
 if src.is_file():
  rel=Path('previous-batch-041')/src.relative_to(prev);dest=P/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
files=['STATUS.md','QA-POLICY.md','catalog.json','source-download.json','source-release-v26.12.10-2026-12-19.ts','terminology.tsv','terms.tbx','RELEASE-latest-check-new-batch-042.json','component-before-new-batch-042.json','component-after-new-batch-042.json','preflight-source-new-batch-042.json','source-context-source-manifest-new-batch-042.json','tm-audit-new-batch-042.json','tm-audit-output-new-batch-042.txt','source-context-submodules-new-batch-042.json','source-context-source-manifest-new-batch-042.json','concurrent-translations-new-batch-042.json','source-context-source-manifest-new-batch-042.json','decisions-new-batch-042.json','new-batch-042-review.json','new-batch-042-proposed.json','new-batch-042-delta.po','existing-reviewed-with-corrections-new-batch-042.po','reviewed-full-diff-new-batch-042.diff','reviewed-file-change-count-new-batch-042.json','structural-check-new-batch-042.json','structural-check-reviewed-full-new-batch-042.json','msgfmt-delta-new-batch-042.log','msgfmt-reviewed-full-new-batch-042.log','l10n-lint-delta-new-batch-042.json','l10n-lint-delta-terminology-new-batch-042.json','l10n-lint-full-new-batch-042.json','l10n-lint-full-terminology-new-batch-042.json','hunspell-new-batch-042-raw.txt','hunspell-reviewed-full-new-batch-042-input.txt','hunspell-reviewed-full-delta-new-batch-042.json','hunspell-reviewed-full-flags-new-batch-042.txt','spelling-exceptions-new-batch-042.md','tbx-structure-check-new-batch-042.json','tbx-term-check-new-batch-042.json','tbx-term-check-reviewed-full-new-batch-042.json','svlang-natural-individual-new-batch-042.json','svlang-check-new-batch-042.json','svlang-check-reviewed-full-new-batch-042.json','new-batch-042-svlang-input.txt','validation-summary-new-batch-042.json','validation-console-new-batch-042.txt','crowdin-qa-preupload-new-batch-042.json','crowdin-qa-final-new-batch-042.json','qa-reviewed-preupload-new-batch-042.json','qa-reviewed-postupload-new-batch-042.json','upload-receipts-new-batch-042.json','readback-new-batch-042.json','batch-report-new-batch-042.md','STATUS-batch-042.md','preflight_new_batch_042.py','fetch_context_new_batch_042.py','tm_audit_new_batch_042.py','build_new_batch_042.py','validate_new_batch_042.py','preupload_new_batch_042.py','upload_new_batch_042.py','crowdin_qa_final_new_batch_042.py','verify_new_batch_042_final.py','full_checks_new_batch_042.py','finalize_new_batch_042.py','inspect_concurrent_042.py','gitleaks-final-new-batch-042.json','gitleaks-final-archive-new-batch-042.json']
missing=[]
for name in files:
 src=D/name
 if not src.exists():missing.append(name);continue
 dest=P/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
ctx=D/'source-context-new-batch-042'
for src in ctx.rglob('*'):
 if src.is_file():
  dest=P/'source-context-new-batch-042'/src.relative_to(ctx);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
assert not missing,missing
allfiles=sorted(x for x in P.rglob('*') if x.is_file());entries=[]
for f in allfiles:
 raw=f.read_bytes();entries.append({'path':f.relative_to(P).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
(P/'ARCHIVE-INVENTORY.json').write_text(json.dumps({'batch':42,'createdAt':'2026-12-19','sourceFileDownloadedTodayOnce':True,'fullSourceTSReusedFromBatch':'034','priorReviewedArchiveIncluded':'previous-batch-041/','fileCount':len(entries)+1,'files':entries},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(entries)+1,'bytes':sum(x['bytes'] for x in entries),'missing':missing},ensure_ascii=False))
