#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 359."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-359.json'
SOURCE_HASH='367e8231cd45ae794b4214ab2eb47a9aff45d9523d925cac0f2e5c59e4dcf3c4'
REVIEW={'python3-geographiclib': ('Geodetiska rutiner från GeographicLib', ['Python-implementation av de geodetiska rutinerna i GeographicLib.', 'Detta är ett bibliotek för att lösa geodetiska problem på en ellipsoidmodell av jorden.', 'Algoritmerna dokumenteras i', 'C. F. F. Karney, [Algorithms for geodesics](https://doi.org/10.1007/s00190-012-0578-z), J. Geodesy **87**(1), 43–55 (2013); [Addenda](https://geographiclib.sourceforge.io/geod-addenda.html).'], 'Compared algorithms, ellipsoid and references.'), 'python3-treq': ('API på högre nivå för HTTP-begäranden med Twisted (Python 3)', ['Treq är ett HTTP-bibliotek inspirerat av requests, skrivet ovanpå Twisted. Det tillhandahåller ett enkelt API på högre nivå för att göra HTTP-begäranden med Twisted.', 'Detta är paketet för Python 3.'], 'Compared Twisted and requests.'), 'libsword-common': ('Gemensamma inställningar och modularkiv för libsword', ['The SWORD Project är ett bibliotek/API med öppen källkod för bibelprogram som fungerar på flera plattformar (Linux, Windows, Solaris, MacOSX med flera). Antalet gränssnitt växer ständigt (grafiska (GUI), textbaserade, webbaserade med flera) och det finns ett bibliotek med över 200 textmoduler.', 'Detta paket innehåller SWORD-konfiguration och det globala modularkivet.'], 'Compared platforms, interfaces and modules.'), 'libsword1.9.0t64': ('API/bibliotek för bibelprogram', ['The SWORD Project är ett bibliotek/API med öppen källkod för bibelprogram som fungerar på flera plattformar (Linux, Windows, Solaris, MacOSX med flera). Antalet gränssnitt växer ständigt (grafiska (GUI), textbaserade, webbaserade med flera) och det finns ett bibliotek med över 200 textmoduler.', 'Detta paket innehåller projektets kärnbibliotek. Det innehåller också verktyg för att generera datamoduler.', 'Läs README.Debian för mer information om hur du skaffar andra moduler för SWORD.'], 'Compared core libraries and module utilities.'), 'android-sdk-libsparse-utils': ('Kommandoradsverktyg för att skapa glesa Android-avbilder', ['Kommandoradsverktyg för att skapa glesa avbilder för användning med Android-enheter. Innehåller simg2img, img2simg, simg2simg, simg_dump och append2simg.'], 'Compared sparse images and tool names.')}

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
