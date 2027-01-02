#!/usr/bin/env python3
"""Eighth bounded exact-source structured fallback review; local only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-fallback-structured-advisory-006.json'
SLIDE_INTRO='OpenSlide är ett C-bibliotek med ett enkelt gränssnitt för att läsa bilder av hela preparat, även kallade virtuella preparat.'
SLIDE_SIZE='Helpreparatsbilder, även kallade virtuella preparat, är stora högupplösta bilder som används inom digital patologi. Vanliga bildverktyg och bibliotek har svårt att läsa dem eftersom de oftast är avsedda för bilder som ryms okomprimerade i RAM eller växlingsfil. Helpreparatsbilder överskrider ofta RAM-minnets storlek och kan uppta tiotals gigabyte okomprimerade. De har dessutom vanligen flera upplösningar, och vid en viss upplösning behövs kanske bara en liten del av bilddata.'
SLIDE_FORMATS=['Aperio (.svs, .tif)','ARGOS (.avs)','DICOM (.dcm)','Hamamatsu (.vms, .vmu, .ndpi)','Huron (.tif)','Leica (.scn)','MIRAX (.mrxs)','Philips (.tiff)','Sakura (.svslide)','Trestle (.tif)','Ventana (.bif, .tif)','Zeiss (.czi)','Generisk kaklad TIFF (.tif)']
CORRECTIONS={
'libintervalstorej-java':('Java-implementation av datastrukturen Nested Containment List',[
 'NCList ger effektiv sökning efter intervall som överlappar ett givet område på tiden O(M log N), där N är antalet lagrade intervall och M antalet funna överlappningar.',
 ('IntervalStore:',[
  'är parametriserad med <T extends IntervalI>;','kan därför lagra alla Java-typer som implementerar IntervalI, alltså har metoderna getBegin() och getEnd() (där begin <= end);','ärver från java.util.AbstractCollection<T>;','kan anges som Collection<T> i kod;','erbjuder metoder som add, contains, remove, iterator och size;','har en konstruktor för massinläsning och metoder för att lägga till eller ta bort poster utan att försämra sökeffektiviteten;','optimerar lagring och sökning i glest nästlade intervall genom att lagra icke-nästlade intervall separat;','använder NCList för att lagra korrekt nästlade intervall.'],'-')]),
'libopenslide1':('bibliotek för läsning av helpreparatsbilder',[
 SLIDE_INTRO,SLIDE_SIZE,('Biblioteket stöder bland annat:',SLIDE_FORMATS,'-'),
 'Paketet innehåller biblioteken som behövs för att köra OpenSlide-program.']),
'libtrang-java':('Omvandlare mellan XML-schemaspråk – Java-bibliotek',[
 ('Trang omvandlar mellan olika schemaspråk för XML. Det stöder:',[
  'RELAX NG (XML-syntax)','RELAX NG Compact Syntax','XML 1.0 DTD','W3C XML Schema'],'-'),
 'Paketet innehåller Java-biblioteket']),
'openscap-utils':('bibliotek för integrering av SCAP-standarder – verktygsprogram',[
 'OpenSCAP är en uppsättning bibliotek med öppen källkod som förenklar integrering av SCAP-standarderna. SCAP är en grupp standarder som förvaltas av NIST för att ge ett gemensamt språk för information om försvar av datornätverk.',
 ('Projektet syftar till att implementera fungerande gränssnittsomslag för att tolka och söka i SCAP-innehåll, däribland:',[
  'Common Configuration Enumeration (CCE)','Common Platform Enumeration (CPE)','Extensible Configuration Checklist Description Format (XCCDF)','Open Vulnerability and Assessment Language (OVAL)']),
 'Paketet innehåller kommandoradsverktyg.']),
'openslide-tools':('Verktyg för hantering och konvertering i OpenSlide',[
 SLIDE_INTRO,SLIDE_SIZE,('Biblioteket stöder bland annat:',SLIDE_FORMATS,'-'),
 'Paketet innehåller kommandoradsverktyg för filhantering.']),
'python3-pysword':('Python-modul för läsning av SWORD-projektets data (Python 3)',[
 'Det här är inte ett officiellt CrossWire-projekt. Det erbjuder bara ett alternativt sätt att läsa bibelmoduler som skapats av CrossWires SWORD-projekt.',
 ('Funktioner:',[
  'Läser SWORD-bibelmoduler, men inte kommentarer och liknande.','Upptäcker lokalt installerade bibelmoduler.','Stöder alla kända SWORD-modulformat (ztext, ztext4, rawtext och rawtext4).','Läser moduler i zip-arkiv.','Rensar text från OSIS-, GBF- och ThML-taggar.']),
 'Paketet innehåller bindningarna för Python 3.']),
'swish-e':('Simple Web Indexing System for Humans – Enhanced',[
 'SWISH-Enhanced är ett snabbt, kraftfullt, flexibelt och lättanvänt system för att indexera samlingar av HTML-webbsidor och andra XML- eller textfiler, till exempel OpenOffice-dokument, OpenDocument-filer och e-post.',
 ('Viktiga funktioner:',[
  'Indexerar snabbt många text-, HTML- och XML-dokument.','Använder filter för att indexera filtyper som PDF, OpenOffice, DOC, XLS, PPT och MP3.','Har en webbspindel som indexerar fjärrdokument via HTTP.','Kan ta emot dokument från ett externt program, även poster från en relationsdatabas.','Stöder ordstamning, Soundex, Metaphone och Double Metaphone för ungefärlig sökning.','Använder kraftfulla reguljära uttryck för att välja eller utesluta dokument för indexering.','Kan begränsa sökningar till delar av dokument, till exempel vissa HTML-taggar eller XML-element.','Har en indexfil som kan flyttas mellan plattformar.','Tillhandahåller ett Swish-e-bibliotek som kan bäddas in i program för mycket snabb sökning.']),
 'Det finns färdiga exempel på indexering av Debians dokumentation, PDF-, OpenOffice- och MS Office-filer, hela Maildir-kataloger med mera.']),
'zathura-cb':('stöd för seriearkiv i zathura',[
 'zathura är en dokumentvisare med ett minimalistiskt, utrymmessnålt gränssnitt. Den ger en vim-liknande upplevelse med fokus på tangentbordsstyrning. Tangentbindningar, kommandon och de flesta andra inställningar kan anpassas.',
 ('Funktioner:',[
  'Bokmärka sidor','Skriva ut hela dokumentet eller valda sidor','Följa länkar','Söka i dokumentet','Bläddra i dokumentets index','Synkronisering framåt och bakåt med SyncTeX']),
 'Paketet innehåller zathuras insticksmodul för seriearkiv.']),
'bppsuite':('Bio++-programsvit',[
 'Bio++ Program Suite är en uppsättning program som använder Bio++-biblioteken för fylogenetik och molekylär evolution. Programmen är fristående men kan kombineras för komplexa analyser. De använder bibliotekens gränssnittsverktyg och har därför samma syntax. De delar också flera alternativ, som även tredjepartsprogram kan använda.',
 ('Följande program ingår:',[
  'BppML för analys med maximum likelihood,','BppSeqGen för simulering av sekvenser,','BppAncestor för rekonstruktion av förfäders tillstånd,','BppDist för avståndsmetoder,','BppPars för parsimonianalys,','BppSeqMan för filkonvertering och hantering av sekvenser,','BppConsense för att bygga konsensusträd och beräkna bootstrapvärden,','BppReRoot för att ändra trädets rot.','BppTreeDraw för att rita träd.','BppAlnScore för att jämföra aligneringar och beräkna poäng för dem.','BppMixedLikelihoods för att beräkna sannolikheter per position för komponenter i blandningsmodeller.','BppBranchLik för analys av grensannolikheter.','BppPopStats för populationsgenetiska analyser.'],'-')]),
'dustracing2d':('rutbaserat 2D-racingspel',[
 'Dust Racing (Dustrac) är ett plattformsoberoende 2D-racingspel baserat på rutor.',
 'Dust Racing levereras med en banredigerare som gör det enkelt att skapa banor.',
 ('Funktioner:',[
  '1–2 mänskliga spelare mot 11 utmanande datorspelare','3 svårighetsgrader: Easy, Medium och Senna','Två spelare på delad skärm, vertikalt eller horisontellt','Spellägena Race, Time Trial och Duel','2D-grafik med vissa 3D-objekt','Smidigt spelupplägg och fysik','Flera banor','En placering bland de sex bästa (TOP-6) låser upp nästa bana','Stjärnbetyg baserade på de bästa placeringarna på varje bana','Enkel banutformning med banredigeraren','Motor- och kollisionsljud','Depåstopp','Kan köras i fönster eller helskärm'])]),
}

def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  parts=[listing(*s) if isinstance(s,tuple) else para(s) for s in sections]
  long='\n .\n'.join(parts)
  issues=structure_issues(row['original_long'],long)
  if issues:raise ValueError(f'{name}: {issues}')
  item=dict(row,local_short=short,local_paragraphs=parts,candidate_short=short,
   candidate_long=long,structured_candidate_long=long,
   structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(short,long),
   language_checked=True,second_pass_checked=False,advisory_only=True,
   provenance='manual English-Swedish correction of exact signed fallback; independent review pending')
  result.append(item)
 return result
if __name__=='__main__':
 out=ROOT/'DDTP-fallback-structured-reviewed-008-v2.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
