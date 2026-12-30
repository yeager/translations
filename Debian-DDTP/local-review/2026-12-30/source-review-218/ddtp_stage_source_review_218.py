#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 218."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-218.json'
SOURCE_HASH='2ef1aaf3594978c769e2abef91c6b8e64c5869d04073ea74fa17b87d9325a52d'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'firefox-esr-l10n-cy': (
  'walesiskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till walesiska.'],
  'Walesiska och Firefox ESR återges.'),
 'libsvm-tools': (
  'binärverktyg för LIBSVM',
  ['LIBSVM är ett lättanvänt paket för stödvektorklassificering, regression och enklass-SVM. Det stöder klassificering med flera klasser, sannolikhetsutdata och parameterval.'],
  'Stödvektorklassificering, regression och funktionerna för flera klasser återges.'),
 'libavfilter-dev': (
  'FFmpeg-bibliotek med mediefilter – utvecklingsfiler',
  ['FFmpeg är ett ledande multimedieramverk som kan avkoda, koda, koda om, multiplexera, demultiplexera, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder allt från mycket ovanliga gamla format till de allra senaste.',
   'Biblioteket tillhandahåller ett generiskt ramverk för ljud- och videofiltrering med flera filter, källor och sänkor.',
   'Detta paket innehåller utvecklingsfilerna.'],
  'Samtliga medieoperationer samt filter, källor och sänkor återges.'),
 'libkdsoap-qt6-2': (
  'Qt-baserad SOAP-komponent för klient och server – klientbibliotek',
  ['Qt-baserad SOAP-komponent för klient och server. Den kan användas för att skapa klientprogram för webbtjänster och gör det också möjligt att skapa webbtjänster utan ytterligare komponenter som en särskild webbserver.',
   'Detta paket innehåller klientbiblioteket.'],
  'Qt, SOAP, klient- och serverfunktionerna samt klientbiblioteket återges.'),
 'mailman3-web': (
  'Django-projekt som integrerar Mailman3 Postorius och HyperKitty',
  ['Detta Django-baserade webbprogram tillhandahåller webbgränssnittet Postorius för Mailman3 och e-postlistearkivet HyperKitty i ett och samma projekt.',
   'Paketet automatiserar större delen av den nödvändiga konfigurationen av Django-projektet för att ge en färdig webbsvit för Mailman3. Det omfattar databasinställningar, webbserverkonfiguration, generering av hemligheter och API-nycklar samt konfiguration av Django-projektet.',
   'Django-projektet för Mailman3 körs som en uWSGI-demon och en webbserver kan valfritt konfigureras som omvänd proxy. Då nås tjänsten på /mailman3.',
   'Standarddatabasen är SQLite3 för att automatiserade installationer inte ska gå sönder. För produktionsmiljöer är PostgreSQL eller MySQL dock mycket bättre alternativ. Se README.Debian för mer information.'],
  'Postorius, HyperKitty, konfigurationsstegen, uWSGI, sökvägen och databaserna är bevarade.'),
 'libtcl9.1': (
  'Tcl (the Tool Command Language) v9.1 – körningsbiblioteksfiler',
  ['Tcl är ett kraftfullt, lättanvänt, plattformsoberoende tolkat skriptspråk som kan bäddas in i andra program. Detta paket innehåller Tcl-biblioteket och stödkod för att köra Tcl-kompatibla program. Den här versionen har trådstöd.'],
  'Tcl-versionen, körningsbiblioteket och trådstödet återges.'),
 'pppoe': (
  'drivrutin för PPP över Ethernet',
  ['PPP över Ethernet (PPPoE) är ett protokoll som används av många ADSL-internetleverantörer. Detta paket gör det möjligt att ansluta till dessa PPPoE-leverantörer.'],
  'PPPoE och ADSL är bevarade.'),
 'python3-django-postorius': (
  'webbgränssnitt för GNU Mailman3',
  ['Django-appen Postorius tillhandahåller ett webbgränssnitt för att komma åt och hantera GNU Mailman3. Gränssnittet använder Django och kräver viss konfiguration.'],
  'Postorius, Django, Mailman3 och konfigurationskravet återges.'),
 'python3-jsondiff': (
  'jämför JSON och JSON-liknande strukturer i Python 3',
  ['Python 3-modul för att jämföra JSON och JSON-liknande strukturer.'],
  'JSON, liknande strukturer och Python-versionen återges.'),
 'r-cran-dorng': (
  'generell reproducerbar parallell bakände för foreach-loopar i GNU R',
  ["Detta GNU R-paket tillhandahåller funktioner för reproducerbara parallella foreach-loopar med oberoende slumpströmmar som genereras av L’Ecuyers kombinerade multirekursiva generator [L'Ecuyer (1999), <DOI:10.1287/opre.47.1.159>]. Det gör det enkelt att omvandla vanliga %dopar%-loopar till helt reproducerbara loopar oberoende av antalet arbetare, strategin för schemaläggning av uppgifter eller den valda parallella miljön och tillhörande foreach-bakände."],
  'foreach, %dopar%, generatorn och DOI är bevarade.'),
 'r-cran-estimatr': (
  'snabba skattare för designbaserad inferens i GNU R',
  ['Snabba metoder för en mindre uppsättning vanligt använda, designanpassade skattare med robusta standardfel och konfidensintervall. De omfattar skattare för linjär regression, regression med instrumentvariabler, skillnader i medelvärden, Horvitz–Thompson-skattning och regression som förbättrar precisionen i experimentella skattningar genom att låta behandling samverka med centrerade kovariater före behandlingen enligt Lin (2013) <doi:10.1214/12-AOAS583>.'],
  'Skattningstyper, kovariater och DOI återges.'),
 'r-cran-googlevis': (
  'R-gränssnitt till Google Charts i GNU R',
  ['R-gränssnitt till Google Charts API som låter användare skapa interaktiva diagram från dataramar. Diagrammen visas lokalt via R:s HTTP-hjälpserver. En modern webbläsare med internetanslutning krävs och för vissa diagram även en Flash-spelare. Data förblir lokala och laddas inte upp till Google.'],
  'Diagramvisning, webbläsarkrav och uppgiften om lokala data återges.'),
 'r-cran-kmi': (
  'multipel Kaplan–Meier-imputering i GNU R',
  ['Detta GNU R-paket tillhandahåller multipel Kaplan–Meier-imputering för analys av kumulativa incidensfunktioner vid konkurrerande risker. Det utför multipel Kaplan–Meier-imputering för att återställa saknad potentiell censureringsinformation från händelser med konkurrerande risker. Därmed kan vanliga metoder för högercensurerade data användas på de imputerade datamängderna för att analysera kumulativa incidensfunktioner (Allignol och Beyersmann, 2010 <doi:10.1093/biostatistics/kxq018>).'],
  'Imputering, konkurrerande risker, högercensurering och DOI återges.'),
 'python3-azure': (
  'Microsoft Azure SDK för Python 3.x',
  ['Azure SDK tillhandahåller en uppsättning Python-paket som gör det enkelt att komma åt Microsoft Azure-komponenter som ServiceManagement, Storage och ServiceBug.',
   'Detta paket innehåller modulerna för Python 3.x.'],
  'Komponentnamnen är bevarade enligt källan och Python-versionen återges.'),
}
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
