#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 312."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-312.json'
SOURCE_HASH='7f9ef0b5da52619cba0edf79f395614ec1b7a4ee52ba44d57165d14a67d3e269'
REVIEW={'node-array-from': ('Ponyfill för Array.from i ES2015', ['Node.js-modul som tillhandahåller en ponyfill (dvs. en polyfill som inte skriver över den inbyggda metoden) för Array.from() i ES 2015 (ES6).', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared ponyfill behavior and identifiers.'), 'node-bl': ('Åtkomst till flera buffertar via Buffer-gränssnittet – Node.js-modul', ['bl är ett lagringsobjekt för samlingar av Node.js Buffers som exponerar det huvudsakliga läs-APIet för Buffer. Det fungerar också som en duplexström så att du kan samla buffertar från en ström som avger dem och avge buffertar till en ström som förbrukar dem.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared readable API and duplex streams.'), 'libvorbisidec1': ('Ogg Vorbis-avkodare med enbart heltal, AKA "tremor"', ['libvorbisidec är en Ogg Vorbis-ljudavkodare (även känd som "tremor") som implementerats utan flyttalsaritmetik. Det gör den särskilt lämpad för system som saknar flyttalsmaskinvara.'], 'Compared integer-only decoding.')}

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
