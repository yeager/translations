#!/usr/bin/env python3
"""Third bounded set of exact-source advisory corrections; never submit."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent

CORRECTIONS={
'dragonfly-reverb-lv2':('Insticksmoduler för efterklangseffekter – LV2',[
 ('Dragonfly Reverb är en samling fria ljudinsticksmoduler för efterklang:',[
  ('Early Reflections','efterklang från stereo till stereo'),
  ('Hall Reverb','efterklang från stereo till stereo'),
  ('Plate','efterklang från mono till stereo'),
  ('Room Reverb','efterklang från stereo till stereo')]),
 'Det här paketet innehåller LV2-insticksmodulerna']),
'libcamlp-streams-ocaml':('Biblioteken Stream och Genlex för Camlp4 och Camlp5 (körningsfiler)',[
 ('Paketet camlp-streams tillhandahåller två biblioteksmoduler:',[
  'Stream: imperativa strömmar med uppdatering på plats och memoisering av det senast producerade elementet.',
  'Genlex: en liten parametriserad lexikal analysator som skapar strömmar av token från teckenströmmar.']),
 'Det här paketet innehåller filer som behövs vid körning.']),
'amanda-client':('Advanced Maryland Automatic Network Disk Archiver (klient)',[
 'Amanda är ett säkerhetskopieringssystem för att arkivera många datorer i ett nätverk till en enda bandenhet med stor kapacitet. Paketet passar när stora datamängder ska säkerhetskopieras. För mindre lösningar, se afbackup, tob med flera.',
 ('Funktioner:',[
  'Säkerhetskopierar flera datorer parallellt till en mellanlagringsdisk och skriver färdiga kopior en i taget till band så fort bandenheten tillåter. Amanda kan till exempel fylla ett 8 mm-band på cirka 2 GB över ett gränssnitt på cirka 240 kB/s till en värd med stor mellanlagringsdisk på mindre än fyra timmar.',
  'Bygger på vanliga säkerhetskopieringsverktyg: först Unix dump/restore och senare även GNU Tar med flera.',
  'Sköter enkel bandhantering och skriver inte över fel band.',
  'Stöder bandväxlare via ett generellt gränssnitt som enkelt kan anpassas till bandkaruseller, robotar och magasin som kan styras från Unix-kommandoraden.',
  'Anger vilka band som behövs vid återställning och hittar rätt säkerhetskopieavbildning på bandet.',
  'Hanterar fel utan att avbryta allt, även när datorer är nere eller har hängt sig.',
  'Rapporterar resultat och alla fel i detalj till operatörer via e-post.',
  'Anpassar säkerhetskopieringsschemat dynamiskt efter begränsningarna, så det inte behöver justeras manuellt när diskar och datorer läggs till i nätverket.',
  'Innehåller ett kontrollprogram som före körning kontrollerar både bandservern och alla klientdatorer parallellt och skickar en e-postrapport om problem som kan få säkerhetskopieringen att misslyckas.',
  'Kan komprimera säkerhetskopior före eller efter överföring över nätverket med compress eller gzip.',
  'Kan vid behov samordnas med extern säkerhetskopiering på stora tidsdelningsdatorer där fullständiga kopior bör göras när systemet är nere i enanvändarläge, eftersom BSD dump inte är tillförlitligt på aktiva filsystem. Amanda fortsätter ändå att göra de dagliga kopiorna.',
  'Har många andra inställningar och är mycket anpassningsbart.']),
 'DET HÄR PAKETET KRÄVER EN AMANDA-SERVER SOM KÖRS I DITT NÄTVERK.',
 'Viktiga anmärkningar finns i /usr/share/doc/amanda-client/README.Debian.',
 ('Förklaring av föreslagna program:',[
  'gnuplot behövs för att rita diagram över säkerhetskopieringsstatistik'],'-')]),
'cantor':('gränssnitt för matematikprogram',[
 'Cantor låter dig använda dina favoritprogram för matematik i ett elegant arbetsbladsgränssnitt. Dialogrutor hjälper till med vanliga uppgifter, och du kan dela dina arbetsblad med andra.',
 ('Cantor stöder flera matematikprogram som bakändar, tillhandahållna i separata paket:',[
  'Maxima Computer Algebra System (cantor-backend-maxima)',
  'R Project for Statistical Computing (cantor-backend-r)',
  'Sage Mathematics Software (cantor-backend-sage)',
  'Octave (cantor-backend-octave)',
  'Python (cantor-backend-python3)',
  'Scilab (cantor-backend-scilab)',
  'Qalculate! (cantor-backend-qalculate)',
  'Lua (cantor-backend-lua)']),
 'Det här paketet ingår i KDE:s utbildningsmodul.']),
'vlc':('multimediaspelare och strömningsverktyg',[
 'VLC är VideoLAN-projektets mediespelare. Den spelar filer i formaten MPEG, MPEG-2, MPEG-4, DivX, MOV, WMV, QuickTime, WebM, FLAC, MP3 och Ogg/Vorbis samt DVD-skivor, VCD-skivor, poddradio och multimedieströmmar från olika nätverkskällor.',
 'VLC kan också användas som strömningsserver. Den kan kopiera de strömmar den läser och sända dem med multicast över nätverket till andra klienter eller leverera dem via HTTP.',
 ('VLC kan omkoda ljud- och videoformat direkt, både för utsändning och för att ändra filmformat. Paketet stöder de flesta utmatningsmetoder. Ytterligare funktioner kan läggas till med dessa insticksmoduler:',[
  'vlc-plugin-access-extra','vlc-plugin-fluidsynth','vlc-plugin-jack','vlc-plugin-notify','vlc-plugin-samba','vlc-plugin-skins2','vlc-plugin-svg','vlc-plugin-video-splitter','vlc-plugin-visualization'])]),
'elpa-caml':('Emacs-läge för redigering av OCaml-program',[
 'OCaml (Objective Caml) är ett programmeringsspråk med funktionell programmering, föränderliga datastrukturer, algebraiska datatyper och typinferens.',
 'Det här paketet tillhandahåller caml-mode för redigering av OCaml-program i Emacs och XEmacs. Det fungerar också med Caml Light, språket som föregick OCaml.',
 ('Caml-mode stöder:',[
  'Indrag','Kompilering och hämtning av fel','Interaktion med toppnivåtolken','font-lock','imenu'],'-'),
 'Ett annat populärt Emacs-läge för redigering av OCaml-filer är tuareg, som finns i paketet elpa-tuareg.']),
'python3-strictyaml':('strikt, typad YAML-tolk för Python',[
 'StrictYAML är en typsäker YAML-tolk som läser och validerar en begränsad delmängd av YAML-specifikationen.',
 ('Prioriteringar:',[
  'Ett väl utformat API','Att vägra tolka svårlästa och osäkra YAML-funktioner, till exempel det så kallade Norgeproblemet.','Strikt validering av märkspråket och enkel typkonvertering.','Tydliga och läsbara felmeddelanden med kodutdrag och radnummer.','Att fungera som en nästan direkt ersättning för pyyaml, ruamel.yaml eller poyo.','Att kunna läsa YAML, ändra innehållet och skriva tillbaka det med kommentarerna bevarade.','För närvarande prioriteras inte hastighet.'],'-'),
 'Det här paketet installerar biblioteket för Python 3.']),
'libcommons-math-java':('Lättviktiga matematik- och statistikkomponenter för Java',[
 'Commons Math är ett Java-bibliotek med lättviktiga, fristående komponenter för matematik och statistik.',
 ('Commons Math består av en liten uppsättning matematik- och statistikverktyg för programmeringsproblem som dessa:',[
  'Beräkna medelvärden, varianser och annan sammanfattande statistik för en talserie','Anpassa en linje till datapunkter med linjär regression','Hitta en jämn kurva genom en samling punkter (interpolation)','Anpassa en parametrisk modell till mätningar med minsta kvadratmetoden','Lösa ekvationer med reellvärda funktioner, alltså hitta nollställen','Lösa system av linjära ekvationer','Lösa ordinära differentialekvationer','Minimera flerdimensionella funktioner','Generera slumptal med fler begränsningar, till exempel fördelning eller intervall, än vad JDK medger','Generera slumpmässiga urval eller datamängder som liknar data i en indatafil','Utföra statistiska signifikanstester','Använda andra matematiska funktioner, som fakulteter, binomialkoefficienter och specialfunktioner såsom gamma- och betafunktioner'],'-'),
 'Det här ingår i Apache Commons-projektet.']),
'python3-semver':('bibliotek för semantisk versionshantering – Python 3',[
 ('Den här Python-modulen hjälper till att jämföra versioner enligt standarden Semantic Versioning <https://semver.org/>. För ett versionsnummer ”MAJOR.MINOR.PATCH” ökas:',[
  'MAJOR vid inkompatibla ändringar i API:et,','MINOR när funktioner läggs till på ett bakåtkompatibelt sätt,','PATCH vid bakåtkompatibla felrättningar.']),
 'Ytterligare beteckningar för förhandsversioner och byggmetadata kan läggas till formatet ”MAJOR.MINOR.PATCH”.',
 'Det här paketet innehåller modulen för Python 3.']),
'icinga2-ido-mysql':('system för värd- och nätverksövervakning – MySQL-stöd',[
 'Icinga 2 är ett allmänt övervakningsprogram för nätverk av alla storlekar. Icinga 1.x var en avknoppning av Nagios. Den nya generationen har skrivits om från grunden i C++ med stöd för flertrådning och kluster.',
 ('Funktioner:',[
  'Alla standardfunktioner i Icinga och Nagios;','Mycket högre hastighet och bättre skalbarhet än Icinga 1 och Nagios;','Ett nytt, mer lättbegripligt, mallbaserat konfigurationsformat;','Övervakning av tjänster på ICMP (ping) eller TCP-portar (HTTP, NNTP, POP3, SMTP med flera) genom att köra kontroller (se monitoring-plugins*);','Små skript som följer Nagios insticksmoduls-API kan användas som kontrollinsticksmoduler;','Aviseringar om larm för valfria anpassade skript (med exempel);','Inbyggt stöd för Livestatus och Graphite.']),
 'Paketet tillhandahåller IDO-modulen för MySQL-databasen.']),
}

def format_dragonfly(intro,entries):
 return para(intro)+'\n'+'\n'.join('  * '+name+'\n    - '+meaning for name,meaning in entries)

def build():
 source={r['package']:r for r in json.loads((ROOT/'DDTP-fallback-structured-advisory-002.json').read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  parts=[]
  for section in sections:
   if isinstance(section,str):parts.append(para(section))
   elif name=='dragonfly-reverb-lv2':parts.append(format_dragonfly(*section))
   else:parts.append(listing(*section))
  if name=='libcamlp-streams-ocaml':
   parts[0]+='\n'+para('De båda modulerna är avsedda för Camlp4 och Camlp5. Stream kan också användas i handskrivna rekursivt nedstigande syntaxanalysatorer.')
  long='\n .\n'.join(parts)
  issues=structure_issues(row['original_long'],long)
  if issues:raise ValueError(f'{name}: {issues}')
  item=dict(row,local_short=short,local_paragraphs=parts,candidate_short=short,
   candidate_long=long,structured_candidate_long=long,
   structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(short,long),
   language_checked=True,second_pass_checked=False,advisory_only=True,
   provenance='manual English-Swedish correction of exact signed fallback; independent review pending')
  result.append(item)
 return result
if __name__=='__main__':
 out=ROOT/'DDTP-fallback-structured-reviewed-003-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
