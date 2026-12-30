#!/usr/bin/env python3
"""Compare cached signed/live-source Ubuntu suggestions with Debian descriptions."""
import fcntl,json,time
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={
 'libglx-mesa0':('Fri implementation av OpenGL-API:t – GLX-leverantörsbibliotek',[
  'Mesa är ett 3-D-grafikbibliotek med ett API som liknar OpenGL:s. I den mån Mesa använder OpenGL:s kommandosyntax eller tillståndsmaskin sker det med tillstånd från Silicon Graphics, Inc. Författarna gör dock inga anspråk på att Mesa på något sätt är en kompatibel ersättning för OpenGL eller är associerat med Silicon Graphics, Inc.',
  'Den här versionen av Mesa har stöd för GLX och DRI och kan utföra både direkt och indirekt rendering. Vid direkt rendering kan den använda DRI-moduler från paketet libgl1-mesa-dri för att påskynda ritningen.',
  'Paketet innehåller inte själva modulerna. De finns i paketet libgl1-mesa-dri.']),
 'power-profiles-daemon':('D-Bus-tjänst för hantering av energiprofiler',[
  'power-profiles-daemon kan ändra systemets beteende utifrån de energiprofiler som användaren väljer. Det finns 3 profiler, ett balanserat standardläge, ett energisparläge och ett prestandaläge. De 2 första finns på alla system. Prestandaläget finns bara på vissa system och implementeras av olika ”drivrutiner” beroende på vilket eller vilka system de riktar sig till.',
  'Utöver dessa 2 eller 3 lägen, beroende på systemet, kan ”åtgärder” kopplas in för att ändra beteendet hos en viss enhet. De kan till exempel användas för att inaktivera snabbladdning för vissa USB-enheter i energisparläget.']),
 'libcdio-cdda2t64':('Bibliotek för att läsa och styra digitala ljud-CD-skivor',[
  'Det här biblioteket är avsett för att läsa och styra digitala ljud-CD-skivor. Det spelar inte upp skivorna utan läser dem enbart digitalt. Eftersom det använder libcdio som bakände stöder det samma slags CDROM-enheter och skivavbilder som libcdio.']),
 'libcdio-paranoia2t64':('Bibliotek för att läsa digitala ljud-CD-skivor med felkorrigering',[
  'Det här biblioteket läser digitala ljud-CD-skivor med felkorrigering. Det försöker korrigera fel och jitter som uppstår när sådana skivor läses. Eftersom det använder libcdio som bakände stöder det samma slags CDROM-enheter och skivavbilder som libcdio.'])
}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  sources={r['package']:r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-433.json').read_text())}
  jobs=[]
  for name,(short,paras) in REVIEW.items():
   if name in existing:continue
   raw=sources[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
    item=row,status='compared',protocol='local-assistant-source-v1',
    manual_note='Compared each paragraph with the cached Debian source and corrected technical Swedish; fresh live verification is required before submission.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)

if __name__=='__main__':main()
