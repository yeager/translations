#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 339."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-339.json'
SOURCE_HASH='652080a78479c7c26da9812c0f2ee52eeea12e9c6c36c9b823d64ab8a1d0f523'
REVIEW={'python3-yappi': ('Yet Another Python Profiler – Python 3.x', ['Yappi står för Yet Another Python Profiler. Det stöder profilering av flera trådar och CPU-tid.', 'Standarddistributionen av CPython innehåller tre profilerare, cProfile, Profile och hotshot. cProfile är implementerad som en C-modul baserad på lsprof, Profile är skriven i ren Python och hotshot kan ses som en liten delmängd av cProfile.', 'Det stora problemet är att alla dessa profilerare saknar stöd för flertrådade program och CPU-tid.', 'Om du vill profilera ett flertrådat program måste du ange en ingångspunkt till dessa profilerare och sedan kanske slå samman resultaten. Ingen av dem är utformad för att arbeta med långvarigt körande flertrådade program. Det är omöjligt att profilera ett program, hämta statistiken, stoppa och sedan starta igen under körningen utan att påverka programmet som profileras.', 'Detta paket innehåller modulen för Python 3.x.'], 'Compared profilers, CPU time and runtime limitations.'), 'ruby-fog-core': ('Gemensamma klasser och tester för fog-leverantörer och tjänster', ['Fog stöder alla större molnleverantörer, däribland AWS, Rackspace, Linode, Blue Box, StormOnDemand och många fler.', 'Fullständigt stöd för de flesta AWS-tjänster, däribland EC2, S3, CloudWatch, SimpleDB, ELB och RDS.', 'Detta paket tillhandahåller gemensamma klasser och tester.'], 'Compared provider and service names.'), 'libamd-comgr3': ('ROCm-hanterare för kodobjekt', ['Code Object Manager är ett delat bibliotek som tillhandahåller operationer för att skapa och inspektera LLVM-kodobjekt. Se dokumentationen i huvudfilen /usr/include/amd_comgr/amd_comgr.h.'], 'Compared LLVM objects and header path.'), 'calligrawords': ('Ordbehandlare för Calligra Suite', ['Words är ett program för ordbehandling och sidlayout liknande FrameMaker. Det kan skapa välformgivna och professionellt utseende dokument. Det kan användas för sidlayout, men också för ”vanlig” ordbehandling, som att skriva brev, rapporter och så vidare.', 'Detta paket ingår i Calligra Suite.'], 'Compared word processing and desktop publishing.'), 'calligrawords-data': ('Datafiler för ordbehandlaren Words', ['Detta paket innehåller arkitekturoberoende datafiler för Words, ordbehandlaren som ingår i Calligra Suite.', 'Se paketet calligrawords för mer information.', 'Detta paket ingår i Calligra Suite.'], 'Compared architecture independence and package reference.'), 'libnative-platform-jni': ('Java-bindningar för olika inbyggda API:er – JNI-bibliotek', ['En samling plattformsoberoende Java-API:er för olika inbyggda API:er. Stöder OS X, Linux, Solaris och Windows.', 'Dessa API:er stöder Java 5 och senare. Vissa av dem överlappar API:er som finns i senare Java-versioner.', 'Detta paket innehåller Java JNI-biblioteket.'], 'Compared platforms and Java versions.'), 'debian-edu-artwork': ('Teman och grafik för Debian Edu', ['Detta paket innehåller en samling bilder, teman, skrivbordsbakgrunder och startbilder för Debian Edu, en Debian Pure Blend.', 'Detta paket innehåller filer som är gemensamma för alla Debian Edu-teman.'], 'Compared artwork and shared files.'), 'devhelp': ('Hjälpprogram för GNOME-utvecklare – övergångspaket', ['Manuals är ett GNOME-program för att installera, bläddra i och söka i utvecklardokumentation.', 'Detta tomma övergångspaket finns här för att säkerställa smidiga uppgraderingar.'], 'Compared Manuals and transition purpose.'), 'gitleaks': ('Skydda och upptäck hemligheter med Gitleaks 🔑 (program)', ['Gitleaks är ett SAST-verktyg för att **upptäcka** och **förhindra** hårdkodade hemligheter som lösenord, API-nycklar och token i git-arkiv. Gitleaks är en **lättanvänd helhetslösning** för att upptäcka hemligheter, tidigare eller nuvarande, i din kod.', 'Detta paket innehåller kommandoradsverktyget ”gitleaks”.'], 'Compared defensive scanning and command name.'), 'imagemagick-7-common': ('Program för bildbearbetning – infrastruktur', ['imagemagick-common innehåller den filstruktur som krävs för fortsatt installation av imagemagick i valfri konfiguration. Det tillhandahåller ingen fullständig installation av de binärfiler, bibliotek och verktyg som krävs för att köra imagemagick.', 'Detta paket är oberoende av kanaldjup.'], 'Compared infrastructure and channel depth.'), 'kolf': ('Minigolfspel', ['Kolf är ett minigolfspel för en till tio spelare. Ett antal banor ingår, liksom en redigerare för att skapa nya banor.', 'Detta paket ingår i KDE:s spelmodul.'], 'Compared player count and editor.'), 'liba52-0.7.4-dev': ('Bibliotek för avkodning av ATSC A/52-strömmar (utveckling)', ['liba52 är ett fritt bibliotek för att avkoda ATSC A/52-strömmar. A/52-standarden används i flera sammanhang, däribland digital-TV och DVD. Den är även känd som AC-3.', 'Detta paket innehåller utvecklingsfilerna.'], 'Compared standards and development files.'), 'node-speech-rule-engine': ('NodeJS-version av ChromeVox regelmotor för tal', ['node-speech-rule-engine (SRE) kan översätta XML-uttryck till talsträngar enligt regler som kan anges i en syntax med XPath-uttryck.'], 'Compared XML, speech and XPath.'), 'python3-pyqt6.qthelp': ('Python-bindningar för Qt 6-modulen Help', ['Qt Help API tillhandahåller klasser för att programmässigt komma åt hjälpinnehåll för att kunna integrera onlinehjälp i Qt-program.', 'Detta paket innehåller QtHelp-modulen i PyQt6.'], 'Compared Qt Help API and PyQt6 module.')}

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
