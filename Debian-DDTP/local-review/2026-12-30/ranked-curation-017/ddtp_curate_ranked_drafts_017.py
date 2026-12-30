#!/usr/bin/env python3
"""Source-compared Swedish corrections for ranked local drafts."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={
'python3-h5py':('Allmänt Python-gränssnitt till HDF5',[
'HDF5 för Python (h5py) är ett allmänt Python-gränssnitt till biblioteket Hierarchical Data Format, version 5. HDF5 är ett etablerat och mångsidigt vetenskapligt programvarubibliotek för snabb och flexibel lagring av mycket stora datamängder.',
'För en Python-programmerare erbjuder HDF5 ett robust sätt att lagra data i en namnordnad trädstruktur. Det går att skapa datauppsättningar som omfattar hundratals gigabyte och utföra in- och utmatning med direktåtkomst till önskade delar. Datauppsättningarna ordnas i en filsystemsliknande hierarki med behållare som kallas ”grupper” och nås med vanlig POSIX-syntax av typen /path/to/resource.',
'H5py tillhandahåller ett enkelt och robust gränssnitt för läsning och skrivning av HDF5-data från Python. Gränssnittet använder befintliga Python- och NumPy-begrepp. Datauppsättningar på disk representeras till exempel av en proxyklass som stöder skivning och har attributen dtype och shape. HDF5-grupper presenteras som ordböcker där posterna indexeras efter namn.',
'Detta är ett enkelt beroendepaket som beror på serie- eller MPI-bygget av h5py och tillhandahåller testdatafiler.']),
'libcups2-dev':('Common UNIX Printing System (CUPS) – utvecklingsfiler för biblioteket',[
'Common UNIX Printing System (CUPS) är ett utskriftssystem som allmänt ersätter lpd och liknande system. Det stöder Internet Printing Protocol (IPP) och har en egen modell för filtreringsdrivrutiner som hanterar olika dokumenttyper.',
'Detta paket innehåller de filer som behövs för att utveckla CUPS-anpassade program och drivrutiner samt exempel på hur man kommunicerar med CUPS från Perl, Java och PHP.']),
'libopencv-video-dev':('Utvecklingsfiler för libopencv-video410',[
'Detta paket innehåller headerfilerna och det statiska biblioteket som behövs för att kompilera program som använder OpenCV:s (Open Computer Vision) bibliotek för videoanalys.',
'Open Computer Vision Library är en samling algoritmer och exempelprogramkod för olika problem inom datorseende. Biblioteket är kompatibelt med IPL (Intels Image Processing Library) och kan använda IPP (Intels Integrated Performance Primitives), om det finns tillgängligt, för bättre prestanda.',
'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och bildanalys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och 3D-rekonstruktion.']),
'mono-libraries':('Mono-plattformen – körtidsbibliotek',[
'Mono är en programvaruplattform som gör det enkelt att skapa plattformsoberoende program. Det är en implementation med öppen källkod av Microsofts .NET Framework, baserad på ECMA-standarderna för C# och Common Language Runtime.',
'Detta paket tillhandahåller kärnbiblioteket (mscorlib.dll) och alla sammansättningar för Mono CLI 4.5.',
'Tidigare paketerades sammansättningarna var för sig och installerades efter behov. Detta paket ersätter också libmono-corlib4.5-dll.']),
'libjs-iscroll':('JavaScript-bibliotek för snabb rullning med litet minnesbehov',[
'iScroll är ett snabbt, litet och plattformsoberoende JavaScript-bibliotek för rullning utan beroenden.',
'Det fungerar på datorer, mobila enheter och smarta TV-apparater. Det har optimerats kraftigt för prestanda och storlek för att ge så mjuk rörelse som möjligt på både nya och äldre enheter.',
'iScroll kan även hantera andra element som behöver flyttas genom användarinteraktion. Det ger projekten rullning, zoomning, panorering, oändlig rullning, parallaxrullning och karuseller på bara 4 kb. Ge det en kvast så städar det också kontoret.']),
'libgtkd-3-0':('GTK+ – bibliotek för grafiska gränssnitt, D-bindningar',[
'GTK+ är en verktygslåda för att skapa grafiska användargränssnitt på flera plattformar. Med en komplett uppsättning widgetar passar GTK+ för allt från små engångsverktyg till fullständiga programsviter.',
'Detta paket innehåller körtidsfiler som behövs för program skrivna i D.']),
'python3-vine':('Löftesobjekt för Python (Python 3)',[
'En Python-implementation av löftesmönstret för asynkron programmering.',
'Denna implementation kan användas både för löften om ett värde och för lat evaluering. En viktig fördel är att allt i ett löfte också kan vara ett löfte. Exempelvis kan filter, återanrop och felåteranrop alla vara löften.',
'Detta paket innehåller Python 3-versionen av biblioteket.']),
'rng-tools5':('Bakgrundstjänst för maskinvarubaserad äkta slumptalsgenerering (övergångspaket)',[
'Paket som underlättar uppgradering från det äldre paketet rng-tools5 till det nya paketet rng-tools.',
'Detta paket kan när som helst avinstalleras helt när rng-tools har installerats.']),
'libjxl-dev':('JPEG XL-bildkodningssystemet ”JXL” – utvecklingsfiler',[
'JPEG XL Image Coding System (ISO/IEC 18181) är ett format för bildkomprimering med och utan informationsförlust. Det har ett rikt funktionsutbud och är särskilt optimerat för responsiva webbmiljöer, så att innehållet återges väl på ett brett utbud av enheter. Det innehåller också flera funktioner som underlättar övergången från det äldre JPEG-formatet.',
'Detta paket installerar utvecklingsfiler.']),
'uim-gtk3-immodule':('Universell inmatningsmetod – GTK+3.x-modul',[
'Uim är ett bibliotek med inmatningsmoduler som stöder olika skriftsystem och kan fungera som gränssnitt för flera inmatningsmetoder. Dessa omfattar Anthy, Canna, PRIME och SKK för japanska, Pinyin för kinesiska, Byeoru för koreanska och M17n för många andra språk. De flesta funktionerna är implementerade i Scheme, vilket gör det enkelt och flexibelt.',
'Detta paket innehåller en inmatningsmodul som gör det möjligt att använda uim i GTK+3.0-program.']),
'python3-daemonize':('Kör kod som en bakgrundsprocess – Python 3.x',[
'Daemonize är ett bibliotek för att skriva systemdemoner i Python. Det innehåller vissa delar från http://daemonize.sourceforge.net och bör fungera under Python 2.x och 3.x.',
'Detta paket innehåller modulen för Python 3.x.']),
'libocct-modeling-algorithms-7.9':('Open CASCADE Technology – modul för geometriska och topologiska algoritmer',[
'Open CASCADE Technology är en svit för yt- och solidmodellering i 3D, visualisering, datautbyte och snabb programutveckling. Det är en plattform för utveckling av program för numerisk simulering, däribland CAD/CAM/CAE, AEC och GIS, samt PDM-program.',
'Detta paket innehåller följande delade bibliotek:\n  TKGeomAlgo TKTopAlgo TKPrim TKBO TKBool TKHLR TKFillet TKOffset TKFeat\n  TKMesh TKXMesh TKShHealing'])
}
def formatted(parts):
 result=[]
 for p in parts:
  lines=p.splitlines()
  first=textwrap.fill(lines[0],75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False)
  result.append(first+''.join('\n '+l for l in lines[1:]))
 return '\n .\n'.join(result)
out=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-016.json').read_text()):
 n=r['package']; short,parts=T[n]
 row=dict(r,candidate_short=short,candidate_long=formatted(parts),language_checked=True,
  second_pass_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared all source paragraphs and technical names; corrected the Swedish draft.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],row['candidate_long']),(n,structure_issues(row['original_long'],row['candidate_long']))
 assert not issues(row),(n,issues(row))
 out.append(row)
write_json(root/'DDTP-ranked-curated-017.json',out)
print('Curated',len(out))
