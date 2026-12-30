#!/usr/bin/env python3
"""Compare ranked drafts with their English source and repair terminology."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={
'lilypond-data':('LilyPond för notsättning (datafiler)',[
'LilyPond är ett automatiserat system för notgravyr. Det skapar noter från filer med en beskrivning på hög nivå.',
'Detta paket innehåller arkitekturoberoende datafiler för LilyPond.']),
'miniupnpc':('Lättviktsbibliotek med UPnP IGD-klient',[
'UPnP-protokollet stöds av de flesta ADSL- och kabelroutrar för hemmabruk samt Microsoft Windows 2000/XP. Målet med MiniUPnP-projektet är att erbjuda fri programvara med stöd för protokollets del för ”Internet Gateway Device”. UPnP-protokollet MediaServer/MediaRenderer blir också allt populärare.',
'Miniupnpc strävar efter att vara ett så enkelt och litet bibliotek som möjligt, utan beroenden till andra bibliotek som XML-tolkar eller HTTP-implementationer. All kod är ren ANSI C. På en x86-dator är det kompilerade MiniUPnP-klientbibliotekets kod mindre än 15 KB. Exempelprogrammet upnpc är omkring 20 KB. MiniUPnP-demonen är mycket mindre än andra IGD-demoner och passar därför bra på enheter med litet minne.',
'Detta paket är en exempelklient för biblioteket.']),
'r-cran-dygraphs':('GNU R-gränssnitt till det interaktiva tidsseriediagrambiblioteket dygraphs',[
'Ett R-gränssnitt till JavaScript-biblioteket för diagram, dygraphs, som tillhandahålls av paketet libjs-dygraphs. Det ger omfattande möjligheter att rita tidsseriedata i R, med konfigurerbar visning av serier och axlar samt interaktiva funktioner som zoomning, panorering och markering av serier och punkter.']),
'libswt-gtk-4-java':('Standard Widget Toolkit för GTK+ – Java-bibliotek',[
'Standard Widget Toolkit (SWT) är en snabb och funktionsrik verktygslåda för grafiska Java-gränssnitt. På plattformar med befintliga SWT-implementationer ger den effektiv, portabel och snabb åtkomst till plattformens egna kontroller och funktioner för användargränssnitt.']),
'python3-bracex':('Bibliotek för klammerparentesexpansion som i Bash – Python 3',[
'Bibliotek för expansion av klammerparenteser, som i Bash, för Python.',
'Detta paket installerar biblioteket för Python 3.']),
'gcc-mingw-w64-i686-posix':('GNU C-kompilator för MinGW-w64, Win32/POSIX',[
'MinGW-w64 tillhandahåller en utvecklings- och körtidsmiljö för 32- och 64-bitars Windows-program (x86 och x64) som använder Windows API och GNU Compiler Collection (gcc).',
'Detta paket innehåller C-kompilatorn med stöd för korskompilering till 32-bitars MinGW-w64-mål och POSIX-trådmodellen.']),
'r-cran-magic':('Skapa och undersöka magiska kvadrater',[
'En samling funktioner för att bearbeta och analysera arrayer med valfritt antal dimensioner. Paketets ursprungliga syfte var att utveckla effektiva, vektoriserade algoritmer för att skapa och undersöka magiska kvadrater och magiska hyperkuber med många dimensioner.']),
'supertux':('Klassiskt 2D-plattformsspel med Tux',[
'SuperTux är ett klassiskt tvådimensionellt plattformsspel med rullande sidovy i samma stil som de ursprungliga Super Mario-spelen. Du spelar pingvinen Tux, som måste rädda Penny från den onde Nolok.']),
'libshibsp-plugins':('Federerat system för enkel inloggning på webben – insticksprogram',[
'Shibboleth är ett standardbaserat programpaket för enkel inloggning på webben inom eller över organisationsgränser. Det stöder auktorisering och utbyte av attribut med protokollet OASIS SAML 2.0. Shibboleth gör det möjligt för webbplatser att fatta välgrundade beslut om enskilda användares åtkomst till skyddade onlineresurser, samtidigt som användarna kan styrka sin identitet med sina lokala autentiseringssystem.',
'Detta paket innehåller insticksprogram för Shibboleth SP-biblioteket.']),
'python3-rfc6555':('Happy Eyeballs-algoritmen enligt RFC 6555 i Python',[
'Biblioteket består av en enda fil och har ett mycket enkelt API för att lätt kunna inkluderas och integreras i andra projekt.',
'Detta paket installerar biblioteket för Python 3.']),
}
out=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-021.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n]
 long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in paras)
 row=dict(r,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  review_stage='yeager_local',advisory_only=True,review_note='Compared source paragraphs, product names, identifiers and technical meaning; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 out.append(row)
write_json(root/'DDTP-ranked-curated-021.json',out)
print('Curated',len(out))
