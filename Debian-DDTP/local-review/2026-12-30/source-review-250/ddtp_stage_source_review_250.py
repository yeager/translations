#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 250."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-250.json'
SOURCE_HASH='b82f6964fd149f44e9dbcf6783378009e2c461bfcb92dc765ce73fbb9a121a6e'
REVIEW={'python3-editorconfig': ('bibliotek för EditorConfig – Python 3', ['EditorConfig gör det enkelt att behålla rätt kodstil när du växlar mellan olika textredigerare och olika projekt.', 'När du utvecklar ett redigeringstillägg för att läsa EditorConfig-filer kan du använda EditorConfigs kärnkod för att hitta och tolka filerna.', 'Detta paket installerar biblioteket för Python 3.'], 'Kodstil, tillägg och Python-version återges.'), 'python3-slepc4py': ('Python 3-bindningar till SLEPc-biblioteken', ['SLEPc är biblioteket för skalbara beräkningar av egenvärdesproblem.', 'Det bygger på PETSc och använder MPI-standarden för all meddelandekommunikation.', 'Detta är ett baspaket som beror på (rekommenderar) Python 3-paketet slepc4py med stöd för antingen reella eller komplexa tal. Det tillhandahåller sökvägen till slepc4py för systemets standardversion av SLEPc, angiven i /usr/lib/slepc. Exportera miljövariabeln SLEPC_DIR för att använda andra versioner.'], 'PETSc, MPI, taltyper, sökväg och miljövariabel återges.'), 'libwoodstox-java': ('högpresterande XML-behandlare', ['Woodstox är en högpresterande XML-behandlare med stöd för validering och namnrymder, förenlig med StAX (JSR-173), med öppen källkod och skriven i Java. XML-behandlare innebär att den hanterar både indata (tolkning) och utdata (skrivning, serialisering) samt stöder uppgifter som validering.'], 'StAX, JSR-173, Java och in- och utdata återges.'), 'netcdf-bin': ('program för att läsa och skriva NetCDF-filer', ['Innehåller programmen ncdump och ncgen som konverterar NetCDF-filer till ASCII respektive tillbaka. NetCDF (network Common Data Form) är ett gränssnitt för åtkomst till vetenskapliga data och ett fritt distribuerat programbibliotek som tillhandahåller en implementation av gränssnittet. NetCDF-biblioteket definierar också ett maskinoberoende format för representation av vetenskapliga data. Tillsammans stöder gränssnittet, biblioteket och formatet skapande av, åtkomst till och delning av vetenskapliga data.'], 'Programnamn, format och funktioner återges.'), 'python3-librt': ('körningsbibliotek för mypyc', ['Detta bibliotek innehåller effektiva C-implementationer av olika klasser och funktioner i Pythons standardbibliotek. Mypyc kan använda dessa snabba implementationer när det kompilerar Python-kod till inbyggda tilläggsmoduler.', 'Mypyc-kompilatorn ingår i ”mypy-distributionen”:\nhttps://pypi.org/project/mypy'], 'C-implementationer, kompileringsmål och URL återges.'), 'fonts-nakula': ('fritt Unicode-kompatibelt devanagaritypsnitt', ['Detta paket tillhandahåller ett typsnitt för devanagariskriften som används för att skriva hindi, marathi och sanskrit.', 'Nakula följer Mumbai-stilen av devanagari med rundade glyfer och liten variation mellan tunna och tjocka streck.'], 'Språk och typsnittets stil återges.'), 'wlogout': ('utloggningsmeny för Wayland-miljöer', ['En utloggningsmeny för Wayland-miljöer som enkelt kan utformas med filen style.css.'], 'Wayland och filnamnet style.css återges.'), 'glyrc': ('kommandoradsgränssnitt till libglyr', ['Glyr är ett bibliotek för att hämta musikrelaterade metadata från flera nätleverantörer (Amazon, Discogs, Musicbrainz med flera).', 'Det kan användas i mediespelare för att hämta omslagsbilder, sångtexter, biografier och mycket mer.', 'Detta paket innehåller ett kommandoradsgränssnitt till biblioteket.'], 'Leverantörer, metadatatyper och gränssnitt återges.'), 'hylafax-client': ('flexibel klient/server-programvara för fax – klientverktyg', ['HylaFAX-klientprogramvaran kommunicerar med en HylaFAX-server via TCP/IP.', 'HylaFAX stöder sändning och mottagning av fax, hämtning av fax på begäran och sändning av alfanumeriska personsökarmeddelanden.'], 'TCP/IP, faxfunktioner och personsökarmeddelanden återges.'), 'kmplot': ('ritverktyg för matematiska funktioner i KDE', ['KmPlot är ett kraftfullt matematiskt ritverktyg för KDE som kan rita flera funktioner samtidigt och kombinera dem till nya funktioner.', 'Det stöder kartesiska, parametriska och differentialfunktioner samt funktioner med polära koordinater. Grafer skrivs ut med hög precision och korrekt bildförhållande.', 'KmPlot har också numeriska och visuella funktioner för att exempelvis fylla och beräkna arean mellan grafen och den första axeln, hitta maxima och minima, ändra funktionsparametrar dynamiskt samt rita derivator och integralfunktioner.', 'Detta paket ingår i KDE:s utbildningsmodul.'], 'Funktionstyper, utskrift, beräkningar och KDE-modul återges.'), 'elpa-cmake-mode': ('Emacs huvudläge för redigering av CMake-källkod', ['cmake-mode tillhandahåller syntaxmarkering och indragning för källfilerna CMakeLists.txt och *.cmake.'], 'Lägesnamnet och båda filnamnsmönstren återges.'), 'kwin-decoration-oxygen': ('KWin-fönsterdekoration för skrivbordstemat Oxygen', ['Skrivbordstemat Oxygen används av Plasma och annan KDE-programvara.', 'Detta paket innehåller KWin-dekorationen och inställningsmodulerna.'], 'Oxygen, Plasma, KWin och inställningsmoduler återges.'), 'lib32ubsan1': ('UBSan – kontroll av odefinierat beteende (32 bitar)', ['UndefinedBehaviorSanitizer kan aktiveras med -fsanitize=undefined. Olika beräkningar instrumenteras för att upptäcka odefinierat beteende vid körning. Tillgängligt för C och C++.'], 'Kompilatorflaggan, körningskontrollen och språken återges.'), 'libgnupg-interface-perl': ('Perl-gränssnitt till GnuPG', ['GnuPG::Interface och dess tillhörande moduler är utformade för att ge en objektorienterad metod för att interagera med GnuPG. De kan bland annat kryptera, signera, dekryptera, verifiera och tolka nyckellistor.'], 'Samtliga angivna funktioner och modulnamnet återges.')}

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
