#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 296."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-296.json'
SOURCE_HASH='2ab2452ddf4e851c3babfd329c6cae2787196bdfcd32ddb048166d68f10356dd'
REVIEW={'elpa-scala-mode': ('Emacs-huvudläge för redigering av Scala-källkod', ['scala-mode tillhandahåller syntaxmarkering, indrag, kommentarer över flera rader och förflyttningskommandon för Scala-källkod i Emacs. IDE-liknande funktioner finns i lsp-mode, som fungerar tillsammans med detta läge och har stöd för språkservern Scala Metals.'], 'Compared Emacs features and language server.'), 'bpftune': ('Automatisk trimning med BPF', ['bpftune syftar till att erbjuda lättviktig, ständigt aktiv automatisk trimning av systemets beteende genom observation med BPF.', 'bpftune är en bakgrundstjänst som hanterar en uppsättning trimmare. Varje trimmare har en tillhörande uppsättning justerbara parametrar som den hanterar.'], 'Compared BPF observability and tuner management.'), 'cclib': ('Tolkar och algoritmer för beräkningskemi', ['Ett Python-bibliotek som tillhandahåller tolkar för loggfiler från beräkningskemi. Det tillhandahåller också en plattform för att implementera algoritmer oberoende av programpaket.', 'Detta paket innehåller hjälpskript för slutanvändare.', 'Om du letar efter enhetstesterna och datafilerna som hanteras av cclib distribueras de separat i paketet cclib-data i non-free.'], 'Compared library purpose and separate test data.'), 'fonts-fork-awesome': ('Förgrening av ikonfonten och CSS-verktygslådan', ['Fork Awesome är en komplett uppsättning med 718 bildikoner för lättanvända skalbara vektorbilder på webbplatser. Det skapades ursprungligen av Dave Gandy och underhålls nu av en gemenskap.'], 'Compared icon count and attribution.'), 'csvkit': ('Kommandoradsverktyg för att arbeta med CSV', ['csvkit är en uppsättning kommandoradsverktyg för att konvertera till och arbeta med CSV, det främsta tabellformatet.', 'Det är inspirerat av pdftk, gdal och det ursprungliga verktyget csvcut av Joe Germuska och Aaron Bycoffe.', 'Om du behöver göra mer komplexa dataanalyser än csvkit klarar av kan du använda agate.', 'Detta paket tillhandahåller kommandoradsverktygen.'], 'Compared inspirations, limitations and tools.'), 'indent': ('Program för formatering av källkod i C', ['Programmet indent ändrar utseendet på ett C-program genom att infoga eller ta bort blanktecken.', 'indent tillhandahåller också flaggor för att styra justeringen av klammerparenteser och deklarationer, programmets indrag och andra stilparametrar, inklusive formatering av både C- och C++-kommentarer.'], 'Compared formatting options and languages.'), 'gir1.2-dex-1': ('GObject-introspektionsdata för libdex', ['Detta paket innehåller GObject-introspektionsinformation.', 'Den kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.'], 'Compared introspection and dynamic bindings.'), 'king-probe': ('Utvärdera och visualisera packning mellan proteinelementens atomer', ['king-probe är ett program för att utvärdera atompackning, antingen inom eller mellan molekyler. Det skapar "kontaktpunkter" där atomer ligger nära varandra.', 'Programmet king-probe skapar "kontaktpunkter" på atomernas van der Waals-yta där de ligger nära andra atomer. Det läser atomkoordinater i filer i protein databank-format (PDB) och skriver färgkodade punktlistor (spikar där atomer kolliderar) för att inkluderas i en kinemage.'], 'Compared molecular contacts, PDB and kinemage.'), 'jupyter-nbformat': ('Jupyter-anteckningsboksformat (verktyg)', ['Denna programvarukomponent innehåller referensimplementationen av Jupyter-anteckningsboksformatet och Python-API:er för att arbeta med anteckningsböcker.', 'Detta paket installerar verktyget för att signera anteckningsböcker.'], 'Compared reference implementation and signing tool.'), 'libalien-sdl-perl': ('Hjälp för att hämta, bygga och använda SDL-bibliotek', ['Perls motsvarighet till ett metapaket för att tillhandahålla C-biblioteksberoenden för Perl SDL-program.', 'Vid bygge från källkod kan detta paket användas för att identifiera ett installerat SDL och relaterade bibliotek samt hämta deras konfigurationsinställningar. Som binärpaket tillhandahåller det de inbyggda bibliotek som används när detta paket byggs.', 'Detta paket tillhandahåller Perl-modulen Alien::SDL.'], 'Compared build and binary package roles.'), 'libayatana-appindicator-glib2': ('Ayatana-programindikatorer (omimplementation enbart för Glib-2.0)', ['Ett bibliotek och en indikator för att hämta menyer från program och placera dem i panelen.', 'Detta paket innehåller delade bibliotek som ska användas av program.'], 'Compared panel menus and libraries.'), 'libbtrfs0t64': ('Verktyg för filsystemet med kontrollsummor och kopiering vid skrivning (körningsbibliotek)', ['Btrfs är ett filsystem med kopiering vid skrivning för Linux som syftar till att implementera avancerade funktioner med fokus på feltolerans, reparation och enkel administration.', 'Detta paket innehåller det delade användarrymdsbiblioteket libbtrfs.'], 'Compared filesystem properties and library.'), 'libdatetime-hires-perl': ('Modul för att skapa DateTime-objekt med upplösning under en sekund', ['DateTime::HiRes låter dig skapa DateTime-objekt som representerar aktuell tid med en upplösning under en sekund.'], 'Compared time resolution and module names.'), 'libedje-bin': ('EFL-verktyg för layout och animering', ['Edje är ett bibliotek för layout och animering som stöder snabb framställning av upplösningsoberoende gränssnitt med fullständigt animerad grafik. Det är ritmotorn bakom Enlightenment.', 'Detta ingår i Enlightenment Foundation Libraries (EFL).', 'Detta paket innehåller binärfiler för att skapa och felsöka edje-teman.'], 'Compared rendering, EFL and theme utilities.')}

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
