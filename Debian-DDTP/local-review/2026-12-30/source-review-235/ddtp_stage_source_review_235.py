#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 235."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-235.json'
SOURCE_HASH='85dcb9b7c8d7c37011f834f31a204fdfdaa7b8761e74de27f279b5460cc73219'
REVIEW={'libimagequant-dev': ('bibliotek för palettkvantisering (utvecklingsfiler)', ['Ett litet, portabelt C-bibliotek för högkvalitativ konvertering av RGBA-bilder till 8-bitars bilder med indexerade färger (palett).', 'Biblioteket används av pngquant och andra PNG-optimerare.', 'Detta paket innehåller utvecklingsfilerna.'], 'Bildformat och bibliotekets användare återges.'), 'libjavascriptcoregtk-4.1-dev': ('JavaScript-motorbibliotek från WebKitGTK – utvecklingsfiler', ['JavaScriptCore är JavaScript-motorn som används i WebKit. Den består av en lexikal analysator, en parser, en starttolk (LLInt), en grundläggande JIT-kompilator, en optimerande JIT-kompilator med låg latens (DFG) och en optimerande JIT-kompilator med hög genomströmning (FTL).', 'Denna version kommer från GTK-portningen av WebKit (API-version 4.1).', 'Detta paket innehåller utvecklingsfilerna.'], 'Motorns komponenter och API-version bevaras.'), 'libmarisa1': ('C++-bibliotek med en implementation av MARISA', ['Matching Algorithm with Recursively Implemented StorAge (MARISA) är en statisk och utrymmeseffektiv trie-datastruktur.', 'Detta paket innehåller ett C++-bibliotek med en implementation av MARISA.'], 'Datastruktur och språk återges.'), 'libpam-python': ('gör det möjligt att skriva PAM-moduler i Python', ['Denna PAM-modul kör Python-tolken och gör det därmed möjligt att skriva PAM-moduler i Python. Eftersom Python medför en betydande extra belastning riktar den sig till systemadministratörer som skriver PAM-moduler för enstaka ändamål. Om du gör det bör du troligen också installera dokumentationen i libpam-python-doc.'], 'Tolkens roll, målgruppen och dokumentationspaketet återges.'), 'libposix-atfork-perl': ('registrerar krokar vid fork(2)', ['POSIX::AtFork är ett gränssnitt till pthread_atfork(3), som registrerar hanterare som anropas före och efter fork(2).'], 'Funktionsnamn och tidpunkter återges.'), 'linux-headers-7.3.9+deb14-common': ('gemensamma huvudfiler för Linux 7.3.9+deb14', ['Detta paket tillhandahåller de gemensamma kärnhuvudfilerna för Linux-kärnan version 7.3.9+deb14, som vanligen används för att bygga kärnmoduler utanför kärnträdet. Filerna installeras i /usr/src/linux-headers-7.3.9+deb14-common.', 'För att få en komplett uppsättning huvudfiler måste du också installera paketet linux-headers-7.3.9+deb14-(flavour) som motsvarar den kärnvariant du tänker bygga för.'], 'Kärnversion, sökväg och variantkrav återges.'), 'mustang-plug': ('styr Fender Mustang-förstärkare', ['PLUG skapades ursprungligen som en Linux-ersättning för programvaran Fender FUSE för gitarrförstärkaren Fender Mustang. Det Qt5-baserade grafiska gränssnittet gör det möjligt att styra förstärkaren och effektstegen för alla Mustang-förstärkare från I till V.'], 'Produktnamn, gränssnitt och modellintervall återges.'), 'python3-pydevd': ('felsökare som används av debugpy', ['Detta är felsökaren som ligger till grund för debugpy, som bland annat används av IPython och Spyder.', 'Paketet kan också användas för fjärrfelsökning genom anslutning från en utvecklingsmiljö (IDE).'], 'Felsökarens relation till debugpy och fjärrfelsökning återges.'), 'source-highlight': ('konverterar källkod till ett syntaxmarkerat dokument', ['Programmet tar en källkodsfil och skapar ett dokument med syntaxmarkering.', 'Det stöder syntaxmarkering för över 100 filformat, däribland större programmeringsspråk, märkspråksformat och konfigurationsfilsformat. Följande utdataformat stöds: HTML, XHTML, LaTeX, Texinfo, ANSI-färgsekvenser och DocBook.'], 'Antalet format och samtliga utdataformat återges.'), 'step': ('interaktiv fysiksimulator för KDE', ['Med Step kan du både lära dig och få en känsla för hur fysiken fungerar. Placera några kroppar i scenen, lägg till krafter som gravitation eller fjäderkrafter och klicka sedan på ”Simulate”. Step visar hur scenen utvecklas enligt fysikens lagar. Du kan ändra alla egenskaper hos kropparna och krafterna i experimentet, även under simuleringen, och se hur det påverkar experimentets utveckling.', 'Detta paket ingår i KDE:s utbildningsmodul.'], 'Interaktion, krafter och simulering återges.'), 'thunderbird-l10n-ru': ('ryskt språkpaket för Thunderbird', ['Thunderbird är en e-postklient som får distribueras fritt. Målet med Thunderbird är att skapa ett fristående e-postprogram för flera plattformar med hjälp av gränssnittsspråket XUL.', 'Detta paket innehåller den ryska lokaliseringen av Thunderbird.'], 'Plattformsstöd, XUL och språk återges.'), 'aspell-cs': ('tjeckisk ordbok för GNU Aspell', ['Detta paket innehåller alla filer som behövs för att lägga till stöd för tjeckiska i stavningskontrollen GNU Aspell.'], 'Språk och stavningskontroll återges.'), 'errands': ('enkelt uppgiftsprogram för GNOME', ['Errands är ett program för att hantera uppgifter för dem som föredrar enkelhet. Det kan valfritt synkronisera med en CalDAV- eller NextCloud-server.', 'Errands är ett program i GNOME Circle.'], 'Synkroniseringsalternativ och projekttillhörighet återges.'), 'libgda-5.0-common': ('bibliotek för dataabstraktion baserat på GLib – gemensamma filer', ['libgda är ett förhållandevis litet bibliotek för databasabstraktion och databasåtkomst som är integrerat i GLib:s objektmodell. Det kan användas för att extrahera metadata och hämta information om alla databasobjekt på ett enhetligt sätt, samt som ett ODBC-liknande omslag för att komma åt data i olika databasmotorer via ett enklare API.', 'Detta paket innehåller gemensamma filer för libgda.'], 'Metadata, databasåtkomst och gemensamma filer återges.')}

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
