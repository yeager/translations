#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 357."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-357.json'
SOURCE_HASH='585e8938efddc990db75b90f13cedafdbebff1a29b7bb83f78ddbc7c370f5f28'
REVIEW={'libhidapi-dev': ('Plattformsoberoende HID-bibliotek (utvecklingsfiler)', ['HIDAPI är ett plattformsoberoende bibliotek som gör det enkelt för program att kommunicera med Bluetooth- och USB-enheter av HID-klass.', 'Detta paket innehåller filerna som behövs för att kompilera och länka program som använder HIDAPI.'], 'Compared HID transports and development files.'), 'libsignal-protocol-c2.3.2': ('Protokoll med framåtsekretess för synkrona och asynkrona meddelanden', ['Detta är ett protokoll med fortlöpande nyckeluppdatering och framåtsekretess som fungerar i synkrona och asynkrona meddelandemiljöer.'], 'Compared synchronous and asynchronous messaging.'), 'libmicroba-java': ('Uppsättning JFC-komponenter (Swing)', ['Microba är en uppsättning välgjorda och funktionsrika JFC-komponenter (Swing). Nyckelord: jfc, swing, java, date picker, datepicker, date-picker, calendar, gradient editor, marker, slider, palette editor'], 'Compared components and preserved search keywords.')}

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
