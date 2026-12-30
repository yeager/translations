#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 300."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-300.json'
SOURCE_HASH='58e7e0d17d1ba3f873e6c69021b610a1b13d889b554b8e81afc62f64350bea5e'
REVIEW={'prrte-common': ('PMix Reference Run Time Environment – gemensamma filer', ['PMIx är OpenMPI:s implementation av det exaskaliga API:t för Process Management Interface (PMI). Detta paket tillhandahåller plattformsoberoende filer för Reference Run Time Environment.'], 'Compared PMI and platform-independent files.'), 'udhcpc': ('Tillhandahåller Busybox DHCP-klient', ['Busybox innehåller en mycket liten men fullt fungerande RFC-kompatibel DHCP-klient, udhcpc.', 'Detta paket innehåller de kopplingar som behövs för att använda Busybox udhcpc som DHCP-klient i systemet genom att tillhandahålla lämpliga symboliska länkar och skript.'], 'Compared client and system integration.'), 'pycodestyle': ('Kontroll av Pythons stilguide (tidigare kallat pep8)', ['Har en insticksmodulsarkitektur som gör det enkelt att lägga till nya kontroller. Maskinläsbara utdata listar radnumren för felens placering. Består av endast en Python-fil och kräver enbart standardbiblioteket.'], 'Compared architecture and output.'), 'python3-guessit': ('Bibliotek för att gissa information från videofilnamn (Python 3)', ['GuessIt är ett Python-bibliotek som försöker extrahera så mycket information som möjligt från en videofil. Det har en kraftfull filnamnsmatchare som gör det möjligt att gissa många metadata enbart utifrån filnamnet. Matcharen fungerar med både filmer och tv-serieavsnitt.', 'Detta paket innehåller Python 3-modulen.', 'Det innehåller också binärfilen "guessit" för att använda biblioteket.'], 'Compared metadata matching and included executable.'), 'routino-common': ('Routino-data', ['Routino är ett program för att hitta en väg mellan två punkter med hjälp av de topografiska data som samlats in av OpenStreetMap', 'Detta paket tillhandahåller gemensamma data för Routino.'], 'Compared OpenStreetMap attribution and common data.'), 'xloadimage': ('Visare för grafikfiler under X11', ['Kan visa filer i formaten png, jpeg, gif, tiff, niff, sunraster, fbm, cmuraster, pbm, faces, rle, xwd, vff, mcidas, vicar, pcx, gem, macpaint, xpm och xbm. Kan visa bilder, lägga dem på rotfönstret eller dumpa dem. Utför olika bearbetningar, bland annat beskärning, rastrering, minskning av färgdjup, zoomning, ljusare och mörkare bilder samt sammanslagning.', 'Innehåller xsetbg, xview och uufilter.'], 'Compared formats, operations and included tools.'), 'rubberband-lv2': ('LV2-insticksmodul för tonhöjdsändring av ljud', ['Rubber Band är ett bibliotek och ett verktygsprogram som låter dig ändra tempot och tonhöjden hos en ljudinspelning oberoende av varandra.', 'Detta paket innehåller en LV2-insticksmodul som kan ändra tonhöjden hos ljud i realtid.'], 'Compared independent tempo and pitch and LV2.'), 'tang-common': ('Nätverksbaserad server för kryptografisk bindning – gemensamma filer', ['Tang är en tjänst för att binda kryptografiska nycklar till närvaro på ett nätverk. Den erbjuder ett säkert, tillståndslöst och anonymt alternativ till nyckeldeponeringstjänster.', 'Detta paket tillhandahåller de filer som är gemensamma för båda bakändarna.'], 'Compared binding and shared backends.'), 'translate-shell': ('Översättare för kommandoraden med Google Translate med flera', ['Translate Shell (tidigare Google Translate CLI) är en kommandoradsöversättare som drivs av Google Translate (standard), Bing Translator, Yandex.Translate och Apertium. Det ger dig enkel tillgång till någon av dessa översättningsmotorer i terminalen.'], 'Compared translation services.'), 'elpa-kotlin-mode': ('Huvudläge för Kotlin i Emacs', ['Detta paket innehåller ett huvudläge för Kotlin i Emacs, inklusive en REPL.', 'Det har stöd för syntaxmarkering (font-lock), interaktiv sändning av regioner till sin egen REPL samt inställningar för indrag och funktioner som underlättar navigering i Kotlin-kod.', 'I framtiden ska paketet ha stöd för Gradle-byggfiler.'], 'Compared REPL, navigation and future Gradle support.'), 'xserver-xorg-video-siliconmotion': ('X.Org X-server – bildskärmsdrivrutin för SiliconMotion', ['Detta paket tillhandahåller drivrutinen för SiliconMotions Lynx- och Cougar-familjer av kretsuppsättningar, som ofta finns i bärbara datorer.', 'Paketet byggs från drivrutinsmodulen xf86-video-siliconmotion från X.org.'], 'Compared chipsets and module.'), 'elpa-vala-mode': ('Huvudläge för Vala-källkod i Emacs', ['Paketet tillhandahåller ett Vala-huvudläge för Emacs och ställer in det för filer med ändelserna vala och vapi.'], 'Compared file extensions.'), 'fuse2fs': ('Filsystemsdrivrutin för ext2/ext3/ext4 för FUSE', ['fuse2fs är en FUSE-filsystemsklient som stöder läsning från och skrivning till enheter eller avbildningsfiler som innehåller filsystemen ext2, ext3 och ext4.'], 'Compared supported filesystems and access.'), 'source-extractor': ('Källextraktor för astronomiska bilder', ['Hittar källor, såsom stjärnor och galaxer, i astronomiska bilder. Indata är bilder i FITS-format som analyseras för att identifiera källorna, med möjlighet att skilja mellan galaxer och stjärnor med hjälp av en teknik med neurala nätverk.'], 'Compared FITS analysis and classification.')}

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
