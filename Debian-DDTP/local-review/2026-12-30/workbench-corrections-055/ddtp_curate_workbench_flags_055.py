#!/usr/bin/env python3
"""Source-compared corrections for unresolved statistical and desktop drafts."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
TEXT={
 'r-cran-cba':('Klustring i GNU R för affärsanalys',[
  'Implementerar klustringsmetoder som Proximus och Rock samt hjälpfunktioner för effektiv beräkning av korsavstånd och datamanipulation.']),
 'cool-retro-term':('Terminalemulator som efterliknar gamla bildskärmar',[
  'Detta är en terminalemulator som efterliknar utseendet och känslan hos gamla katodrörsskärmar. Den har utformats för att vara visuellt tilltalande, anpassningsbar och förhållandevis resurssnål.']),
 'node-typescript':('TypeScript för utveckling av storskaliga JavaScript-program',[
  'TypeScript är ett språk för storskalig JavaScript-utveckling. Det lägger till valfria typer, klasser och moduler till JavaScript, stöder verktyg för storskaliga JavaScript-program för alla webbläsare, värdar och operativsystem samt kompilerar till läsbar, standardbaserad JavaScript-kod.',
  'Node.js är en händelsebaserad JavaScript-motor på serversidan.']),
 'libavahi-common-dev':('Utvecklingsfiler för det gemensamma biblioteket i Avahi',[
  'Avahi är ett helt LGPL-licensierat ramverk för tjänsteupptäckt via multicast-DNS. Det låter program publicera och upptäcka tjänster och värdar på ett lokalt nätverk utan särskild konfiguration. Du kan till exempel ansluta till ett nätverk och genast hitta skrivare att skriva ut på, filer att titta på och personer att prata med.',
  'Detta paket innehåller headerfilerna för utveckling för Avahis gemensamma bibliotek, en uppsättning gemensamma funktioner och definitioner som används av många av Avahis komponenter och klientprogram.']),
 'libclick-0.4-0':('Körningsbibliotek för pakethantering med Click',[
  'Click är ett förenklat paketformat som installerar i en separat del av filsystemet och lämpar sig för tredjepartsprogram.',
  'Detta paket tillhandahåller ett delat bibliotek för hantering av Click-paket.']),
 'r-cran-bbmle':('Verktyg för allmän skattning med största sannolikhet',[
  'Metoder och funktioner för att anpassa modeller med största sannolikhet i R. Detta paket ändrar och utökar klasserna \"mle\" i paketet \"stats4\".']),
 'r-cran-logcondens':('Skatta en logkonkav sannolikhetstäthet från iid-observationer',[
  'Givet oberoende och identiskt fördelade observationer X(1), ..., X(n), beräkna skattaren med största sannolikhet (MLE) för en täthet och en utjämnad version av den under antagandet att tätheten är logkonkav, se Rufibach (2007) och Duembgen och Rufibach (2009). Paketets huvudfunktion är \"logConDens\", som beräknar den logkonkava MLE:n och dess utjämnade version. Dessutom finns funktioner för att beräkna (1) värdet av skattningarna av täthets- och fördelningsfunktionen (MLE och utjämnad) i en given punkt, (2) skattarens karakteriserande funktioner, (3) dra stickprov från den skattade fördelningen, (5) utföra ett permutationsprov för två stickprov baserat på logkonkava tätheter, (6) beräkna ROC-kurvan från logkonkava skattningar för fall och kontroller, inklusive konfidensintervall för givna andelar falskt positiva, och (7) beräkna ett konfidensintervall för den sanna täthetens värde i en fast punkt. Slutligen tillhandahålls tre datamängder som använts för att illustrera skattning av logkonkava tätheter.']),
 'r-cran-fields':('Verktyg för rumsliga data',[
  'För kurv-, yt- och funktionsanpassning med tonvikt på splines, rumsliga data, geostatistik och rumslig statistik. De viktigaste metoderna omfattar kubiska splines, tunnplattesplines, kriging och kovariansfunktioner med kompakt stöd för stora datamängder. Splines och kriging stöds av funktioner som kan bestämma utjämningsparametern (nugget- och sillvarians) och andra parametrar i kovariansfunktionen genom korsvalidering och även genom begränsad största sannolikhet. För kriging finns en lättanvänd funktion som också skattar korrelationsskalan (räckviddsparametern). En viktig egenskap är att alla kovariansfunktioner som är implementerade i R och följer ett enkelt format kan användas för rumslig prediktion. Det finns också många användbara funktioner för att rita och arbeta med rumsliga data som bilder. Paketet innehåller dessutom en implementation av glesa matrismetoder för stora rumsliga datamängder och kräver för närvarande paketet spam för glesa matriser. Använd help(fields) för en introduktion och översikt. Alla grafikfunktioner är inriktade på basgrafiken i R. Källkoden för fields är avsiktligt kommenterad och ger användbara förklaringar av numeriska detaljer som komplement till manualsidorna. Den kommenterade källkoden kan läsas genom att packa upp källkodsversionen och titta i underkatalogen R. Referensen för fields kan genereras med funktionen citation i R och har DOI <doi:10.5065/D6W957CT>. Utvecklingen av detta paket fick delvis stöd från National Science Foundation genom anslag 1417857, National Center for Atmospheric Research och Colorado School of Mines. Se Fields URL för en vinjett om hur paketet används och en del bakgrund om rumslig statistik.']),
}
def main():
 history=[json.loads(line) for line in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
 out=[]
 for name,(short,parts) in TEXT.items():
  old=max((r for r in history if r['package']==name and r.get('item')),key=lambda r:r['timestamp'])
  item=old['item']
  assert sha(item['original_short'],item['original_long'])==item['source_sha256']
  assert candidate_sha(item)==old['candidate_sha256']
  assert not requires_scope_review(item['original_short'],item['original_long'])
  assert not RISK.search(item['original_short']+' '+item['original_long'])
  long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in parts)
  row=dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
    live_source_checked=True,review_stage='yeager_local',advisory_only=True,
    review_note='Compared source meaning, technical identifiers, numerical references and paragraph structure.')
  validate(row)
  assert not structure_issues(item['original_long'],long),name
  assert not issues(row),(name,issues(row))
  out.append(row)
 write_json(ROOT/'DDTP-ranked-curated-055.json',out)
 print('Source-compared corrections:',len(out))
if __name__=='__main__':main()
