#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 398."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-398.json'
SOURCE_HASH='8902bdb87482d9d8f7bd1fae95130a51744e45b86fe514fc4818e6d24db0a83b'
REVIEW={'libcodec2-dev': ('Utvecklingsfiler för Codec2-biblioteket', ['Codec2 är en ljudkodek särskilt utformad för att komprimera tal vid mycket låga bithastigheter för tillämpningar som digital talradio.', 'Detta paket tillhandahåller Codec2-bibliotekets headerfiler och utvecklingsfiler.'], 'Compared codec purpose and headers.'), 'libdrumstick-widgets2t64': ('Qt6/C++-omslag för ALSA-sekvenseraren (komponenter)', ['Detta bibliotek är ett C++-omslag kring ALSA-bibliotekets sekvenserargränssnitt som använder Qt6-objekt, idiom och stil. ALSA-sekvenseraren ger programvarustöd för MIDI-teknik på Linux. Kompletterande klasser för bearbetning av RMI- och WRK-filer ingår också.', 'Detta paket innehåller det delade biblioteket drumstick widgets.'], 'Compared Qt6, MIDI and file formats.'), 'fonts-inter-variable': ('Typsnittsfamiljen Inter (variabelt typsnitt)', ['Detta är ett typsnitt särskilt utformat för användargränssnitt med fokus på hög läsbarhet för liten till medelstor text på datorskärmar.', 'Familjen har hög x-höjd för att underlätta läsbarheten hos text med blandade versaler och gemener samt hos gemener. Flera OpenType-funktioner tillhandahålls också, såsom kontextberoende alternativa tecken som anpassar interpunktionen efter omgivande glyfers form, genomstruken nolla för att skilja ”0” från ”o”, tabellsiffror med mera.', 'Detta är typsnittets VF-variant.'], 'Compared x-height and OpenType features.'), 'gir1.2-gda-5.0': ('GLib-baserat dataabstraktionsbibliotek – GObject-introspektion', ['libgda är ett förhållandevis litet bibliotek för databasabstraktion och åtkomst som är integrerat i GLibs objektmodell. Det kan användas som metadataextraherare för att få information om alla databasobjekt på ett enhetligt sätt och som ett ODBC-liknande omslag för att komma åt data i olika databasmotorer via ett enklare API.', 'Detta paket innehåller introspektionsdata för libgda.'], 'Compared metadata extraction and introspection.'), 'gnome-shell-extension-arc-menu': ('Skaltillägg som tillhandahåller en panelmeny', ['GNOME Arc Menu är ett tillägg för GNOME Shell som utformats för att ersätta standardmenyn i GNOME 3. Tillägget tillför fördelar jämfört med standardmenyn i GNOME 3, däribland den länge efterlängtade sökfunktionen och snabb åtkomst till filer på systemet, den aktuella inloggade användaren, programcentralen och systeminställningarna samt andra funktioner som kan nås från inställningsmenyn.'], 'Compared menu features.'), 'indi-sx': ('INDI-drivrutin för Starlight Xpress CCD och filterhjul', ['Detta paket innehåller INDI-drivrutinen för Starlight Xpress CCD och filterhjul.', 'Drivrutinen är kompatibel med alla INDI-klienter, såsom KStars eller Xephem.'], 'Compared device and INDI clients.'), 'libbelcard1': ('Bibliotek för bearbetning av standardformatet vCard', ['Belcard är ett C++-bibliotek för att bearbeta standardformatet vCard.', 'Paketet är förmodligen inte användbart utanför Belledonne Communications samling bibliotek och program.', 'Detta paket innehåller det delade biblioteket.'], 'Compared format and scope.'), 'libnb-org-openide-util-lookup-java': ('Hjälpklasser för uppslagning från NetBeans-plattformen', ['NetBeans-plattformen är en uppsättning moduler som var och en tillhandahåller egna API:er och fungerar tillsammans eller fristående. Detta paket tillhandahåller några hjälpfunktioner för uppslagning och används av modulerna som utgör plattformen.'], 'Compared lookup utilities and platform.'), 'libcjson-dev': ('Mycket lättviktig JSON-tolk i ANSI C (utvecklingsfiler)', ['cJSON är en mycket lättviktig JSON-tolk.', 'Den syftar till att vara så enkel som möjligt för att klara uppgiften.', 'Den består av en enda C-fil och en enda headerfil.', 'Detta paket innehåller cJSON:s headerfiler.'], 'Compared implementation and file counts.'), 'libdrumstick-alsa2t64': ('Qt6/C++-omslag för ALSA-sekvenseraren (delat bibliotek)', ['Detta bibliotek är ett C++-omslag kring ALSA-bibliotekets sekvenserargränssnitt som använder Qt6-objekt, idiom och stil. ALSA-sekvenseraren ger programvarustöd för MIDI-teknik på Linux. Kompletterande klasser för bearbetning av RMI- och WRK-filer ingår också.', 'Detta paket innehåller det delade biblioteket.'], 'Compared Qt6 and MIDI support.'), 'libseat-dev': ('Flexibelt bibliotek för hantering av arbetsplatser och användare (utvecklingsfiler)', ['Utvecklingsfiler för libseat-gränssnittet.'], 'Compared interface development files.'), 'libghc-integer-logarithms-dev': ('Heltalslogaritmer', ['Math.NumberTheory.Logarithms och Math.NumberTheory.Powers.Integer från paketet arithmoi.', 'Tillhandahåller också modulerna GHC.Integer.Logarithms.Compat och Math.NumberTheory.Power.Natural samt några ytterligare funktioner i migrerade moduler.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.'], 'Compared module names and Haskell library.'), 'libgranite-7-7': ('Utökning av GTK4-biblioteken', ['Granite-7 är en utökning av GTK4. Bland annat tillhandahåller det komplexa komponenter och bekvämlighetsfunktioner utformade för program byggda för elementary OS.', 'Detta paket innehåller det delade biblioteket.'], 'Compared Granite and elementary OS.')}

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
