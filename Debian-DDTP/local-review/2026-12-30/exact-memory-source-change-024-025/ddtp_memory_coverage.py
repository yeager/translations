#!/usr/bin/env python3
"""Measure exact reusable source paragraphs; never approve or submit translations."""
import json,re,time
from pathlib import Path
from ddtp_batch_paths import archive_batches
from ddtp_reviewed_memory import build_memory,reviewed_archive_identities,lookup,paragraphs
from ddtp_send_parallel import digest
from ddtp_content_scope import requires_scope_review
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
batches=list(archive_batches(root))
ids=reviewed_archive_identities(root)
memory=build_memory(batches,ids)
used={(r['package'],r.get('source_sha256')) for p in batches for r in json.loads(p.read_text())}
out=[];seen=set()
for path in sorted(root.glob('DDTP-advisory-memory-*.json')):
 if not re.fullmatch(r'DDTP-advisory-memory-[a-f0-9]{16}\.json',path.name):continue
 for r in json.loads(path.read_text()):
  key=(r['package'],r.get('source_sha256'))
  if key in seen or key in used or not r.get('live_source_checked'):continue
  if digest(r['original_short'],r['original_long'])!=key[1] or requires_scope_review(r['original_short'],r['original_long']):continue
  seen.add(key)
  short=lookup(memory,'short',r['original_short'])
  matches=[lookup(memory,'paragraph',p) for p in paragraphs(r['original_long'])]
  if short and all(matches):
   out.append(dict(package=key[0],source_sha256=key[1],popcon_rank=r['popcon_rank'],
    short=short,paragraphs=matches,requires_context_review=True))
out.sort(key=lambda r:(r['popcon_rank'],r['package']))
write_json(root/'DDTP-exact-memory-coverage-023.json',dict(checked_at=time.time(),
 reusable_reviewed_revisions=len(ids),memory_keys=len(memory),candidates_checked=len(seen),
 full_exact_matches=len(out),advisory_only=True,rows=out))
print('Reviewed revisions',len(ids),'candidates',len(seen),'full exact matches',len(out))
