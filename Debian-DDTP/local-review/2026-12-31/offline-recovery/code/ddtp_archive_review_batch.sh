#!/usr/bin/env bash
set -euo pipefail
batch=${1:?Provide numeric batch ID}
[[ $batch =~ ^[0-9]+$ ]] || exit 2
cd "$(dirname "$0")"
base="DDTP-archive-yeager-reviewed-$batch"
prefix="DDTP-batch-$batch"
files=("$base.json" "$base-alla-granskningar.json" "$base-l10n-lint.json"
       "$base-terminologi.sources.json" "$base-terminologi.jsonl" "$base.sprakcheck.jsonl"
       "$prefix-save-receipts.json" "$prefix-public-verification.jsonl")
if [[ -f "ddtp_stage_source_review_$batch.py" ]]; then
 files+=("ddtp_stage_source_review_$batch.py")
elif [[ -f "ddtp_stage_curated_$batch.py" ]]; then
 files+=("ddtp_stage_curated_$batch.py")
 if [[ -f "ddtp_curate_$batch.py" ]]; then files+=("ddtp_curate_$batch.py"); fi
elif [[ -f "$prefix-review-evidence.json" ]]; then
 files+=("ddtp_workbench_semantic_stage.py")
else
 echo "Missing review provenance" >&2; exit 1
fi
if [[ -f "$prefix-review-evidence.json" ]]; then files+=("$prefix-review-evidence.json"); fi
if [[ -f "ddtp_refine_source_review_$batch.py" ]]; then files+=("ddtp_refine_source_review_$batch.py"); fi
if [[ -f "$prefix-disposition.json" ]]; then files+=("$prefix-disposition.json"); fi
for file in "${files[@]}"; do test -f "$file"; done
python3 - "$base.json" "$base-alla-granskningar.json" <<'PY'
import hashlib,json,sys
from pathlib import Path
batch,qa=map(Path,sys.argv[1:])
report=json.loads(qa.read_text())
assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
assert report['all_five_reports_current']==len(json.loads(batch.read_text()))
assert not report['lint_errors']
PY
repo="$HOME/.local/share/ddtp-translations-archive"
exec 9>"$repo/.ddtp-archive-publisher.lock"
flock -w 30 9
python3 -c 'from ddtp_publish_reviewed_batches import sync_archive; sync_archive()'
rel="Debian-DDTP/$(date +%F)/priority-reviewed-batch-$batch"
dest="$repo/$rel"
git -C "$repo" fetch origin main >/dev/null 2>&1
git -C "$repo" rebase origin/main >/dev/null
test ! -e "$dest"
mkdir -p "$dest"
cp -- "${files[@]}" "$dest/"
python3 - "$base.json" "$dest" <<'PY'
import json,sys
from pathlib import Path
from ddtp_advisory_triage import valid_review_exception,recorded_exception
rows=json.loads(Path(sys.argv[1]).read_text())
exceptions=[recorded_exception(r) for r in rows if valid_review_exception(r,None)]
Path(sys.argv[2],'triage-exceptions.json').write_text(json.dumps(exceptions,ensure_ascii=False,indent=2)+'\n')
PY
(cd "$dest"; sha256sum -- * > /tmp/ddtp-manifest-"$batch"; mv /tmp/ddtp-manifest-"$batch" manifest.sha256; sha256sum --quiet -c manifest.sha256)
gitleaks dir "$dest" --no-banner --redact
git -C "$repo" add --sparse "$rel"
git -C "$repo" commit -m "Archive DDTP review batch $batch" >/dev/null
for attempt in 1 2 3; do
 git -C "$repo" fetch origin main >/dev/null 2>&1
 git -C "$repo" rebase origin/main >/dev/null
 if git -C "$repo" push origin HEAD:main >/dev/null 2>&1; then
  git -C "$repo" log -1 --oneline
  git -C "$repo" ls-remote origin refs/heads/main
  exit 0
 fi
done
exit 1
