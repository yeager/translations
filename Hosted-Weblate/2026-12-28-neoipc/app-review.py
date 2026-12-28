import polib,pathlib,re,collections
root=pathlib.Path(__file__).parent
translations="""Ladda upp
Åtgärden misslyckades
Filen har laddats upp.
Visningsnamn
Valfritt. Om fältet lämnas tomt används en tidsstämpel som standard.
Välj fil
Det gick inte att läsa in listan
Posten har tagits bort.
Inga objekt.
ID
Storlek
Uppladdad
Åtgärder
Ta bort
...
Aktuell fil
Det gick inte att läsa in
Filen har tagits bort.
Ingen {{singular}} har laddats upp.
uppladdad {{when}}
Ta bort
Ersätt
Referensdata
referensdatamängd
Referensdatamängder
Etikett som visas för användaren i väljaren i formuläret för referensrapporten.
Rapportperiod
Länder
(valfritt)
Valideringsundantag
fil med valideringsundantag
Filer med valideringsundantag
En etikett för administratörer. Rapporterna tillämpar den sparade listan utan att visa dess namn.
Listan med valideringsundantag sparades inte —
Listan med valideringsundantag sparades inte eftersom den är ogiltig.
Din DHIS2-session har avslutats. Läs in sidan på nytt för att logga in igen.
Välj minst en avdelning.
Välj en datafil att ladda upp.
Det valda konfidensintervallet är ogiltigt.
Den valda referensdatamängden är inte längre tillgänglig. Välj en annan.
Det valda rapportspråket är inte tillgängligt.
En sparad referensdatamängd och filter för direkt hämtning kan inte kombineras. Rensa det ena alternativet.
Den uppladdade datafilen anger redan avdelningen, så ingen avdelning kan väljas samtidigt.
Ett av värdena innehåller otillåtna tecken.
En valideringsregel som du valde är inte längre tillgänglig. Läs in sidan på nytt för att se aktuella regler.
Den uppladdade filen är inte en giltig referensdatamängd.
Den uppladdade filtypen stöds inte.
Det begärda objektet finns inte längre.
Du har inte behörighet att utföra åtgärden.
Begäran var ogiltig.
Något gick fel när rapporten skapades. Försök igen.
Rapporten är inte tillgänglig i det begärda formatet eller språket.
Begäran kunde inte slutföras.
Välj minst en valideringsregel.
Välj en datafil innan du skickar in formuläret.
Det gick inte att läsa in NeoIPC-appens data
Okänt fel
Alla
Frekvens
Ingen
Sammanfattningstabell för datavalidering
Figur över födelsevikt
Figur över gestationsålder
Tabell över incidenstäthet
Tabell över enhetsassocierad incidenstäthet
Tabell över frekvensen av smittämnen per infektion
Tabell över detektionsfrekvens för smittämnen
Tabell över risktäthet
Tabell över antibiotikaanvändning
Tabell över frekvensen av kirurgiska ingrepp
Tabell över infektioner med resistenta patogener
Tabell över resistensfrekvens hos organismer
Tabell över frekvensen av antibiotikaresistenstester
Tabell över sekundär BSI-frekvens
Från
Till
Dessa organisationsenheter kan inte väljas eftersom de saknar `code` i DHIS2-metadata. Be dem som underhåller NeoIPC-metadata att lägga till en kod så att enheterna kan tas med i rapporter.
Det gick inte att läsa in organisationsenheter —
Rensa
Sök
Ingen träff
Filter för patientpopulation
Födelsevikt (g)
Gestationsålder (veckor)
Inkludera patienter utanför kärngruppen
Referensdatamängd för jämförelse
Referensdatamängd att jämföra med
Automatiskt — bästa matchning för dessa inställningar
Välj en datamängd manuellt
Ingen — visa endast dina data
Ingen jämförelsedatamängd
Ingen jämförelsedatamängd vald
Ungefärlig matchning
Ingen datamängd matchade din kohort och ditt land exakt. Den närmaste tillgängliga valdes. Byt till manuellt val för att ändra detta.
Inga referensdatamängder
Det finns ännu inga sparade referensdatamängder.
Konfidensintervall
Bakändens standardvärde om inget anges.
(bakändens standardvärde)
Inkludera introduktionstexter
Inkludera metodtexter
Rapportspråk
Lämna tomt för att använda språket i DHIS2-gränssnittet om rapporten finns på det språket, annars engelska.
(gränssnittets språk om tillgängligt, annars engelska)
Ladda upp partnerdatafil (JSON)
Utdataformat
Visa som HTML
Hämta som PDF
Hämta rapportdata som JSON
Datakälla
Online — hämta aktuella DHIS2-data
En uppladdad fil innehåller redan dessa data.
Avdelningar
Inga avdelningar kan väljas
Alla avdelningar inom ditt område är testenheter. Aktivera ”Inkludera testdata” under Avancerat för att välja dem.
Alla avdelningar inom ditt område är testenheter som utesluts från rapporterna. Be en administratör att inkludera testdata.
Avdelning
Fler alternativ
Jämförelse
Innehåll
Språk
Avancerat (endast administratörer)
Inkludera testdata
Inkludera tolkning av avvikande värden
Rätta de markerade fälten
Skapa
Standard
Minimal
Fullständig
Anpassad
Innehållsförinställning
En förinställning fyller i innehållsalternativen nedan. Välj ”Anpassad” för att redigera varje alternativ själv.
Innehållsförinställningarna kunde inte läsas in. Varje innehållsalternativ nedan kan ställas in manuellt.
Period
Födelsevikt
g
Valfri
Gestationsålder
v
Kohort
från {{from}}
till {{to}}
Alla perioder
alla patienter
endast kärngruppen
inkl. testenheter
inga testenheter
FV {{range}}
GA {{range}}
Alla länder
Land
Referensdatamängd
(ingen)
Välj en förberäknad referensdatamängd att visa.
Filter för direkt hämtning (endast administratörer)
Inaktiverat — en sparad datamängd har valts ovan.
Används när ingen sparad referensdatamängd har valts.
Standardfilter för patienter
Tillämpa
Hoppa över
Värdet för ”från” får inte överstiga värdet för ”till”.
Startdatum får inte vara efter slutdatum.
Alla avdelningar inom ditt område är testenheter. Aktivera ”Inkludera testdata” under Fler alternativ för att välja dem.
Lämna tomt för att validera alla avdelningar som du kan se.
Valideringsregler
Regellistan kunde inte läsas in
Rapporten tillämpar alla regler.
Läser in valideringsreglerna
Välj alla
Rensa alla
Regel {{id}}
Tillämpa valideringsundantagen
Lägg till en bilaga med oanvända valideringsundantag
Adressen som patientlänkarna pekar på kunde inte läsas in.
Patientlänkarna i rapporten pekar på {{address}}.
Patientlänkarna i rapporten pekar på {{address}}, den DHIS2-adress som rapporttjänsten hämtar data från, eftersom ingen offentlig DHIS2-adress har konfigurerats.
Partnerrapport
Referensrapport
Valideringsrapport
Skapar rapport…
Rapporten är klar.
Hämtningen har påbörjats.
Rapporten kunde inte skapas
{{seconds}} s har gått
Ingen NeoIPC-åtkomst
Öppna navigeringsmenyn
__MANIFEST_APP_TITLE
__MANIFEST_APP_DESCRIPTION
__MANIFEST_SHORTCUT_Partner Report
__MANIFEST_SHORTCUT_Reference Report
__MANIFEST_SHORTCUT_Validation Report
__MANIFEST_SHORTCUT_Reference data
__MANIFEST_SHORTCUT_Validation exceptions""".splitlines()
po=polib.pofile(str(root/'original/neoipc-app/en.po'))
assert len(po)==len(translations),(len(po),len(translations))
(root/'reviewed').mkdir(exist_ok=True)
for e,t in zip(po,translations):
 assert collections.Counter(re.findall(r'\{\{.*?\}\}',e.msgid))==collections.Counter(re.findall(r'\{\{.*?\}\}',t)),e.msgid
 e.msgstr=t
po.metadata.update({'Language':'sv','Language-Team':'Swedish'})
po.save(str(root/'reviewed/neoipc-app.sv.po'))
