"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'xfonts-base':('Standardtypsnitt för X',
 wrap('xfonts-base tillhandahåller en standarduppsättning bitmappstypsnitt med låg upplösning. I de flesta fall bör X-typsnittsservern (xfs) och/eller en X-server vara installerad för att göra typsnitten tillgängliga för X-klienter.')),
'xymon':('Övervakningssystem för system, nätverk och program',
 wrap('Xymon (tidigare kallat Hobbit) är ett övervakningssystem för nätverk och program, utformat för storskaliga nätverk. Det fungerar också bra i små nätverk med bara några få noder. Det har låg resursförbrukning, hög prestanda och ett lättanvänt webbgränssnitt.')+P+
 wrap('Nätverkstjänster övervakas på distans. Maskinernas hälsa och statistik övervakas via ett lokalt installerat klientpaket (xymon-client). Ytterligare kontroller, både på distans och lokalt, finns i paketet hobbit-plugins.')+P+
 wrap('Larm kan utlösas när övervakningen upptäcker ett problem och leda till e-postmeddelanden eller anrop till din personsökare eller mobiltelefon.')+P+
 wrap('Xymon har hämtat mycket inspiration från det icke-fria paketet Big Brother men innehåller ingen kod från Big Brother.')),
'aspell-eu':('Baskisk ordlista (Euskera) för aspell',
 wrap('Det här är den baskiska ordlistan (Euskera) för stavningskontrollen aspell.')+P+
 wrap('Observera att denna del för myspell2/aspell inte har uppdaterats av uppströmsprojektet sedan version 3.')),
'aspell-hr':('Kroatisk ordlista för GNU Aspell',
 wrap('Det här paketet innehåller alla filer som behövs för att lägga till stöd för kroatiska i GNU Aspells stavningskontroll.')),
'basket-data':('Datafiler för BasKet Notepads',
 wrap('Programmet tillhandahåller så många korgar (lådor) du önskar. Flera slags objekt (texter, URL:er, bilder med mera) kan dras och släppas i dem.')+P+
 wrap('Det här paketet innehåller datafilerna för BasKet.')),
'biometric-utils':('Verktyg för biometrisk autentisering',
 wrap('Verktyg för biometrisk autentisering. Det här paketet tillhandahåller biometric-config-tool och biometric-device-discover:')+'\n'+bullets([
 'biometric-auth-client: Kommandoradsklienten för tjänsten med ramverket för biometrisk identifiering',
 'biometric-config-tool: Lägg till, ta bort och konfigurera biometriska drivrutiner',
 'biometric-device-discover: Upptäck de enheter som ramverket stöder'])),
'boinctui':('Helskärmelhanterare i textläge för BOINC-klienten',
 wrap('boinctui är ett styrverktyg i textläge för BOINC-klienten som använder hela skärmen. Det kan hantera lokala och fjärranslutna klienter (via boinc RPC) och låter dig växla mellan klienter med en snabbtangent. boinctui använder curses-biblioteket och har följande funktioner:')+'\n'+bullets([
 'Textgränssnitt för helskärm baserat på curses','Växla mellan flera BOINC-klientvärdar med en snabbtangent',
 'Visa uppgiftslista (körs, köad, pausad och så vidare)','Visa meddelandelista','Pausa, återuppta och avbryt uppgifter',
 'Uppdatera, pausa, återuppta, återställ eller neka/tillåt nya uppgifter för projekt',
 'Växla aktivitetsläge för GPU- och CPU-uppgifter','Kör prestandatester','Hantera BOINC-klienten på fjärrvärdar via boinc_gui-protokollet'],'*')),
'byacc':('Berkeley LALR Yacc-tolkgenerator i public domain',
 wrap('Det här paketet tillhandahåller ett verktyg som genererar en tolk genom att läsa en grammatikbeskrivning från en fil och skapa en LR(1)-tolk för den. Tolkarna består av en uppsättning LALR(1)-tolkningstabeller och en drivrutinsrutin skriven i C. Det har en public domain-licens som även omfattar den genererade C-koden.')+P+
 wrap('Paketet har en utökning för bakåtspårning, anpassad från btyacc.')+P+
 wrap('Relaterade paket: bison, btyacc, antlr')),
'cabal-install':('Kommandoradsgränssnitt för Cabal och Hackage',
 wrap('Kommandoradsprogrammet ”cabal” förenklar hanteringen av Haskell-programvara genom att automatisera hämtning, konfiguration, kompilering och installation av Haskell-bibliotek och program.')),
'catimg':('Snabb bildvisning i terminalen',
 wrap('catimg är ett litet program skrivet i C utan beroenden som visar bilder i terminalen. Det stöder formaten JPEG, PNG, ICO och GIF.')+P+
 wrap('Du behöver en terminal med 256 färger för att använda programmet. För bilder med högre upplösning behöver du Unicode-stöd.')),
'fcitx5-unikey':('Vietnamesisk inmatningsmotor för Fcitx5 med Unikey',
 wrap('Det här paketet tillhandahåller ett omslag kring Unikey-motorn för inmatningsramverket Fcitx5. Unikey är en inmatningsmetod för vietnamesiska.')),
'fonts-navilu':('Handskriftstypsnitt för kannada',
 wrap('Det här paketet tillhandahåller ett handskriftstypsnitt för kannadaskrift (kn), som främst används i den indiska delstaten Karnataka.')),
}
