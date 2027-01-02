#!/usr/bin/env python3
"""Correct held ba5135 warning revisions, for separate review only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'.ddtp-offline-review/batch-ba5135b54ebff0c4547e.json'
DPF_NAMES=['glBars','Kars','Mini-Series (3BandEQ, 3BandSplitter, PingPongPan)',
 'ndc-Plugs (Amplitude Imposer, Cycle Shifter, Soul Force)','MVerb','Nekobi','ProM']
CORRECTIONS={
'dpf-plugins-lv2':('Ljudinsticksmoduler från DISTRHO (LV2)',[
 'En samling DPF-baserade insticksmoduler i LV2-format.',
 ('Följande insticksmoduler och paket ingår:',DPF_NAMES,'-')]),
'fp-utils-3.2.2':('Free Pascal – verktyg',[
 'Free Pascal Compiler är en Object Pascal-kompilator som stöder dialekterna Delphi och Turbo Pascal 7.0 samt Mac Pascal. Den har ett helt portabelt körningsbibliotek (RTL) som finns på många plattformar och är kompatibelt med Turbo Pascal. Dessutom finns det plattformsoberoende, klassbaserade komponentbiblioteket Free Component Library (FCL), som ger många Delphi-utökningar och gränssnitt till populära bibliotek med öppen källkod.',
 ('Det här paketet innehåller praktiska verktyg för Free Pascal Compiler:',[
  'data2inc omvandlar binärdata eller text till inkluderingsfiler;','fpcmake skapar Makefile från Makefile.fpc;','h2pas omvandlar .h-filer till Pascal-enheter;','plex/pyacc är implementationer av Lex och Yacc för Pascal;','ppdep skapar en beroendefil för Makefile-filer;','ppudump visar informationen i en .ppu-fil (enhetsfil);','ppufiles visar filer som enheter behöver;','ppumove placerar flera enheter i ett delat bibliotek;','ptop snyggar till källkod.'])]),
'node-which-typed-array':('Identifiera typen av Typed Array i ett JavaScript-värde',[
 'Identifierar den specifika typen av en Typed Array i JavaScript, till exempel Int8Array, Uint8Array, Uint8ClampedArray eller Int16Array, utan att använda instanceof-kontroller.',
 ('Paketet innehåller också flera små hjälpmoduler:',[
  'available-typed-arrays: returnerar en lista över namn på Typed Array-typer som stöds i den aktuella miljön.','possible-typed-array-names: ger en fullständig lista över alla standardnamn på Typed Array-typer.','is-typed-array: avgör om ett givet värde är någon form av Typed Array.'],'-'),
 'Node.js är en händelsestyrd JavaScript-motor på serversidan.']),
'libjlatexmath-fop-java':('LaTeX-matematikläge i Java (fop-insticksmodul)',[
 ('Biblioteket JLaTeXmath tillhandahåller Java-klasser för att visa även komplexa matematiska formler i Java-program. Några användningsområden:',[
  'Visa text med inbäddade formler, till exempel i en redigeringsruta eller på en JavaHelp-sida.','Skapa en kombinationsruta där användaren kan välja mellan olika formler.','Skapa ett skjutreglage vars skalstreck visar exakta värden, till exempel bråk eller kvadratrötter, i stället för decimaltal.','Visa en formel tillsammans med en funktions graf.'],'-'),
 'Det här paketet innehåller fop-insticksmodulen.']),
'dpf-plugins-ladspa':('Ljudinsticksmoduler från DISTRHO (LADSPA)',[
 'En samling DPF-baserade insticksmoduler i LADSPA-format.',
 ('Följande insticksmoduler och paket ingår:',DPF_NAMES,'-')]),
'gir1.2-ges-1.0':('GObject-introspektionsdata för GES-biblioteket',[
 ('Multimedieramverket GStreamer och dess uppsättning NLE-insticksmoduler för ickelinjär redigering ger byggstenar för att:',[
  'Avkoda och koda många olika format med tillgängliga GStreamer-insticksmoduler.','Enkelt välja delar av strömmar och ordna dem i tidsföljd med NLE-insticksmodulerna.']),
 'GStreamer Editing Services (GES) syftar till att överbrygga klyftan mellan GStreamer/NLE och programutvecklaren. Det erbjuder klasser som förenklar utvecklingen av många slags redigeringsprogram.',
 'Det här paketet innehåller introspektionsdata för GStreamer Editing Services.']),
'go-l2tp':('L2TP- och PPPoE-verktyg byggda med go-l2tp',[
 'go-l2tp är en uppsättning Go-bibliotek för att bygga L2TP-program på Linux-system.',
 ('Den innehåller demoner för flera typer av anslutningar:',[
  'kl2tpd är en L2TPv2-klientdemon (LAC-läge),','ql2tpd hanterar statiska L2TPv3-Ethernetanslutningar,','kpppoed är en PPPoE-serverdemon som kan användas tillsammans med kl2tpd för att skapa anslutningar till L2TP Access Concentrator.']),
 'Go-l2tp-demonerna använder Linuxkärnans delsystem för L2TP och PPP för dataöverföring. PPP-terminering överlåts åt pppd.']),
'redmine':('flexibelt webbprogram för projekthantering',[
 'Redmine är ett flexibelt webbprogram för projekthantering. Det är skrivet med Ruby on Rails och fungerar på flera plattformar och med flera databaser.',
 'Beroenden för databasstöd finns i följande metapaket: redmine-mariadb, redmine-pgsql och redmine-sqlite.',
 ('Funktioner:',[
  'Stöd för flera projekt','Flexibel rollbaserad åtkomstkontroll','Flexibel ärendehantering','Gantt-schema och kalender','Hantering av nyheter, dokument och filer','Flöden och e-postaviseringar','En wiki per projekt','Forum per projekt','Tidrapportering','Anpassade fält för ärenden, tidsposter, projekt och användare','Integrering med versionshanteringssystem (SCM: SVN, CVS, Git, Mercurial, Bazaar och Darcs)','Skapa ärenden via e-post','Stöd för autentisering mot flera LDAP-servrar','Stöd för självregistrering av användare','Stöd för flera språk'])]),
'testng':('testramverk för Java',[
 ('TestNG är ett testramverk inspirerat av JUnit och NUnit. Det tillför funktioner som gör det kraftfullare och enklare att använda, bland annat:',[
  'Annoteringar.','Körning av tester i godtyckligt stora trådpooler enligt olika principer, till exempel en tråd per metod eller en tråd per testklass.','Kontroll av att kod är säker vid flertrådad körning.','Flexibel testkonfiguration.','Stöd för datadrivna tester med @DataProvider.','Stöd för parametrar.','En kraftfull körningsmodell utan TestSuite.','Stöd i många verktyg och insticksmoduler, till exempel Eclipse, IDEA och Maven.','Inbyggd BeanShell för större flexibilitet.','Standardfunktioner i JDK för körning och loggning, utan externa beroenden.','Beroende metoder för testning av applikationsservrar.']),
]),
}
GIR_TAIL='Men dessa byggstenar ger endast åtkomst på strömnivå. Utvecklare av ickelinjära redigerare måste därför skriva mycket kod för att nå de begrepp för ickelinjär redigering som är närmare och mer meningsfulla för slutanvändaren och programmet.'
TESTNG_TAIL='TestNG är avsett att täcka alla kategorier av tester: enhetstester, funktionstester, tester från början till slut, integrationstester med mera.'

def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  parts=[listing(*s) if isinstance(s,tuple) else para(s) for s in sections]
  if name=='gir1.2-ges-1.0':parts[0]+='\n'+para(GIR_TAIL)
  if name=='testng':parts[0]+='\n'+para(TESTNG_TAIL)
  long='\n .\n'.join(parts)
  issues=structure_issues(row['original_long'],long)
  if issues:raise ValueError(f'{name}: {issues}')
  item=dict(row,local_short=short,local_paragraphs=parts,candidate_short=short,
   candidate_long=long,structured_candidate_long=long,
   structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(short,long),
   language_checked=True,second_pass_checked=False,advisory_only=True,
   provenance='manual correction of QA-warning-held exact source; independent review pending')
  result.append(item)
 return result
if __name__=='__main__':
 out=ROOT/'DDTP-ba5135-corrections-001-v2.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
