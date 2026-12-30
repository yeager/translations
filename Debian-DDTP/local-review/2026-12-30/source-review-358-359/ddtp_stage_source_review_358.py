#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 358."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-358.json'
SOURCE_HASH='92e3dd02b67c17a06a93bff8d9d7735126522cb8d8331479427a5f98d2e90ce2'
REVIEW={'libsword-common': ('Gemensamma inställningar och modularkiv för libsword', ['The SWORD Project är ett bibliotek/API med öppen källkod för bibelprogram som fungerar på flera plattformar (Linux, Windows, Solaris, MacOSX med flera). Antalet gränssnitt växer ständigt (grafiska, textbaserade, webbaserade med flera) och det finns ett bibliotek med över 200 textmoduler.', 'Detta paket innehåller SWORD-konfiguration och det globala modularkivet.'], 'Compared platforms, interfaces and modules.'), 'libsword1.9.0t64': ('API/bibliotek för bibelprogram', ['The SWORD Project är ett bibliotek/API med öppen källkod för bibelprogram som fungerar på flera plattformar (Linux, Windows, Solaris, MacOSX med flera). Antalet gränssnitt växer ständigt (grafiska, textbaserade, webbaserade med flera) och det finns ett bibliotek med över 200 textmoduler.', 'Detta paket innehåller projektets kärnbibliotek. Det innehåller också verktyg för att generera datamoduler. Läs README.Debian för mer information om hur du skaffar andra moduler för SWORD.'], 'Compared core libraries and module utilities.'), 'prometheus-bind-exporter': ('Prometheus-exportör för BIND-serverstatistik', ['En Prometheus-exportör för mätvärden från BIND-servrar (named/dns) v9 och senare, skriven i Go.'], 'Compared server versions and implementation.'), 'python3-geographiclib': ('Geodetiska rutiner från GeographicLib', ['Python-implementation av de geodetiska rutinerna i GeographicLib.', 'Detta är ett bibliotek för att lösa geodetiska problem på en ellipsoidmodell av jorden.', 'Algoritmerna dokumenteras i C. F. F. Karney, [Algorithms for geodesics](https://doi.org/10.1007/s00190-012-0578-z), J. Geodesy **87**(1), 43–55 (2013); [Addenda](https://geographiclib.sourceforge.io/geod-addenda.html).'], 'Compared algorithms, ellipsoid and references.'), 'python3-knack': ('Ramverk för kommandoradsgränssnitt i Python', ['Knack tillhandahåller en uppsättning Python-moduler för att skapa ett anpassat kommandoradsgränssnitt.'], 'Compared framework purpose.'), 'python3-pymediainfo': ('Bibliotek för att hämta multimediametadata – Python 3.x', ['Detta bibliotek är ett enkelt Python-omslag kring MediaInfo-biblioteket.'], 'Compared MediaInfo binding.'), 'python3-cairosvg': ('SVG-konverterare till PDF/PS/PNG baserad på Cairo (Python 3-bibliotek)', ['CairoSVG är en SVG-konverterare baserad på Cairo. Det kan exportera SVG-filer till PDF, PostScript och PNG. Huvuddelen av CairoSVG är en SVG-tolk som försöker följa W3C:s rekommendation SVG 1.1. Därefter ritas resultatet på en Cairo-rityta som kan exporteras till PDF, PostScript, PNG och även SVG.', 'Detta paket innehåller Python 3-versionen av biblioteket.'], 'Compared SVG parsing and output formats.'), 'ruby-actionpack': ('Ramverk för webbflöden och rendering som står för VC i MVC (del av Rails)', ['Action Pack är ett ramverk för webbprogram på Rails. Det har enkla, beprövade konventioner för att bygga och testa MVC-baserade webbprogram. Det fungerar med alla Rack-kompatibla servrar.'], 'Compared MVC and Rack compatibility.'), 'python3-h5netcdf': ('Stöd för netCDF4 via h5py för Python 3', ['Ett Python-gränssnitt för filformatet netCDF4 som läser och skriver lokala eller fjärranslutna HDF5-filer direkt via h5py eller h5pyd, utan att förlita sig på Unidatas netCDF-bibliotek.', 'Detta paket innehåller modulerna för Python 3.'], 'Compared HDF5 access and dependencies.'), 'sloccount': ('Program för att räkna fysiska källkodsrader (SLOC)', ['SLOCCount (uttalas ”sloc-count”) är en uppsättning program för att räkna fysiska källkodsrader (SLOC) i potentiellt stora programvarusystem och är därmed ett ”verktyg för programvarumått” eller ”verktyg för programvarumätning”. SLOCCount kan räkna fysiska SLOC för ett stort antal språk, här listade i alfabetisk ordning, Ada, Assembly, awk, Bourne shell, C, C++, C shell, COBOL, C#, Erlang, Expect, Fortran, Java, lex/flex, LISP (inklusive Scheme), Makefile, Modula3, Objective-C, Pascal, Perl, PHP, Python, Ruby, sed, SQL, Tcl, VHDL, XML, Yacc/Bison.', 'SLOCCount kan automatiskt avgöra om en fil är en källkodsfil och i så fall vilket språk den är skriven i. Därmed kan du analysera stora system helt automatiskt. SLOCCount innehåller också några rapportverktyg som samlar in data och presenterar dem i flera olika format.'], 'Compared supported languages and reporting.'), 'svn2cl': ('Skapa en GNU-liknande ChangeLog från Subversions arkivhistorik', ['Detta verktyg skapar en klassisk GNU-liknande ChangeLog från loggmeddelandena i ett Subversion-arkiv. Det fungerar som ett omslag kring kommandot ”svn log” och tolkar XML-utdata med en XSLT-formatmall. Alternativt kan det generera HTML-utdata.'], 'Compared svn log, XSLT and HTML.'), 'python3-treq': ('Gränssnitt på högre nivå för HTTP-begäranden med Twisted (Python 3)', ['Treq är ett HTTP-bibliotek inspirerat av requests, skrivet ovanpå Twisted. Det tillhandahåller ett enkelt gränssnitt på högre nivå för att göra HTTP-begäranden med Twisted.', 'Detta är paketet för Python 3.'], 'Compared Twisted and requests.'), 'xfce4-mount-plugin': ('Monteringsinsticksprogram för Xfce4-panelen', ['Detta insticksprogram för Xfce visar en lista över olika tillgängliga enheter och ger möjlighet att montera och avmontera dem.'], 'Compared device listing and mount actions.'), 'android-sdk-libsparse-utils': ('Kommandoradsverktyg för att skapa glesa Android-avbilder', ['Kommandoradsverktyg för att skapa glesa avbilder för användning med Android-enheter.', 'Innehåller simg2img, img2simg, simg2simg, simg_dump och append2simg.'], 'Compared sparse images and tool names.')}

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
