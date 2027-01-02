#!/usr/bin/env python3
"""Eleventh bounded source-grounded structured fallback review; local only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-fallback-structured-advisory-007.json'
RHEOLEF_INTRO='Rheolef är en datormiljö för beräkningar inom tillämpad matematik med metoder som liknar finita elementmetoden. Den innehåller kommandon samt algoritmer och behållare i C++.'
RHEOLEF_DETAIL='På grundläggande nivå hanterar behållarna den klassiska grafdatastrukturen för glesa matrisformat och nät för finita element. På en högre abstraktionsnivå kan de hantera approximativa finita elementrum och diskreta fält. Flexibla och kraftfulla uttryck används för att beskriva bilinjära former.'
RHEOLEF_FEATURES=('Bland tillämpningarna finns:',[
 'En miljö för finita element med massivt distribuerat minne, baserad på MPI;','Elasticitetsproblem samt Stokes- och Navier–Stokes-problem i 2D och 3D;','Tillämpningar för komplexa vätskor: viskoplasticitet, viskoelasticitet och glidning mot väggar;','Icke-linjära problem med fixpunkts-, Newton- och fortsättningsmetoder;','Polynom av hög ordning, blandade element och diskontinuerliga Galerkinmetoder;','Självanpassande metoder för beräkningsnät;','Axiellt symmetriska problem;','Flera regioner och variabla koefficienter.'])
CORRECTIONS={
'basilisk2':('68k-Macintosh-emulator',[
 'Basilisk II är en Macintosh-emulator med öppen källkod för 68k-arkitekturen. Med den kan du köra 68k-MacOS-program på en dator med ett annat operativsystem. Du behöver dock fortfarande en kopia av MacOS och en Macintosh-ROM-avbildning.',
 ('Bland funktionerna finns:',['Emulering av antingen Mac Classic (MacOS 0.x till 7.5) eller en dator i Mac II-serien (MacOS 7.x, 8.0 och 8.1), beroende på ROM-avbildningen','Färgbild','Ljud i CD-kvalitet','Diskettenhet (endast 1.44MB-disketter)','Drivrutin för HFS-partitioner och hårddiskavbildningar','CD-ROM-enhet med grundläggande ljudfunktioner','Enkelt filutbyte med värdoperativsystemet via ikonen ”Host Directory Tree” på Mac-skrivbordet','Ethernetdrivrutin','Drivrutiner för serieportar','Emulering av SCSI Manager (äldre variant)','Emulering av utökat ADB-tangentbord och mus med 3 knappar','UAE-emulering av 68k eller (under AmigaOS och NetBSD/m68k) en verklig 68k-processor'],'-')]),
'brig':('BLAST Ring Image Generator',[
 ('BRIG kan visa cirkulära jämförelser mellan många genom och är särskilt inriktat på data från genomassemblering.',['Bilderna visar likheter mellan en central referenssekvens och andra sekvenser som koncentriska ringar.','BRIG utför automatiskt alla BLAST-jämförelser och all filtolkning via ett enkelt grafiskt gränssnitt (GUI).','Gränser mellan kontiger och lästäckning kan visas för genomutkast, liksom anpassade diagram och annoteringar.','Med en användardefinierad genuppsättning som indata kan BRIG visa närvaro, frånvaro, trunkering och sekvensvariation hos gener i fullständiga genom, genomutkast eller råa, ännu ej assemblerade sekvensdata.','BRIG kan också läsa SAM-formaterade filer med mappade läsningar så att genomregioner i ej assemblerade sekvensdata från flera prover kan jämföras samtidigt.'])]),
'geany-plugin-miniscript':('Insticksmodul med Mini-Script-filter för Geany',[
 ('Den här insticksmodulen kan köra ett skriptfilter på:',['den markerade texten,','det aktuella dokumentet,','alla dokument i den aktuella sessionen.'],'-'),
 ('Filtret kan vara:',['ett Unix-skalskript,','ett Perl-skript,','ett Python-skript,','sed-kommandon,','ett awk-skript.'],'-'),
 ('Utdata kan placeras i:',['markeringen i det aktuella dokumentet,','hela det aktuella dokumentet,','ett nytt dokument.'],'-'),
 'Geany är en liten och resurssnål integrerad utvecklingsmiljö som använder verktygslådan Gtk+.']),
'gravit':('Visuellt tilltalande gravitationssimulator',[
 'Gravit är en fri gravitationssimulator med tilltalande visualiseringar där du kan experimentera med många olika konfigurationer av simulerade universum.',
 ('Funktioner:',['Tilltalande visualiseringar','Obegränsat många varianter av simuleringar','Stereoskopisk visning av simuleringen i 3D utan glasögon','Kan installeras som skärmsläckare i Windows','Inspelning och uppspelning i valfri hastighet','Lagrar varje partikels position för varje bildruta i minnet','Komprimerar historiken vid behov för mycket långa inspelningar','Rotation med musen','Konsol för att köra skript','Färger baserade på massa, hastighet, acceleration, rörelsemängd eller rörelseenergi','Spara och läsa in simuleringar','Uppdatering av bild och inmatning medan en bildruta spelas in'],'-')]),
'libghc-gitit-data':('Wiki med Git eller darcs som fillager – datafiler',[
 'Gitit är en wiki med Git eller darcs som fillager. Sidor och uppladdade filer kan ändras antingen med versionshanterarens kommandoradsverktyg (VCS) eller via wikins webbgränssnitt. Pandoc hanterar märktext, så sidor kan skrivas i utökad Markdown, reStructuredText, LaTeX, HTML eller litterär Haskell och exporteras i tio olika format, däribland LaTeX, ConTeXt, DocBook, RTF, OpenOffice ODT och MediaWiki-märktext.',
 ('Andra funktioner:',['Insticksmoduler: dynamiskt inlästa sidomvandlingar skrivna i Haskell;','Kategorier;','Stöd för Unicode;','TeX-matematik med texmath;','Syntaxmarkering av källkodsfiler och kodavsnitt med highlighting-kate;','Visning av wikisidor som bildspel;','Cachelagring;','Atom-flöden för hela webbplatsen eller enskilda sidor;','Biblioteket Network.Gitit, som gör det enkelt att bädda in en gitit-wiki i valfritt happstack-program;','Möjlighet att skriva sidor direkt i litterär Haskell.']),
 'Paketet innehåller extra datafiler för gitit eller libghc-gitit-dev.']),
'libgspell-1-dev':('Bibliotek för stavningskontroll i GTK+-program – utvecklingsfiler',[
 ('gspell har ett flexibelt API för att lägga till stavningskontroll i GTK+-program. Funktioner:',['GObject-omslag kring Enchant','Inbyggd stavningskontroll i GtkTextView (en utökad version av GtkSpell)','Dialogruta för stavningskontroll i GtkTextView','Stöd för taggen no-spell-check som definieras av GtkSourceView','Språkväljare i form av knapp och dialogruta']),
 'Paketet innehåller headerfiler och bibliotek för utveckling.']),
'libmenhir-ocaml-dev':('Menhir-bibliotek för OCaml',[
 'Menhir är en LR(1)-generator för syntaxanalysatorer för programmeringsspråket OCaml. Den är till största delen kompatibel med ocamlyacc, som följer med OCaml, men innehåller flera förbättringar.',
 ('Paketet innehåller Menhir-biblioteket för OCaml och ger bland annat tillgång till följande moduler:',['InfiniteArray: implementerar arrayer som växer automatiskt efter behov och därmed fungerar som obegränsade arrayer.','RowDisplacement: komprimerar en tvådimensionell tabell genom radförskjutning när vissa värden betraktas som oviktiga.','Engine: motor för LR-syntaxanalys.'])]),
'libqrcodegen-java':('Bibliotek för att skapa QR-koder på flera språk – Java-version',[
 ('Projektet vill erbjuda ett särskilt tydligt och tillförlitligt bibliotek för att skapa QR-koder på flera språk. De främsta målen är flexibla alternativ och fullständig korrekthet; därefter kommer liten kodstorlek och bra dokumentationskommentarer. Kärnfunktioner:',['Finns på 7 programmeringsspråk med nästan samma funktionalitet: Java, JavaScript, TypeScript, Python, C++, C och Rust','Betydligt mindre kod men fler dokumentationskommentarer än konkurrerande bibliotek','Kodning av alla 40 versioner (storlekar) och alla 4 felkorrigeringsnivåer enligt QR Code Model 2','Utdataformat: råa moduler/pixlar i QR-symbolen (alla språk), SVG XML-sträng (alla utom C), BufferedImage-rasterbild (endast Java) och HTML5-canvas (endast JavaScript och TypeScript)','Kodning av numerisk och särskilt alfanumerisk text med mindre utrymme än allmän text','Öppen källkod under den tillåtande MIT-licensen']),
 'Paketet innehåller Java-biblioteket.']),
'librheolef-dev':('Effektiv miljö för finita element – utvecklingsfiler',[
 RHEOLEF_INTRO,RHEOLEF_DETAIL,RHEOLEF_FEATURES,'Paketet innehåller de headerfiler som behövs för utveckling.']),
'librheolef1':('Effektiv miljö för finita element – delat bibliotek',[
 RHEOLEF_INTRO,RHEOLEF_DETAIL,RHEOLEF_FEATURES,'Paketet innehåller det delade biblioteket.']),
}
NOTES={
'basilisk2':'68k emulation, ROM/MacOS requirement, version ranges and all twelve device, display, file exchange and host CPU features retained.',
'brig':'Reference rings, automatic BLAST/parsing, contig coverage, gene outcomes and SAM-mapped raw read comparison all retained.',
'geany-plugin-miniscript':'Three filter targets, five script types, three output destinations and Gtk+ description preserved in separate list paragraphs.',
'gravit':'All twelve simulation features retained, including glasses-free stereoscopy, per-frame positions and display/input update.',
'libghc-gitit-data':'Git/darcs wiki, Pandoc formats, ten feature bullets, Network.Gitit literal and auxiliary data package scope retained.',
'libgspell-1-dev':'Five GTK+/GtkTextView/Enchant/GtkSourceView functions and development headers/libraries retained.',
'libmenhir-ocaml-dev':'LR(1), ocamlyacc compatibility and all three literal module names and behaviors retained.',
'libqrcodegen-java':'Seven language names, 40 versions, four levels, Model 2, all platform-specific output formats and MIT license retained.',
'librheolef-dev':'Finite-element graph/mesh abstractions, all eight MPI/math application classes and development headers retained.',
'librheolef1':'Finite-element graph/mesh abstractions, all eight MPI/math application classes and shared library scope retained.',
}
def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  if name=='brig':
   sections=[(section[0],[v[:-1] if v.endswith('.') else v for v in section[1]],*section[2:])
             if isinstance(section,tuple) else section for section in sections]
  parts=[listing(*s) if isinstance(s,tuple) else para(s) for s in sections]
  long='\n .\n'.join(parts)
  issues=structure_issues(row['original_long'],long)
  if issues:raise ValueError(f'{name}: {issues}')
  item=dict(row,local_short=short,local_paragraphs=parts,candidate_short=short,
   candidate_long=long,structured_candidate_long=long,
   structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(short,long),
   language_checked=True,second_pass_checked=False,advisory_only=True,
   provenance='manual exact-source comparison; independent review pending')
  result.append(item)
 return result
if __name__=='__main__':
 out=ROOT/'DDTP-fallback-structured-reviewed-011-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
