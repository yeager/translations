#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 417."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={
'python3-wsproto': ('Tillståndsmaskinbaserad WebSockets-protokollimplementering (Python 3)',[
'En protokollstack för WebSocket, helt implementerad i Python. Den är skriven från grunden för att kunna bäddas in i valfritt program och göra det möjligt att kommunicera via WebSockets enligt RFC6455, oavsett vilket programmeringsparadigm programmet använder.',
'Detta är Python 3-paketet.']),
'python3-pycparser': ('C-parser i Python 3',[
'pycparser är en fullständig parser för språket C, skriven helt i Python med hjälp av parserbiblioteket PLY. Den tolkar C-kod till ett abstrakt syntaxträd (AST) och kan fungera som front-end för C-kompilatorer eller analysverktyg.',
'Detta paket innehåller Python 3-versionen.']),
'gnome-tour': ('Guidad tur och välkomstvärd för GNOME',[
'Detta enkla program har ingått i den första uppstartens användarupplevelse i GNOME sedan version 3.38.']),
'meld': ('Grafiskt verktyg för att jämföra och slå samman filer',[
'Meld är ett grafiskt program för att visa skillnader och slå samman filer på GNOME-skrivbordet. Det stöder jämförelser av 2 eller 3 filer, rekursiva katalogjämförelser och jämförelser av kataloger under versionshantering (Bazaar, Codeville, CVS, Darcs, Fossil SCM, Git, Mercurial, Monotone, Subversion). Det kan också manuellt och automatiskt slå samman skillnader mellan filer.']),
'libappconfig-perl': ('Perl-modul för hantering av konfigurationsfiler och kommandoradsargument',[
'AppConfig är en samling Perl5-moduler för att läsa konfigurationsfiler och tolka kommandoradsargument. Observera att skrivning av konfigurationsfiler för närvarande inte stöds.',
'AppConfig stöder en flexibel syntax för konfigurationsfiler med stöd för flaggor (booleska värden) samt en- och flervärdesposter (listor eller hashvärden). Ett standardvärde och en valideringsrutin eller ett reguljärt uttryck kan anges för varje alternativ.',
'Miljövariabler, filvariabler och tilde (~) stöds och kan användas för utvalda konfigurationsalternativ. För långa textblock kan du också använda Perls HEREDOC-syntax. Det finns dessutom en mekanism för att använda alla dessa funktioner via CGI.']),
'libemail-simple-perl': ('Modul för att tolka RFC2822-huvuden och meddelandeformat',[
'Email::Simple är det första resultatet från Perl Email Project, som uppstod som en reaktion på komplexiteten och de allt fler felen i Mail::*-modulerna. Email::*-modulerna är i stället avsedda att vara enkla att använda och underhålla, avskalade, snabba, korrekta och ha så få externa beroenden som möjligt.']),
'emacs-nox': ('GNU Emacs-redigerare (utan GUI-stöd)',[
'GNU Emacs är en utbyggbar, självdokumenterande textredigerare. Detta paket innehåller en version av Emacs som kompilerats utan stöd för X och endast tillhandahåller ett textbaserat terminalgränssnitt.']),
'xdelta3': ('Diff-verktyg som fungerar med binära filer',[
'Xdelta3 är en uppsättning verktyg som är utformade för att beräkna skillnader mellan binärfiler. Dessa skillnader (deltafiler) liknar utdata från programmet ”diff” genom att de kan användas för att lagra och överföra enbart skillnaderna mellan filer. De deltafiler som Xdelta3 hanterar lagras i formatet RFC3284 (VCDIFF).']),
'php-composer-xdebug-handler': ('Startar om en process utan Xdebug',[
'Detta bibliotek har brutits ut ur Composer. Det används för att starta om en CLI-process utan att läsa in Xdebug-tillägget.',
'Composer hjälper dig att deklarera, hantera och installera beroenden för PHP-projekt så att du alltid har rätt programvarustapel överallt.']),
'minicom': ('Menystyrt program för seriell kommunikation',[
'Minicom är ett textbaserat program för seriell kommunikation, modellerat efter MS-DOS-programmet Telix. Det styr modem och seriella konsoler genom ett menystyrt fullskärmsgränssnitt och emulerar ANSI- och VT102-terminaler.',
'En uppringningskatalog med automatisk återuppringning, ett skriptspråk för att automatisera inloggningar och andra utbyten, loggning till fil, ommappningsbara tangentbindningar och en konfigurerbar statusrad ingår. Filöverföringar förlitar sig på externa hjälpprogram för X-, Y- och ZMODEM, såsom de i paketet lrzsz.']),
'python3-mpi4py': ('Bindningar för standarden Message Passing Interface (MPI)',[
'MPI för Python (mpi4py) tillhandahåller bindningar för standarden Message Passing Interface (MPI) för programspråket Python, vilket gör det möjligt för Python-program att utnyttja flera processorer.',
'mpi4py bygger på MPI-1/MPI-2-specifikationen och tillhandahåller ett objektorienterat gränssnitt som nära följer MPI-2:s C++-bindningar. Det stöder punkt-till-punkt-kommunikation (sändning, mottagning) och kollektiv kommunikation (sändning till alla, spridning, insamling) för alla Python-objekt som kan serialiseras med pickle, samt optimerad kommunikation för Python-objekt som exponerar gränssnittet för en ensegmentsbuffert (NumPy-matriser, inbyggda byte-, sträng- och arrayobjekt).']),
'elpa-yaml-mode': ('Emacs-huvudläge för YAML-filer',[
'Detta paket tillhandahåller ett huvudläge för Emacs för redigering av filer i dataformatet YAML. Det har syntaxmarkering och automatisk indragning.']),
'suricata': ('Nästa generations verktyg för intrångsdetektering och intrångsförebyggande',[
'Suricata är ett nätverksbaserat intrångsdetekteringssystem (IDS). Det bygger på regler och är fullt kompatibelt med snort-regler för att upptäcka olika typer av attacker och sonderingar genom att söka i paketens innehåll.',
'Det kan också användas som ett intrångsförebyggande system (IPS) och som brandvägg på högre nivå.',
'Denna nya motor stöder multitrådning, automatisk protokollavkänning (IP, TCP, UDP, ICMP, HTTP, TLS, FTP och SMB), Gzip-dekomprimering och snabb IP-matchning samt inom kort även hårdvaruacceleration på CUDA- och OpenCL-GPU-kort.',
'I denna version är stöd för inline (NFQUEUE) aktiverat.']),
'ispanish': ('Spansk ordbok för ispell',[
'Detta är den spanska ordboken för stavningskontrollen ispell. Sammanställd av Santiago Rodriguez och Jesus Carretero.']),
'occt-misc': ('Diverse filer för OCCT CAE-plattformens delade bibliotek',[
'Open CASCADE Technology är en svit för 3D-yt- och solidmodellering, visualisering, datautbyte och snabb programutveckling. Det är en utmärkt plattform för utveckling av programvara för numerisk simulering, däribland CAD/CAM/CAE, AEC och GIS, samt PDM-program.',
'Detta paket innehåller resursfiler.']),
'supertuxkart-data': ('3D-arkadracingspel med olika karaktärer, banor och spellägen (data)',[
'Kartbilar. Nitro. Action! SuperTuxKart är ett 3D-arkadracingspel med öppen källkod som erbjuder en mängd olika karaktärer, banor och spellägen. Målet är att skapa ett spel som är roligare än realistiskt och ger en underhållande upplevelse för alla åldrar.',
'Upptäck en undervattensvärlds mysterier eller kör genom djunglerna i Val Verde och besök det berömda Cocoa Temple. Tävla under jord eller i ett rymdskepp, genom ett lantligt jordbrukslandskap eller på en underlig främmande planet. Vila sedan under palmerna på stranden och se de andra kartbilarna köra om dig. Men ät inte bananerna! Se upp för bowlingklot, sugproppar, tuggummi och kakor som motståndarna kastar.',
'Du kan köra ett enskilt lopp mot andra kartbilar, tävla i någon av flera Grand Prix-serier, försöka slå rekordet i tidslopp på egen hand, spela i stridsläge mot datorn eller dina vänner och mycket mer! För en större utmaning kan du tävla på nätet mot spelare från hela världen och visa dina färdigheter som förare.',
'Detta paket innehåller datafiler för SuperTuxKart.']),
}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-417.json').read_text()):
   name=raw['package']
   if name not in REVIEW or name in existing:continue
   short,paras=REVIEW[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Compared Ubuntu suggestion with Debian source and corrected wording and technical terms.',
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
