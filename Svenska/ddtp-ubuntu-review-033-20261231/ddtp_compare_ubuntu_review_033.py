#!/usr/bin/env python3
"""Source-compared Swedish revisions for the signed Ubuntu selection."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
T={
'python3-synphot':('Simulering av fotometriska data och spektra inom astronomi', '''Synphot simulerar fotometriska data och spektra, inklusive observerade sådana. Det kan använda externa filter, spektra och data. Det går också att använda en fördefinierad standardstjärna (Vega), ett bandpass eller en extinktionslag. Dessutom går det att:

* Skapa komplexa sammansatta spektra med olika modeller.
* Simulera observationer.
* Beräkna fotometriska egenskaper som räkningshastighet, effektiv våglängd och effektiv stimulans.
* Bearbeta ett spektrum, exempelvis genom att rödförskjuta det eller normalisera det till ett angivet flödesvärde i ett visst bandpass.
* Sampla ett spektrum vid angivna våglängder.
* Rita en snabb översiktsbild av ett spektrum.
* Upprepa operationer, exempelvis simulera observationer av flera typer av källor genom flera bandpass.'''),
'python3-ufo2ft':('Omvandling från UFO till fonttools-objekt', 'python3-ufo2ft konverterar teckensnitt från UFO, ett vanligt källformat för teckensnitt, till fonttools-objekt i Python. Objekten kan sedan sparas som OTF- eller TTF-filer.'),
'python3-yt':('Ramverk för analys och visualisering av simuleringsdata (Python 3)', '''Projektet yt syftar till att skapa en integrerad vetenskaplig miljö för att gemensamt ställa och besvara astrofysiska frågor. Det ska omfatta skapande av initialvillkor, körning av simuleringar samt detaljerad utforskning och visualisering av de data som simuleringarna ger. Det ska också tillhandahålla ett standardramverk som gör det möjligt att utbyta fysikaliska storheter mellan programkoder.

Detta paket innehåller Python 3-versionen.'''),
'python3-zope.deferredimport':('Uppskjuten import av Python-moduler', 'Särskilt i paketmoduler vill man ofta kunna importera namn för enkelhetens skull och vänta med själva importen tills den behövs. Paketet zope.deferredimport gör det möjligt att definiera namn i moduler som hämtas från annat håll när de används. Det går också att utfärda varningar om utfasning när en variabel används.'),
'fonts-aksharyogini2':('Aksharyogini2, typsnitt i normal stil för devanagari', 'Detta är ett fritt typsnitt för devanagari som gavs ut till minne av Yogini Joglekar. Det består av ett enda typsnitt i normal stil, till skillnad från föregångaren aksharyogini1 som var en fullständig typsnittsfamilj.'),
'fonts-apropal':('Sans serif-typsnitt för dekorativa skyltar i Warsaw Types', 'Detta är ett sans serif-typsnitt för dekorativa skyltar, även vertikala. Det finns i en stilvariant, BOLD. Det ingår i samlingen Warsaw Types, som yrkesverksamma formgivare har skapat utifrån Warszawas typografiska arv med stöd från Warszawas museum och staden Warszawa. Det är inspirerat av bokhandeln Czytelnik, informationsskyltarna i Warszawas zoo och formgivning i handboken Lettering Techniques av Jan Wojeński.'),
'fonts-cns11643-sung':('Kinesiskt TrueType-teckensnitt, TW-Sung', 'Teckenuppsättningen CNS 11643 (Chinese National Standard 11643), som också officiellt kallas ”Chinese Standard Interchange Code”, är Republiken Kinas officiella standardteckenuppsättning.\n\nTW-Sung ges ut av RDEC, Executive Yuan, ROC. Det täcker teckenplan 1 till 9 enligt CNS11643.'),
'fonts-dotgothic16':('TrueType-teckensnitt baserat på Gothic-bitmappen 16 × 16', 'Dotgothic 16 bygger på det äldre Gothic-bitmappstypsnittet i 16 × 16 pixlar, som väl återskapar känslan hos pixelfonter från äldre videospel, mobiltelefoner och datorskärmar i tryck. Tack vare sin höga läsbarhet har typsnittet blivit populärare på senare år i takt med att pixelkonsten har vuxit i popularitet.\n\nSe https://fontworks.co.jp/fontsearch/dotgothic16std-m/'),
'fonts-elstob':('Typsnitt för medeltidsforskare', 'Typsnittet Elstob, uppkallat efter 1700-talets anglosaxolog Elizabeth Elstob, bygger på Double Pica, som biskop John Fell beställde på 1600-talet.'),
'fonts-gotico-antiqua':('Typsnitt från 1400-talet mellan gotisk och antikva stil', 'Femton typsnitt och en uppsättning initialer är hämtade från dokument som trycktes mellan 1459 och 1482. De bygger på ett pågående forskningsprogram vid Atelier national de recherche typographique (ANRT) som undersöker perioden 1459–1482.'),
'fonts-havana':('Handskriftsliknande typsnitt i äldre polsk kommunistisk stil', 'Typsnittet är inspirerat av Warszawas neonskyltar från före 1989. Liksom tidens bokstavsformer är formgivningen av ”Havava” detaljrik, enhetlig och sofistikerad. Vissa bokstäver är direkt hämtade från särskilda skyltar, som ”K” och ”m” från ”Kosmetyki” och ”t” från ”Mister”. Typsnittets namn syftar på ett tidigare kafé i Warszawa som hette Havana.'),
'fonts-mph-2b-damase':('Typsnitt med teckenintervall från Unicode 4.1', 'MPH 2B Damase är ett SuperUnicode-typsnitt med intervall i plan 1 och intervall som lades till i Unicode 4.1. Dessa omfattar bland annat tifinagh, kharosthi, hPhags-pa och fornpersisk kilskrift.\n\nStödet för vissa skriftsystem är ofullständigt eftersom typsnittet saknar kontextberoende substitution via OpenType-tabeller och sammansatta glyfer som behövs för fullt stöd för kharosthi och andra skriftsystem. Läs Debians README för en utförligare beskrivning av problemen detta kan orsaka.'),
'fonts-nafees':('Nafees, fritt OpenType-typsnitt för urdu', 'Detta är ett fritt OpenType-typsnitt för urdu (Nafees Web Naskh), utformat och utvecklat av Center for Research in Urdu Language Processing (CRULP) vid National University of Computer and Emerging Sciences (http://www.nu.edu.pk/).'),
'fonts-oradano-mincho-gsrr':('Japanskt typsnitt i retrostil från Meijiperioden', 'Oradano Mincho är ett japanskt typsnitt i retrostil från Meijiperioden. Det innehåller också GSRR, det vill säga grekiska, symboler, romerska och ryska tecken.\n\nTypsnittet täcker alla andra tecken än kanji samt vissa kanjitecken i JIS X 0213:2004.'),
'fonts-play':('Minimalistiskt sans serif-typsnitt', 'Play är ett minimalistiskt sans serif-typsnitt formgivet av Jonas Hecksher, typografisk chef på Playtype™ Type Foundry. Alla bokstäver i Play utgår från ”O”, som är både fyrkantigt och runt. Play har stora, öppna inre former, hög x-höjd för gemener och ett professionellt men vänligt utseende. Kombinationen ger Play god läsbarhet och tydlighet.'),
'fonts-proggy':('Breddfast bitmappstypsnitt för programmering', 'Detta är en uppsättning skärmteckensnitt med fast bredd, avsedda för kodlistningar. Detta är endast den minsta versionen av teckensnittssamlingen.'),
'fonts-sn-pro':('Vänligt nytt typsnitt baserat på Nunito', 'Ett vänligt nytt typsnitt med öppen källkod som är gratis för både privat och kommersiellt bruk. Varje tecken har omsorgsfullt formgivits på nytt med förbättrat stöd för Markdown och ligaturer. Denna typsnittsfamilj uppdateras och förbättras fortlöpande.\n\nUtformat hos Supernotes. Baserat på Nunito av Vernon Adams.'),
'fonts-yusei-magic':('Handskriftsliknande typsnitt med permanent tusch', 'Yusei Magic bygger på handskrivna bokstäver med permanent tusch. Det har tjocka lodräta och tunna vågräta streck och syns därför tydligt. Bokstavsformerna förenar kraftiga linjer med luftiga, mjuka former. Det rekommenderas särskilt för handskrift på svarta tavlor och för popkonst.\n\nTypsnittet innehåller glyfer från Google Latin Core, hiragana, katakana, JIS nivå 1 och 2 samt IBM Extended Kanji (Han).\n\nSe https://github.com/tanukifont/YuseiMagic'),
'libxml-dom-xpath-perl':('XPath-stöd för XML::DOM med XML::XPathEngine', 'XML::DOM::XPath låter dig använda XML::XPath-metoder för att ställa frågor till ett DOM. Det är ofta enklare än att enbart förlita sig på getElementsByTagName. Du kan använda alla metoder i XML::DOM.\n\nDetta bör bara användas om du har befintlig kod som använder XML::DOM. Om du startar ett nytt projekt och kan installera XML::LibXML och det underliggande libxml2 får du DOM, XPath-stöd och betydligt fler möjligheter och högre hastighet.'),
'python3-aioconsole':('Asynkron konsol och gränssnitt för asyncio', 'Paketet tillhandahåller asynkrona motsvarigheter till vanliga interaktionsfunktioner som input, print och exec. Det innehåller en interaktiv loop för en asynkron Python-konsol och ett skript som ger tillgång till asyncio-kod under körning. Kommandoradsgränssnitt kan anpassas med argparse, och biblioteket stöder strömmar för gränssnitten i stället för standardströmmarna. Det samverkar med Pythons körmiljö för att underlätta asynkron programmering.'),
}
def wrap(s):
 return '\n .\n'.join('\n'.join(textwrap.fill(line,76,initial_indent=' ',subsequent_indent='   ' if line.startswith('* ') else ' ',break_long_words=False,break_on_hyphens=False) for line in p.splitlines()) for p in s.split('\n\n'))
def write(name,rows):
 (ROOT/name).write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
rows=json.loads((ROOT/'DDTP-ubuntu-review-selection-033.json').read_text())
assert {r['package'] for r in rows}==set(T)
out=[]
for r in rows:
 s,l=T[r['package']]; l=wrap(l)
 out.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note='Compared source and revised terminology, grammar and technical identifiers.'))
write('DDTP-ubuntu-proposals-033.json',out)
print('Reviewed',len(out))
