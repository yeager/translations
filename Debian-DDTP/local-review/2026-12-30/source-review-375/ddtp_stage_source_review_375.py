#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 375."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-375.json'
SOURCE_HASH='ba75691152183b719fd4335ac74f121ac5b5d00b0e165fba5299d3306c40b0d1'
REVIEW={'freeradius-rest': ('REST-modul för FreeRADIUS-servern', ['FreeRADIUS-servern kan göra anrop till fjärrbaserade webb-API:er och denna modul behövs för det.'], 'Compared REST module purpose.'), 'bemenu': ('Dynamisk meny inspirerad av dmenu', ['bemenu är en dynamisk meny för tty (med ncurses), X11 och/eller Wayland, inspirerad av dmenu. Den läser en lista med radavgränsade poster från standard in. När användaren väljer en post och trycker på Retur skrivs valet till standard ut och bemenu avslutas. När text matas in begränsas posterna till dem som matchar orden i inmatningen.'], 'Compared input, selection and filtering.'), 'click': ('Verktyg för att hantera och bygga Click-paket', ['Click är ett förenklat paketformat som installerar i en separat del av filsystemet och lämpar sig för tredjepartsprogram.', 'Detta paket tillhandahåller gemensamma filer, inklusive huvudprogrammet click.'], 'Compared packaging and common files.'), 'gostsum': ('Verktyg för att beräkna GOST-kontrollsummor', ['Detta paket innehåller verktyg för att beräkna GOST-kontrollsummor: gostsum beräknar GOST R 34.11-94 och gost12sum beräknar GOST R 34.11-2012.'], 'Compared both hash variants and versions.'), 'inetutils-telnetd': ('GNU:s telnet-server', ['Programmet telnetd är en server som stöder DARPA:s interaktiva kommunikationsprotokoll telnet.', 'Denna implementation stöder Kerberos för autentisering och kryptering.'], 'Compared protocol and Kerberos support.'), 'cpp-arm-linux-gnueabi': ('GNU:s C-preprocessor (cpp) för arkitekturen armel', ['GNU:s C-preprocessor är en makroprocessor som GNU:s C-kompilator använder automatiskt för att omvandla program före själva kompileringen.', 'Detta paket har skilts från gcc för dem som behöver preprocessorn men inte korskompilatorn för arkitekturen armel.', 'Detta är ett beroendepaket som tillhandahåller GNU:s standardpreprocessor för C för arkitekturen armel.'], 'Compared preprocessor separation and target architecture.'), 'libcddb-get-perl': ('Perl-gränssnitt för att läsa CDDB-posten för en ljud-CD i enheten', ['Denna modul eller detta skript hämtar CDDB-information för en ljud-CD. Du behöver en cdrom-enhet och en aktiv internetanslutning för att komma åt CDDB-informationen.'], 'Compared CDDB retrieval requirements.'), 'libcore-specs-alpha-clojure': ('Specifikationer som beskriver Clojures kärnmakron och funktioner', ['core.specs.alpha är ett Clojure-bibliotek som innehåller specifikationer för kärnmakrona och funktionerna i språket Clojure.'], 'Compared Clojure library scope.'), 'gcc-arm-linux-gnueabi': ('GNU:s C-kompilator för arkitekturen armel', ['Detta är GNU:s C-kompilator, en förhållandevis portabel optimerande kompilator.', 'Detta är ett beroendepaket som tillhandahåller GNU:s standardkorskompilator för C för arkitekturen armel.'], 'Compared compiler and architecture.'), 'libinline-perl': ('Modul för att skapa enkla gränssnitt till främmande funktioner', ['Inline är en Perl-modul som låter utvecklare infoga källkod skriven i andra programmeringsspråk direkt i Perl-skript eller moduler. Koden kompileras automatiskt vid behov och läses sedan in för omedelbar åtkomst från Perl.', 'Inline besparar dig arbetet med att skriva och kompilera egen sammanbindningskod med hjälp av verktyg som XS eller SWIG. Skriv helt enkelt koden där du vill ha den och kör Perl som vanligt. Alla besvärliga detaljer hanteras åt dig. Kompileringen och installationen av kodavsnitten sker transparent. Det enda du märker är fördröjningen vid den första kompileringen.'], 'Compared compilation and XS/SWIG behavior.'), 'ksnakeduel': ('Ormracespel', ['Målet med spelet är att undvika att köra in i väggar, din egen svans och motståndarens svans, samtidigt som du försöker få motståndaren att köra in i dem.', 'Det innehåller också kdesnake, ett särskilt spelläge där du kan spela det klassiska ormspelet. I snake styr du en orm som måste äta mat. När den äter växer den. Om en spelare kolliderar med den andra ormen eller väggen är spelet förlorat. Det blir förstås allt svårare ju längre ormarna blir.', 'Detta paket ingår i KDE:s spelmodul.'], 'Compared duel and classic game modes.'), 'libbemenu-wayland': ('Dynamisk meny inspirerad av dmenu (Wayland-bakände)', ['bemenu är en dynamisk meny för tty (med ncurses), X11 och/eller Wayland, inspirerad av dmenu. Den läser en lista med radavgränsade poster från standard in. När användaren väljer en post och trycker på Retur skrivs valet till standard ut och bemenu avslutas. När text matas in begränsas posterna till dem som matchar orden i inmatningen.', 'Detta paket innehåller Wayland-bakänden.'], 'Compared menu behavior and backend.'), 'libmp3splt': ('Stödbibliotek för mp3splt och mp3splt-gtk', ['Verktyget mp3splt delar ljudfiler vid en angiven start- och sluttid utan att avkoda dem. Detta paket tillhandahåller biblioteksfunktionerna som används av kommandoradsgränssnittet och det grafiska gränssnittet.'], 'Compared audio splitting without decoding.'), 'libbemenu0': ('Dynamisk meny inspirerad av dmenu (körningsbibliotek)', ['bemenu är en dynamisk meny för tty (med ncurses), X11 och/eller Wayland, inspirerad av dmenu. Den läser en lista med radavgränsade poster från standard in. När användaren väljer en post och trycker på Retur skrivs valet till standard ut och bemenu avslutas. När text matas in begränsas posterna till dem som matchar orden i inmatningen.', 'Detta paket innehåller körningsbiblioteket.'], 'Compared menu behavior and runtime library.')}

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
   row=draft(dict(raw,status="language_review",local_short=short,local_paragraphs=paragraphs))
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
