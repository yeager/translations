#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 343."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-343.json'
SOURCE_HASH='fe4a6674faaa96ecd7167fb140c6f761fc06e14fed45805791bc7c9c764aceaa'
REVIEW={'clisp': ('GNU CLISP, en implementation av Common Lisp', ['GNU CLISP är en implementation av Common Lisp. Det följer ANSI-standarden för Common Lisp och erbjuder många utökningar. Det körs på alla skrivbordsoperativsystem (GNU- och Unix-system, macOS, Windows) och är särskilt minneseffektivt.', 'Det är fri programvara och får distribueras enligt villkoren i GNU GPL, samtidigt som det är möjligt att distribuera kommersiella proprietära program som kompilerats med GNU CLISP.', 'Användargränssnittet finns på engelska, tyska, franska, spanska, nederländska, ryska och danska och kan ändras under körning.', 'GNU CLISP innehåller en tolk, en kompilator, en felsökare, CLOS, MOP, ett gränssnitt till andra språk, ett socketgränssnitt, i18n, snabba heltal med godtycklig precision, flyttal med godtycklig precision med mera. Ett X11-gränssnitt finns via CLX, Garnet, CLUE/CLIO. GNU CLISP kör Maxima, ACL2 och många andra Common Lisp-paket.', 'Detta paket innehåller CLISP:s huvudprogram, länkningsverktygen och följande moduler: i18n, regexp, syscalls, readline, ASDF, rawsock, bindings/glibc.'], 'Compared standard, license, interfaces and modules.')}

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
