#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 419."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={
'ruby-oj': ('Snabb JSON-parser och serialiserare för Ruby',
 ['JSON (JavaScript Object Notation) är en textbaserad öppen standard för informationsutbyte i ett '
  'människoläsbart format.',
  'Oj (Optimized JSON) är ett Ruby-bibliotek som har utvecklats för snabb hantering av JSON vid parsning av '
  'JSON och serialisering av objekt.']),
'libcivetweb1': ('Inbäddningsbar webbserver med valfritt stöd för CGI, SSL och Lua (bibliotek)',
 ['CivetWeb är en lättanvänd och kraftfull webbserver som kan bäddas in i C- och C++-program och har '
  'valfritt stöd för CGI, SSL och Lua. CivetWeb har en MIT-licens som tillåter fri användning och '
  'modifiering.',
  'Utvecklare kan använda CivetWeb som bibliotek för att lägga till webbserverfunktioner i ett befintligt '
  'program.',
  'Slutanvändare kan också använda den som en fristående webbserver på en Windows- eller Linux-dator. Den '
  'finns som en enda körbar fil och behöver inte installeras.',
  'Det här paketet innehåller det delade biblioteket för civetweb.']),
'libdbix-class-perl': ('Utbyggbar och flexibel mappare mellan objekt och relationer',
 ['DBIx::Class mappar SQL till objektorienterade strukturer med ett objekt-API inspirerat av Class::DBI (och '
  'ett kompatibilitetslager som underlättar portning) samt ett API för resultatuppsättningar som möjliggör '
  'abstrakt inkapsling av databasoperationer. Målet är att uttrycka frågor i koden på ett så Perl-likt sätt '
  'som möjligt och samtidigt ge tillgång till så många av databasens funktioner som möjligt, däribland '
  'hämtning av relaterade poster från flera tabeller i en enda fråga samt stöd för JOIN, LEFT JOIN, COUNT, '
  'DISTINCT, GROUP BY och HAVING.',
  'DBIx::Class kan hantera primärnycklar och främmande nycklar med flera kolumner, komplexa frågor och '
  'sidindelning på databasnivå. Det försöker bara fråga databasen efter det du uttryckligen har begärt. Om '
  'en resultatuppsättning används som iterator hämtas rader från satsreferensen först när de efterfrågas för '
  'att minimera minnesanvändningen. Det stöder automatisk uppräkning för SQLite, MySQL, PostgreSQL, Oracle, '
  'SQL Server och DB2 och är känt för att användas i produktion på åtminstone de fyra första. Det är också '
  'direkt säkert för både fork och trådar, även om din DBD kanske inte är det.']),
'luanti-data': ('Sandlådespel med block, flera spelare och en oändlig värld (datafiler)',
 ['Luanti är ett Minecraft-inspirerat spel som har skrivits från grunden och licensierats under LGPL '
  '(version 2.1 eller senare). Det stöder både överlevnads- och kreativt läge samt flerspelarläge, dynamisk '
  'belysning och en ”oändlig” kartgenerator.',
  'Dessa filer används av både klient- och serverpaketen och omfattar bland annat texturer, andra '
  'grafikfiler och standardmodifieringar.']),
'libapache2-mod-jk': ('Anslutningsmodul för Apache 2 och Tomcats Java-servletmotor',
 ['Apache Tomcat är referensimplementeringen för specifikationen Java Servlet och JavaServer Pages (JSP) '
  'från Apache Jakarta-projektet.',
  'Det här paketet innehåller en Apache 2-modul (mod_jk) som vidarebefordrar förfrågningar från Apache till '
  'Tomcat via AJP 1.3 eller 1.4. Den kan kommunicera med Tomcat på den lokala datorn eller med en '
  'fjärrinstans via TCP.']),
'libdom4j-java': ('Flexibelt XML-ramverk för Java',
 ['dom4j är ett bibliotek för arbete med XML, XPath och XSLT på Java-plattformen. Det använder Java '
  'Collections Framework och har fullt stöd för DOM, SAX och JAXP.']),
'libio-prompter-perl': ('Perl-modul för att visa en prompt, läsa och rensa indata samt returnera dem',
 ['IO::Prompter exporterar en enda subrutin, prompt, som skriver ut en prompt (endast om programmets valda '
  'in- och utdataströmmar är anslutna till en terminal), läser in data, tar bort den avslutande '
  'radbrytningen och returnerar ett objekt som representerar texten.']),
'python3-pypandoc': ('Enkelt gränssnitt till pandoc (Python 3.x)',
 ['pypandoc tillhandahåller ett Python-gränssnitt till pandoc, en universell dokumentkonverterare med stöd '
  'för de flesta märkspråk.',
  'Detta paket innehåller Python 3.x-versionen av pypandoc.']),
'qterminal-l10n': ('Språkpaket för qterminal',
 ['Översättningsfilerna för qterminal.',
  'Det här paketet innehåller de översättningsfiler som behövs för qterminal.']),
'libgtk2.0-dev': ('Utvecklingsfiler för GTK-biblioteket',
 ['GTK är en verktygslåda för flera plattformar för att skapa grafiska användargränssnitt. Med en komplett '
  'uppsättning gränssnittskomponenter passar GTK för allt från små engångsverktyg till kompletta '
  'programpaket.',
  'Det här paketet innehåller de headerfiler och statiska bibliotek som behövs för att utveckla '
  'GTK-program.']),
'librelaxng-datatype-java': ('Java-gränssnitt för datatyper i RELAX NG',
 ['RELAX NG är ett schemaspråk för XML. Det här biblioteket är ett Java-gränssnitt för att beskriva '
  'datatyper i RELAX NG.']),
'monitoring-plugins-systemd': ('Systemd-insticksmodul för Nagios-kompatibla övervakningssystem',
 ['Den här systemd-kontrollen för Nagios-kompatibla övervakningssystem rapporterar till övervakningssystemet '
  'om systemd är i försämrat tillstånd. Den kan också användas för att övervaka enskilda systemd-tjänster '
  'och timerenheter.']),
'r-cran-rbibutils': ('Läs BibTeX-filer och konvertera mellan bibliografiformat',
 ['Läs och skriv BibTeX-filer. Konvertera mellan bibliografiformat, däribland BibTeX, BibLaTeX, PubMed, '
  'EndNote och Bibentry. Innehåller en portning av verktygen bibutils av Chris Putnam '
  '<https://sourceforge.net/projects/bibutils/>. Stöder alla bibliografiformat och teckenkodningar som '
  'implementerats i bibutils.']),
'distrobox': ('Verktyg för containerbaserade kommandoradsmiljöer på Linux',
 ['Använd valfri Linux-distribution i terminalen. Distrobox använder podman eller docker för att skapa '
  'containrar med den Linux-distribution du väljer. Containern integreras nära med värdsystemet och gör det '
  'möjligt att dela användarens HOME-katalog, extern lagring, externa USB-enheter, grafiska program '
  '(X11/Wayland) och ljud.']),
'labwc': ('Wayland-kompositor med överlappande fönster',
 ['Labwc är en wlroots-baserad kompositor för Wayland som låter fönster överlappa varandra och är inspirerad '
  'av Openbox.',
  'Den är lättviktig och fristående med fokus på att ordna överlappande fönster och rita vissa '
  'fönsterdekorationer. Den avstår från funktioner som ikoner (utom fönsterknappar), animationer, dekorativa '
  'gradienter och andra alternativ som inte behövs för att återge vanliga teman på ett rimligt sätt. För '
  'paneler, skärmdumpar, bakgrundsbilder och liknande förlitar den sig på klienter för att skapa en '
  'fullständig skrivbordsmiljö.']),
}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-419.json').read_text()):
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
