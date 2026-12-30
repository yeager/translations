#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 318."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-318.json'
SOURCE_HASH='7397e33cc32b312f15ca52b024c9e4f147588c4138225a7c68787159735dc914'
REVIEW={'elpa-compat': ('Kompatibilitetsbibliotek för Emacs', ['Detta är källkoden till compat.el, biblioteket för framåtkompatibilitet för (GNU) Emacs Lisp, version 25.1 och senare. Det riktar sig till paketutvecklare som vill använda nyare utvecklingar utan att bryta kompatibiliteten.'], 'Compared version range and audience.'), 'elpa-dart-mode': ('Huvudläge för redigering av Dart-filer', ['Detta paket implementerar ett huvudläge för språket Dart med grundläggande syntaxmarkering och stöd för indrag.'], 'Compared editor features.'), 'ipolish': ('Polsk ordlista för ispell', ['Detta är den polska ordlistan för programmet ispell, version 3.1.04 och senare. Ordlistan innehåller ungefär 200,000 rötter som kan utvecklas till omkring 2,500,000 ord.'], 'Compared version and dictionary sizes.'), 'libaubio5': ('Bibliotek för ljudsegmentering', ['aubio samlar en uppsättning funktioner för segmentering och märkning av ljudsignaler. Biblioteket innehåller en fasvokoder, funktioner för att upptäcka anslag och tonhöjd, en algoritm för taktföljning och andra verktyg för ljudbearbetning.', 'Detta paket tillhandahåller det delade biblioteket libaubio.'], 'Compared signal processing features and library.'), 'libcppunit-dev': ('Bibliotek för enhetstestning i C++ – utvecklingsbibliotek', ['CppUnit är ett enkelt ramverk för att infoga testfall i C++-kod. Det liknar och är inspirerat av xUnit och JUnit.', 'Detta paket innehåller de utvecklingsfiler som behövs för att bygga mot cppunit.'], 'Compared framework origin and development files.'), 'libheap-perl': ('Perl-tillägg för att hålla data delvis sorterade', ['Modulsamlingen Heap tillhandahåller rutiner för att hantera en heap av element. En heap är en delvis sorterad struktur som alltid enkelt kan plocka ut det minsta elementet (eller det största om en omvänd jämförelserutin tillhandahålls).', 'Om samlingen av element ändras dynamiskt har en heap lägre omkostnader än att hålla samlingen fullständigt sorterad.'], 'Compared heap properties and dynamic updates.'), 'libhtml-formattext-withlinks-perl': ('Perl-modul för att konvertera HTML till text med länkar som fotnoter', ['HTML::FormatText::WithLinks tar HTML och omvandlar det till ren text men skriver ut alla länkar i HTML-koden som fotnoter. Som standard försöker den efterlikna formatet från alternativet --dump i den textbaserade webbläsaren lynx.'], 'Compared link footnotes and dump option.'), 'libini-config8': ('INI-filparser för C', ['Biblioteket bearbetar konfigurationsfiler i INI-format till en libcollection-datastruktur.', 'Detta paket ingår i ding-libs, bibliotek som krävs för att SSSD, System Security Services Daemon, ska fungera korrekt.'], 'Compared INI parsing and SSSD relationship.'), 'libreoffice-l10n-et': ('Kontorspaket – språkpaket för estniska', ['LibreOffice är ett fullständigt kontorspaket som tillhandahåller en nästan direkt ersättning för Microsoft(R) Office.', 'Detta paket innehåller lokaliseringen av LibreOffice till estniska. Det innehåller användargränssnittet, mallarna och funktionerna för autotext. (Observera att inte allt detta finns för alla språk.) Du kan byta språk för användargränssnittet med hjälp av lokalsystemet.', 'Stavningsordlistor, avstavningsmönster, synonymordböcker och hjälp ingår inte i detta paket. Några finns i separata paket (myspell-*, hyphen-*, mythes-*, libreoffice-help-*).', 'Om du bara vill kunna kontrollera stavningen med mera på andra språk kan du installera extra ordlistor, avstavningsmönster och synonymordböcker oberoende av språkpaketen.'], 'Compared Estonian locale and excluded resources.'), 'libwebsockets-evlib-uv': ('Lättviktigt C-bibliotek för WebSockets', ['Libwebsockets är ett lättviktigt bibliotek helt i C för både WebSockets-klienter och servrar, byggt för att använda minimalt med processor- och minnesresurser och ge högt dataflöde i båda riktningarna.', 'Detta paket innehåller det delade biblioteket för insticksmodulen evlib_uv.'], 'Compared resource use and plugin library.'), 'live-boot': ('Komponenter för start av livesystem', ['Debian Live-projektet underhåller komponenterna för att bygga Debian-baserade livesystem och själva de officiella Debian Live-avbildningarna.', 'live-boot innehåller komponenterna för att konfigurera ett livesystem under starten (tidig användarrymd). Installera inte detta paket på ditt vanliga system, det är endast avsett att användas i en liveavbildning.', 'Utöver live-boot krävs en bakände för att skapa initrd, till exempel live-boot-initramfs-tools.'], 'Compared boot stage, warning and backend.'), 'live-boot-initramfs-tools': ('Komponenter för start av livesystem (bakände för initramfs-tools)', ['Debian Live-projektet underhåller komponenterna för att bygga Debian-baserade livesystem och själva de officiella Debian Live-avbildningarna.', 'live-boot innehåller komponenterna för att konfigurera ett livesystem under starten (tidig användarrymd). Installera inte detta paket på ditt vanliga system, det är endast avsett att användas i en liveavbildning.', 'Detta paket innehåller bakänden för initramfs-tools.'], 'Compared backend and live-image warning.'), 'miller': ('Verktyg för bearbetning av namnindexerade data', ['Miller (mlr) låter namnindexerade data som CSV-filer bearbetas med funktioner motsvarande sed, awk, cut, join, sort med mera. Det kan konvertera mellan format, bevarar rubriker vid sortering eller omvänd sortering och strömmar data när det är möjligt så att minnesbehovet förblir litet. Det fungerar bra med rör och kan mata in data i "tail -f".'], 'Compared processing features and command names.')}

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
