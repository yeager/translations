#!/usr/bin/env python3
"""Stage the eight source-compared alias revisions in checkpoint 203."""
import fcntl
import hashlib
import json
import time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE = ROOT / 'DDTP-alias-reviewed-source-203.json'
SOURCE_HASH = '1564d5356144bf07bd7e974f8086683f463a01df14e94d350c1f78f8908df610'
NOTES = {
 'liblsan0': 'LeakSanitizer är en minnesläckagedetektor och är integrerad i AddressSanitizer. Körningstidsangivelsen är bevarad.',
 'gir1.2-gcr-3': 'GCR, introspektionsdata, kryptografiska användargränssnitt och användning via GIRepository återges i båda styckena.',
 'gir1.2-gck-1': 'GCK beskrivs som ett GLib-baserat omslagsbibliotek för PKCS#11 (Cryptoki). Användning via GIRepository är bevarad.',
 'libhwasan0': 'Källans namn AddressSanitizer (HWASan) är bevarat. Minnesfel efter frigöring och buffertöverskridningar i heap, stack och globalt minne återges.',
 'libkf5dbusaddons5': 'KDBusAddons tillhandahåller klasser ovanpå QtDBus och ett API för KDED-moduler. Båda delarna är bevarade.',
 'libkf5crash5': 'Stöd för programkrascher och felrapporter finns i korttexten. KCrash fångar upp och hanterar programkrascher i långtexten.',
 'gcc-13-x86-64-linux-gnu': 'GNU C-kompilatorn, x86_64-linux-gnu samt portabilitet och optimering återges.',
 'libkf5codecs5': 'KCodecs tillhandahåller strängmanipuleringsmetoder med olika kodningar. Korttexten bevarar samlingen av metoder.',
}
REPLACEMENTS = {
 'gir1.2-gcr-3': ['Detta paket innehåller introspektionsdata för GCR, ett bibliotek för kryptografiska användargränssnitt och relaterade uppgifter.',
                   'Det kan användas av tolkar som förstår GIRepository-formatet för att skriva program med hjälp av GCR-biblioteket.'],
 'gir1.2-gck-1': ['Detta paket innehåller introspektionsdata för GCK, ett GLib-baserat omslagsbibliotek som implementerar gränssnittet PKCS#11 (Cryptoki).',
                   'Det kan användas av tolkar som förstår GIRepository-formatet för att skriva program med hjälp av GCK-biblioteket.'],
 'libhwasan0': ['AddressSanitizer (HWASan) är en snabb detektor för minnesfel. Den hittar användning efter frigöring och buffertöverskridningar i heapen, på stacken och i globalt minne i C/C++-program.'],
}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT / '.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock, fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in NOTES or name in staged: continue
   if name in REPLACEMENTS: raw=dict(raw,local_paragraphs=REPLACEMENTS[name])
   row=draft(raw)
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+NOTES[name],
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs: append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__': main()
