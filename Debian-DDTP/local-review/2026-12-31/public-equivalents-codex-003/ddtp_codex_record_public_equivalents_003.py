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
 'libxcb-dpms0':'Texten bevarar DPMS-biblioteket och alla uppräknade skillnader mellan XCB och Xlib.',
 'libtaskmanager6':'Texten bevarar Plasma Workspaces komponenter, fönster, startuppgifter och bibliotekets filer.',
 'kwayland6-data':'Texten bevarar KWaylands Qt-baserade gränssnitt till Wayland och anger att paketet innehåller datafiler.',
 'python3-brotli':'Texten bevarar de tre komprimeringsmetoderna, jämförelsen med deflate och Python 3-modulen.',
 'libakonadi-data':'Texten bevarar Akonadis PIM-tjänst, användningsområden och arkitekturoberoende data.',
 'libcjson1':'Texten bevarar ANSI C, den enkla tolken, de två källfilerna och de delade biblioteken.',
}

def main():
 audit={r['package']:r for r in json.loads((root/'DDTP-codex-public-mismatch-audit-003.json').read_text())}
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
 (root/'DDTP-codex-public-equivalents-003.json').write_text(json.dumps(checked,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
