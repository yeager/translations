#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 372."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-372.json'
SOURCE_HASH='911314fd640833eb5b12e4ad83a659768dd67179452dda50119cf7d065f085fc'
REVIEW={'python3-azure-cli': ('Azure-kommandoradsgränssnitt (CLI) – kommandomoduler', ['Azure Command-Line Interface (CLI) är Microsofts plattformsoberoende kommandoradsgränssnitt för att hantera Azure-resurser. Azure CLI är utformat för att vara lätt att lära sig och komma igång med, men tillräckligt kraftfullt för att bygga anpassad automatisering som använder Azure-resurser.', 'Detta paket tillhandahåller Python 3-modulen azure-cli.'], 'Compared cross-platform CLI purpose and module name. Corrected spelling of kommandomoduler.')}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
