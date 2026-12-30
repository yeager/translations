#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 243."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-243.json'
SOURCE_HASH='3066f35115172c4442b3a8a6237f29cd4b7560c7894859b93ea5d9019150aaae'
REVIEW={'libopencc1.4': ('kinesisk textkonvertering – körningsbibliotek', ['opencc är ett bibliotek för att konvertera tecken mellan traditionell och förenklad kinesiska.', 'Detta paket innehåller det delade biblioteket och de binära konverteringsordböckerna (/usr/share/opencc/*.ocd2).'], 'Konverteringsriktningar och sökväg återges.'), 'libguice-java': ('lättviktigt ramverk för beroendeinjektion för Java 5 och senare', ['Guice ger stöd för beroendeinjektion genom att använda annoteringar för att konfigurera Java-objekt. Beroendeinjektion är ett designmönster vars grundprincip är att skilja beteende från upplösning av beroenden.', 'Guice gör det möjligt att programmatiskt binda implementationsklasser till ett gränssnitt och sedan injicera dem i konstruktorer, metoder eller fält med annoteringen @Inject. När fler än en implementation av samma gränssnitt behövs kan användaren skapa egna annoteringar som identifierar en implementation och sedan använda annoteringen vid injektionen.'], 'Bindningar, annoteringar och injektionsmål återges.'), 'libsgmls-perl': ('Perl-moduler för bearbetning av SGML-tolkars utdata', ['Detta är en uppsättning Perl 5-rutiner för att bearbeta utdata från SGML-tolkarna onsgmls, sgmls och nsgmls. För att kunna använda paketet på ett meningsfullt sätt behöver du också installera en lämplig SGML-tolk.'], 'Tolkarnas namn och beroendekravet återges.'), 'libxmlunit-java': ('enhetstestning för XML-dokument', ['XMLUnit utökar JUnit och NUnit så att XML kan enhetstestas. Det jämför ett XML-referensdokument med ett testdokument eller resultatet av en transformation, validerar dokument och jämför resultat av XPath-uttryck.'], 'Testfunktioner och ramverk återges.'), 'network-manager-ssh': ('ramverk för nätverkshantering (kärna för SSH-insticksmodulen)', ['NetworkManager är en nätverkstjänst för systemet som hanterar nätverksenheter och anslutningar och försöker hålla nätverksanslutningen aktiv när det är möjligt. Det hanterar Ethernet, Wi-Fi, mobilt bredband (WWAN) och PPPoE-enheter samt tillhandahåller VPN-integration med ett antal olika VPN-tjänster.', 'Detta paket tillhandahåller en VPN-insticksmodul för SSH.'], 'Nätverkstyper, VPN och SSH-modulens roll återges.'), 'luanti-game-minetest': ('Minetest Game – delspel för Luanti-motorn', ['Minetest Game (förkortat MTG) är ett enkelt och fredligt sandlådespel utan egentliga mål eller inbyggda fientliga varelser.'], 'Speltyp och avsaknad av mål och fiender återges.'), 'luanti-server': ('blockbaserad sandlåda med oändlig värld för flera spelare (server)', ['Luanti är ett Minecraft-inspirerat spel som skrivits från grunden och licensierats under LGPL (version 2.1 eller senare). Det stöder både överlevnads- och kreativt läge, flera spelare, dynamisk belysning och en generator för ”oändliga” kartor.', 'Detta är serverpaketet för Luanti.'], 'Licens, spellägen och serverroll återges.'), 'python3-dns': ('DNS-klientmodul för Python 3', ['Den här Python 3-modulen tillhandahåller ett DNS-API för att slå upp DNS-poster inifrån Python 3-moduler och program. Modulen är en enkel och lättviktig implementation. Den är inte lika fullständig som python-dnspython men är användbar för många vanliga tillämpningar. Den stöder inte asynkron körning.'], 'API, jämförelse och begränsning återges.'), 'python3-pymupdf': ('Python-bindning för MuPDF', ['Gör det möjligt att komma åt filer i formaten PDF, XPS, OpenXPS, CBZ, EPUB och FB2 (e-böcker) och är känt för hög prestanda och renderingskvalitet.', 'Funktioner för att bearbeta och skapa PDF-filer finns, däribland hantering av metadata och bokmärken, omstrukturering av dokument, hantering av annoteringar och länkar samt skapande av dokument eller sidor.', 'Detta paket innehåller PyMuPDF.'], 'Format och PDF-funktioner återges.'), 'xmonad': ('lättviktig fönsterhanterare för X11 skriven i Haskell', ['Xmonad är en minimalistisk kakelbaserad fönsterhanterare för X, skriven i Haskell. Fönster hanteras med automatiska layoutalgoritmer som kan konfigureras om dynamiskt. Fönstren placeras alltid så att skärmytan utnyttjas maximalt. Alla funktioner i fönsterhanteraren kan nås enbart med tangentbordet, en mus är helt valfri. Xmonad konfigureras i Haskell och användaren kan implementera egna layoutalgoritmer i konfigurationsfiler. En grundprincip för Xmonad är förutsägbarhet. Användaren ska i förväg veta exakt vilken fönsterplacering en åtgärd leder till.', 'Paketet levereras förkonfigurerat med standardinställningarna. Om du vill bygga din egen konfigurerade version ska du se till att libghc-xmonad-dev är installerat och lägga konfigurationen i ~/.xmonad/xmonad.hs.'], 'Layout, tangentbordsstyrning och konfigurationskrav återges.'), 'android-framework-res': ('resurser för Android-plattformens ramverk', ['Detta paket tillhandahåller Android-ramverkets resurser i en apk-fil, framework-res.apk.'], 'Resurstyp och filnamn återges.'), 'fcitx5-m17n': ('m17n-modul för inmatningsramverket Fcitx5', ['Fcitx5 är nästa generation av inmatningsramverket fcitx. Det erbjuder smidig och modern inmatning med intuitiva grafiska konfigurationsverktyg. Ramverket är mycket utbyggbart med stöd för verktygslådorna GTK+ och Qt, D-Bus-gränssnitt, många olika skrivbordsmiljöer och ett utvecklarvänligt API.', 'Detta paket innehåller m17n-modulen för Fcitx5, som använder libm17n, ett bibliotek för flerspråkig textbearbetning i C.'], 'Ramverk, gränssnitt och modulberoende återges.'), 'fonts-lohit-gujr': ('Lohit TrueType-typsnitt för gujarati', ['Detta paket tillhandahåller TrueType-typsnittet Lohit för språket gujarati, som främst används i den indiska delstaten Gujarat.'], 'Typsnittsformat, språk och region återges.')}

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
