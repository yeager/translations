#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 221."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-221.json'
SOURCE_HASH='22959553b3ed07b9b8641fa75a41e92db5b0505599371774fcda97d1b0ea6b87'
REVIEW={'python3-discovery': ('bibliotek för att hitta Python-tolkar', ['Du kan ha flera Python-versioner installerade på datorn, exempelvis systemets Python eller versioner från pyenv, mise, asdf eller uv. python-discovery hittar rätt version åt dig.'], 'Samtliga versionskällor och verktygsnamn bevaras.'), 'python3-pydash': ('Python-verktygsbibliotek för funktionell programmering', ['Ett omfattande samlat bibliotek med Python-verktyg för att utföra uppgifter på funktionellt vis. Det bygger på JavaScript-biblioteket Lo-Dash.'], 'Funktionell användning och ursprungsbibliotek återges.'), 'r-cran-areal': ('arealviktad interpolation för GNU R', ['En transparent implementation av arealviktad interpolation som kan kedjas med pipe-operatorn och stöder interpolation av flera variabler i ett enda funktionsanrop. Verktygen erbjuder ett komplett arbetsflöde för validering och skattning som passar både modern datahantering (t.ex. tidyverse) och hantering av rumsliga data (t.ex. sf).'], 'Interpolationsmetod och ramverk bevaras.'), 'r-cran-cyclocomp': ('cyklomatisk komplexitet för R-kod', ['Cyklomatisk komplexitet är ett programvarumått som används för att ange hur komplext ett program är. Det mäter antalet linjärt oberoende vägar genom ett programs källkod. Måttet utvecklades av Thomas J. McCabe, Sr. 1976.'], 'Definition och upphovsuppgifter återges.'), 'r-cran-emoa': ('evolutionära flermålsoptimeringsalgoritmer för GNU R', ['Detta GNU R-paket innehåller en samling byggstenar för att utforma och analysera evolutionära flermålsoptimeringsalgoritmer.'], 'Algoritmtypen och användningsområdena återges.'), 'r-cran-mertools': ('verktyg för analys av regressionsmodeller med blandade effekter', ["Tillhandahåller metoder för att hämta resultat från objekt med modeller med blandade effekter som anpassats med paketet 'lme4'. Gör det möjligt att effektivt konstruera prediktionsintervall från storskaliga linjära och generaliserade linjära modeller med blandade effekter. Metoden bygger på simuleringsramverket i läroboken av Gelman och Hill (2007), Data Analysis Using Regression and Multilevel/Hierarchical Models."], 'Modelltyper, paketnamn och bibliografisk titel återges.'), 'r-cran-pec': ('prediktionsfelskurvor för riskprediktionsmodeller för överlevnad i GNU R', ["Analys av validering av riskprediktioner från överlevnadsmodeller och modeller med konkurrerande risker, baserad på censurerade data med invers viktning och korsvalidering. Merparten av funktionaliteten i 'pec' har flyttats till 'riskRegression'."], 'Valideringsmetoder och flyttat paket bevaras.'), 'r-cran-broom.helpers': ('hjälpfunktioner för tabeller med modellkoefficienter', ["Tillhandahåller en uppsättning funktioner för att arbeta med tabeller från regressionsmodeller som bearbetats med 'broom::tidy()'. Funktionerna kan bland annat gruppera regressionstermer efter variabel, infoga referens- och rubrikrader för kategoriska variabler och lägga till variabeletiketter."], 'Funktionsnamnet och tabelloperationerna återges.'), 'r-cran-pkgmaker': ('utvecklingsverktyg för R-paket', ["Tillhandahåller några grundläggande verktyg för paketutveckling. För närvarande finns hanterare för flera paketspecifika alternativ och register samt verktyg för vinjetter, enhetstester och BibTeX. Det fungerar som baspaket för paket som 'NMF', 'RcppOctave' och 'doRNG' och som utvecklingsmiljö för andra allmänna verktyg som så småningom kommer att paketeras separat. Det är fortfarande under intensiv utveckling och gränssnitten kommer sannolikt att ändras."], 'Paketnamn, verktyg och gränssnittens utvecklingsstatus återges.'), 'r-cran-quickjsr': ('gränssnitt till den lätta JavaScript-motorn QuickJS-NG', ["Ett 'R'-gränssnitt till den portabla 'JavaScript'-motorn 'QuickJS'. Motorn och all samverkan mellan 'R' och 'JavaScript' ingår i paketet och kräver inga andra beroenden än en 'C'-kompilator."], 'Motorn, språken och kompilatorkravet bevaras.'), 'r-cran-webmockr': ('simulering och angivelse av förväntningar för HTTP-anrop', ["Simulerar och anger förväntningar för 'HTTP'-anrop. Innehåller verktyg för att simulera 'HTTP'-anrop, inklusive förväntade anrops- och svarsvillkor. Matcha bland annat 'HTTP'-metod, frågeparametrar, anropskropp och huvuden. Kan användas för enhetstester eller utanför testsammanhang."], 'Anropsvillkor och användningsområden återges.'), 'squid-openssl': ('fullständig webbproxycache (HTTP-proxy med OpenSSL)', ['Squid är en högpresterande cachande proxyserver för webbklienter med stöd för FTP-, ICY- och HTTP-dataobjekt.', 'Detta paket tillhandahåller Squid-binärfiler med fullständigt stöd för SSL-Bump (HTTPS-avlyssning) via OpenSSL.'], 'Produktnamn, protokoll och SSL-Bump återges.'), 'asciidoctor': ('rendering av AsciiDoc till HTML för Ruby', ['Asciidoctor är en processor skriven helt i Ruby som konverterar AsciiDoc-källfiler och strängar till HTML 5, DocBook 4.5, DocBook 5.0 och andra format.'], 'Samtliga formatversioner bevaras.'), 'suricata-update': ('verktyg för att uppdatera Suricata-regler', ['suricata-update är ett verktyg för att enkelt och tillförlitligt hämta och uppdatera regeluppsättningar för IDS/IPS-systemet Suricata. Det hämtar information från externa regelkällor, exempelvis regeluppsättningarna från Emerging Threat/Proofpoint och andra, tar hänsyn till användarkonton och inställningar och sammanfogar alla regler i en fil som Suricata kan läsa in.'], 'Verktygets roll, källor och sammanfogning återges.')}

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
