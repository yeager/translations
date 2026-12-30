#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 338."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-338.json'
SOURCE_HASH='c5fed76b0836b7592d73dac16c96e909303764311f754ada6f4e594d1615eba5'
REVIEW={'postfwd': ('Policytjänst för komplexa Postfix-regler', ['Postfwd är skrivet i Perl för att kombinera komplexa Postfix-begränsningar i en regeluppsättning liknande den hos de flesta brandväggar. Programmet använder Postfix protokoll för delegering av policybeslut för att styra åtkomsten till e-postsystemet innan ett meddelande har accepterats. Det låter dig välja en åtgärd (t.ex. reject, dunno) för en kombination av flera SMTP-parametrar (som avsändar- och mottagaradress, storlek eller klientens TLS-fingeravtryck).'], 'Compared policy delegation, actions and parameters.')}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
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
