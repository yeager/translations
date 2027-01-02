#!/usr/bin/env python3
"""Tenth bounded source-grounded structured fallback review; local only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-fallback-structured-advisory-007.json'
CORRECTIONS={
'fastahack':('Verktyg för indexering och extraktion av sekvenser från FASTA-filer',[
 'fastahack är ett litet program för att indexera FASTA-filer och extrahera sekvenser och delsekvenser ur dem. Det medföljande biblioteket Fasta.cpp innehåller en FASTA-läsare och indexerare som kan byggas in i program som behöver läsa delsekvenser direkt ur FASTA-filer. Biblioteket skapar och använder indexfiler automatiskt.',
 ('Funktioner:',['Skapa FASTA-index (.fai) för FASTA-filer','Extrahera sekvenser','Extrahera delsekvenser','Beräkna sekvensstatistik (för närvarande endast entropi)']),
 'Vid extraktion av sekvenser och delsekvenser används fseek64 för att göra extraktionen så snabb som möjligt utan RAM-krävande inläsning av hela filer. Därför är fastahack användbart för bioinformatiker som snabbt behöver extrahera många delsekvenser ur en FASTA-referenssekvens.']),
'firefox-esr-mobile-config':('Förvald mobilanpassad konfiguration för Firefox ESR',[
 ('Paketet innehåller konfigurationsfiler som gör Firefox ESR mer användarvänligt på mobila enheter:',['Förvalda inställningsvärden','En anpassad userChrome.css'])]),
'freac':('fre:ac – fri ljudkonverterare',[
 'fre:ac är en ljudkonverterare med fri och öppen källkod. Den kan rippa ljud-CD-skivor, redigera taggar och konvertera mellan olika ljudfilformat.',
 ('Funktioner:',['Stöd för bland annat MP3, MP4/AAC, Opus och FLAC','Inbyggd CD-rippare, spelare och taggredigerare','Stöd för spellistor, cue-filer och kapitel','Snabb konverteringsmotor med flera trådar','Konvertering till flera format samtidigt','Verifiering av förlustfria in- och utdatafiler','Stöd för sökningar och insändningar till freedb/CDDB','Rippning av dolda spår (HTOA)','Helautomatisk CD-rippning','Stöd för kodekar via kommandoraden','Användargränssnitt på fler än 40 språk','Valfritt kommandoradsgränssnitt'])]),
'libczmq-dev':('C-bindningar på hög nivå för ZeroMQ (utvecklingsfiler)',[
 'czmq (tidigare libzapi) erbjuder C-bindningar på hög nivå för 0MQ, ett lättviktigt bibliotek för meddelandehantering.',
 ('Biblioteket bygger abstraktioner på grundbiblioteket och har bland annat följande funktioner:',['Arbeta med meddelanden som strängar, enskilda ramar eller meddelanden i flera delar.','Stäng alla öppna socketar automatiskt när en kontext avslutas.','Ställ in LINGER automatiskt för alla socketar när en kontext avslutas.','Portabelt API för att skapa undertrådar och ØMQ-rör för kommunikation med dem.','En enkel reaktor med engångstimer och återkommande timer samt socketläsare.','Systemklockfunktioner för väntan och beräkning av tidsintervall.','Enkelt API för att läsa och ändra alla socketalternativ.','Generella behållare för hashtabeller och listor.']),
 'Paketet innehåller utvecklingsfiler för czmq.']),
'python3-git-delete-merged-branches':('Kommandoradsverktyg för att ta bort sammanfogade Git-grenar (Python-modul)',[
 'Ett praktiskt kommandoradsverktyg som hjälper dig att hålla Git-arkiv rena.',
 ('Funktioner:',['Tar bort både lokala grenar och fjärrgrenar.','Upptäcker flera slags faktiska sammanfogningar: ombasering, squash-sammanfogning (kräver --effort=3) samt enstaka eller flera cherry-pick-ändringar med hjälp av git cherry.','Stöder arbetsflöden med flera utgivningsgrenar, till exempel att ta bort en gren först när den har fogats in i både master, dev och staging.','Snabb interaktiv konfiguration.','Fungerar med GitHub, GitLab, Gitea och andra Git-värdtjänster.','Lägger stor vikt vid säkerhet.']),
 'Paketet innehåller Python-modulen.']),
'python3-pydub':('Bearbetning av ljudsamplingar (Python 3)',[
 'Pydub är ett bibliotek för att bearbeta ljuddata genom ett enkelt gränssnitt på hög nivå.',
 ('Biblioteket stöder bland annat följande funktioner:',['Använda `ffmpeg` för att hantera andra format än `.wav`.','Extrahera segment ur ljuddata.','Sammanfoga segment.','Höja eller sänka volymen i segment.','Upprepa segment.','Göra övertoningar mellan segment.','Redigera filmetadata.'],'-'),
 'Paketet installerar biblioteket för Python 3.']),
'python3-treetime':('Tidsbestämda fylogenetiska träd och rekonstruktion av förfäder (Python 3)',[
 'TreeTime innehåller rutiner för att rekonstruera förfäders sekvenser och för att härleda fylogenetiska träd med molekylär klocka enligt maximal sannolikhet. I sådana träd skalas grenarna så att ändnodernas positioner motsvarar provtagningstiderna och de inre noderna placeras vid den mest sannolika tidpunkten för förgrening.',
 'TreeTime försöker förena avancerade sannolikhetsmodeller för evolution med snabba heuristiska metoder. Det implementerar GTR-modeller för härledning av förfäder och optimering av grenlängder men utgår från en given trädtopologi. För att maximera sannolikheten för tidsbestämda fylogenetiska träd använder programmet en iterativ metod: först härleds förfäders sekvenser utifrån trädets grenlängder, sedan optimeras de obundna nodernas positioner på tidsaxeln och därefter upprepas cykeln. Den enda topologioptimeringen är en valfri upplösning av polytomier som så långt möjligt överensstämmer med trädets provtagningstider. Paketet kan användas fristående eller som ett bibliotek i större arbetsflöden för fylogenetisk analys.',
 ('Funktioner:',['Rekonstruktion av förfäders sekvenser (marginal och gemensam maximal sannolikhet)','Härledning av träd med molekylär klocka (marginal och gemensam maximal sannolikhet)','Härledning av GTR-modeller','Omrotning för bästa regression från rot till spets','Autokorrelerad avslappnad molekylär klocka (med normalfördelad priorfördelning)']),
 'Paketet innehåller Python 3-modulen.']),
'transdecoder':('Hitta kodande regioner i RNA-transkriptsekvenser',[
 'TransDecoder identifierar möjliga kodande regioner i transkriptsekvenser, till exempel sådana som har skapats genom de novo-sammansättning av RNA-Seq-transkript med Trinity eller utifrån RNA-Seq-aligneringar mot genomet med Tophat och Cufflinks.',
 ('TransDecoder identifierar sannolika kodande sekvenser enligt följande kriterier:',['En öppen läsram (ORF) med en viss minsta längd finns i transkriptsekvensen.','Ett logaritmiskt sannolikhetsvärde, liknande det som GeneID beräknar, är > 0.','Kodningsvärdet är högst när ORF:en bedöms i den första läsramen jämfört med de övriga 5 läsramarna.','Om en möjlig ORF ligger helt inom koordinaterna för en annan möjlig ORF rapporteras den längre. Ett transkript kan dock innehålla flera rapporterade ORF:er, till exempel vid operoner och chimärer.','Valfritt: den förmodade peptiden matchar en Pfam-domän med ett värde över brusgränsen.'])]),
'xmms2-plugin-gme':('XMMS2 – insticksmodul för GME',[
 'XMMS2 är en omarbetad version av musikspelaren XMMS. Dess klient-servermodell tillåter flera användargränssnitt samtidigt, både textbaserade och grafiska. Alla vanliga ljudformat stöds via insticksmoduler. Det finns också ett flexibelt mediebibliotek för att ordna musiken.',
 ('Paketet innehåller Game Music Emulators musikavkodare för XMMS2 med stöd för följande format:',['AY: ZX Spectrum/Amstrad CPC','GBS: Nintendo Game Boy','GYM: Sega Genesis/Mega Drive','HES: NEC TurboGrafx-16/PC Engine','KSS: MSX-hemdator och andra Z80-system (utan stöd för FM-ljud)','NSF/NSFE: Nintendo NES/Famicom (med VRC 6-, Namco 106- och FME-7-ljud)','SAP: Atari-system med ljudkretsen POKEY','SPC: Super Nintendo/Super Famicom','VGM/VGZ: Sega Master System/Mark III, Sega Genesis/Mega Drive, BBC Micro'])]),
'64tass':('Korsassemblerare (turbo) för mikroprocessorer i MOS 65xx-serien',[
 ('64tass är en flerpasse makroassemblerare med optimering för processorer i 65xx-serien. Viktiga funktioner:',['Syntax bekant från Omicron TASS och TASM','Stöd för 6502, 65C02, R65C02, W65C02, 65CE02, 65816, DTV, 65EL02 och 4510','Heltal och bitsträngar med godtycklig precision samt flyttal med dubbel precision','Tecken- och bytesträngar samt aritmetik för arrayer','Hantering av UTF-8-, UTF-16- och 8-bitars RAW-kodade källfiler samt Unicode-strängar','Stöd för Unicode-identifierare med kompatibilitetsnormalisering och valfri skiftlägesokänslighet','Inbyggd länkare med stöd för sektioner','Olika minnesmodeller, binära målformat och textformat för utdata (även Hex/S-record)','Assemblerings- och etikettlistor för felsökning eller export','Villkorlig assemblering, makron, strukturer, unioner och namnrymder'],'-')]),
}
NOTES={
'fastahack':'FASTA indexing, Fasta.cpp embedding, four features, fseek64 and memory avoidance are present; corrected the fallback typo in the product name.',
'firefox-esr-mobile-config':'Both default preference values and custom userChrome.css are present; no claim about additional configuration.',
'freac':'All twelve format, CD, metadata, conversion, verification, freedb/CDDB, HTOA, language and CLI features are present.',
'libczmq-dev':'Eight 0MQ abstractions, including context closure, LINGER, ØMQ pipes, reactor, clock and containers, match the source.',
'python3-git-delete-merged-branches':'Local/remote deletion, merge variants, --effort=3, git cherry, all three release branches, hosts and safety are present.',
'python3-pydub':'Seven audio operations and ffmpeg/.wav literals plus Python 3 package scope are present.',
'python3-treetime':'Maximum likelihood, fixed topology, iterative ancestor/time procedure, optional polytomy resolution and five features are present.',
'transdecoder':'RNA-Seq sources and five ORF/Pfam criteria including all six reading frames and nested ORF behavior are present.',
'xmms2-plugin-gme':'Client-server XMMS2 description and all nine Game Music Emulator format/platform pairs are present.',
'64tass':'MOS 65xx scope and all ten assembler features, processor names and encoding identifiers are present.',
}
def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  if name in ('python3-git-delete-merged-branches','python3-pydub'):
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
 out=ROOT/'DDTP-fallback-structured-reviewed-010-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
