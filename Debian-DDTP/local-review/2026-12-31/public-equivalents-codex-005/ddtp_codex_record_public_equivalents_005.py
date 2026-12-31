#!/usr/bin/env python3
"""Record source-verified semantic alternatives separately from exact submissions."""
import json,fcntl,os
from pathlib import Path
from datetime import datetime,timezone
from ddtp_queue_review_corrected import public_exact
from ddtp_submitted_batch_index import submitted_batch_index
from ddtp_queue_correct_worker import sha,candidate_sha
root=Path(__file__).resolve().parent
notes={
 'python3-sympy':'Texten bevarar symbolisk matematik, målet för CAS, Python-implementationen och det valfria plottstödet.',
 'python3-lz4':'Texten bevarar bindningarna, förlustfri komprimering, hastigheterna och skalningen över kärnor.',
 'pulseaudio-module-bluetooth':'Texten bevarar PulseAudios plattformar, ESD-ersättningen, Bluetooth-enheterna och modulnamnet.',
 'libkcolorpicker-qt6-0':'Texten bevarar färgvalskomponenten, ksnip-användningen och det delade Qt 6-biblioteket.',
 'libtag-c2':'Texten bevarar C-bindningarna, API:erna, de uppräknade formaten, egenskaperna och licenserna.',
 'libgom-1.0-0t64':'Texten bevarar mappningen från GObjects till SQLite, strukturerade data och komplexa frågor.',
}

def main():
 audit={r['package']:r for r in json.loads((root/'DDTP-codex-public-mismatch-audit-005.json').read_text())}
 receipts,rows=submitted_batch_index(root)
 checked=[]
 for name,note in notes.items():
  a=audit[name]; row=rows[name]
  assert a['description_id']==receipts[name]['description_id']
  assert a['source_sha256']==sha(row['original_short'],row['original_long'])
  assert a['candidate_sha256']==candidate_sha(row)
  import time
  time.sleep(10)
  match=public_exact(name,row['original_short'],row['original_long'],a['public_short'],a['public_long'],description_ids=[a['description_id']])
  if match!=a['description_id']:raise ValueError('Public revision changed: '+name)
  checked.append(dict(a,status='reviewed_public_alternative',review_note=note,
    timestamp_utc=datetime.now(timezone.utc).isoformat(),reviewer='assistant source comparison'))
  print(name,'source and public text verified',flush=True)
 with (root/'.ddtp-public-alternatives.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  target=root/'DDTP-archive-reviewed-public-alternatives.json'
  result=json.loads(target.read_text()) if target.exists() else {}
  for row in checked:result[row['package']]=row
  temp=target.with_suffix('.codex.tmp')
  temp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
  os.replace(temp,target)
 (root/'DDTP-codex-public-equivalents-005.json').write_text(json.dumps(checked,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
