#!/usr/bin/env python3
"""Stage direct source comparisons for numerical and image libraries."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'libvips42t64': (
        'Bildbehandlingssystem för mycket stora bilder',
        ['VIPS är ett bildbehandlingssystem som utformats med tanke på effektivitet. Det fungerar bra för stora bilder, även sådana som är större än datorns RAM-minne, och för färgarbete. Det kan utföra många bildmanipuleringar mycket snabbare än andra paket som ImageMagick och GIMP och har särskilda funktioner, till exempel för att skapa en enda mosaikbild av flera delar.',
         'VIPS består av två huvudkomponenter, ett bildbehandlingsbibliotek med några kommandoradsverktyg och ett kalkylbladsliknande grafiskt gränssnitt. Det grafiska gränssnittet finns i paketet nip2.',
         'Paketet innehåller körningsbiblioteken som behövs för att köra program länkade mot vips-biblioteket.'],
        'Minnesgränsen, mosaikbilderna och skillnaden mellan bibliotek och nip2 har kontrollerats.'),
    'r-cran-ucminf': (
        'Allmän icke-linjär optimering utan bivillkor',
        ['En algoritm för allmän icke-linjär optimering utan bivillkor. Algoritmen är av kvasi-Newton-typ och använder BFGS-uppdatering av den inversa Hessianen samt mjuk linjesökning där indata till linjesökningsalgoritmen övervakas på ett sätt som liknar en förtroenderegion. Gränssnittet till ”ucminf” är utformat för att enkelt kunna bytas mot ”optim”.'],
        'Kvasi-Newton, BFGS, invers Hessian och förhållandet till optim har kontrollerats.'),
    'r-cran-timeseries': (
        'GNU R-paket för finansiell ingenjörskonst – timeSeries',
        ['Paketet tillhandahåller funktioner för finansiella tidsserieobjekt och ingår i Rmetrics, en samling paket för finansiell ingenjörskonst och beräkningsfinans som skrivits och sammanställts av Diethelm Wuertz med flera.',
         'timeDate tillhandahåller funktioner för finansiella tidsserieobjekt.'],
        'Rmetrics, timeSeries och källans hänvisning till timeDate har bevarats.'),
    'libeet1': (
        'Läsning och skrivning av datablock i EFL-filer',
        ['Eet är ett litet bibliotek för att skriva valfria datablock till en fil och vid behov komprimera varje block, ungefär som en zip-fil. Det medger också snabb läsning från valfria positioner i filen i efterhand. Det använder inte zip eftersom zip i sig är mer komplext än vad som behövs och det var betydligt enklare att implementera detta direkt här.',
         'Det är litet, snabbt och utför sin uppgift. Koden har rikligt med kommentarer och är fullständigt dokumenterad.',
         'Detta ingår i Enlightenment Foundation Libraries (EFL).'],
        'Datablock, valfri komprimering och direktåtkomst har kontrollerats.'),
    'libterm-ui-perl': (
        'Enklare användargränssnitt för Term::ReadLine',
        ['Term::UI förenklar hanteringen av att formatera en fråga och kontrollera svaret. Om svaret är ogiltigt informeras användaren och får frågan igen.',
         'Ge bara funktionen frågan du vill ställa, eventuella svarsalternativ och ett standardsvar så sköter Term::UI resten.',
         'För ja- eller nej-frågor finns dessutom en genväg.'],
        'Term::UI, svarsalternativ, standardsvar och omfrågning har kontrollerats.'),
    'node-d3-array': (
        'Manipulering, sortering, sökning och sammanfattning av arrayer med mera',
        ['Data i JavaScript representeras ofta av en array, så man brukar manipulera arrayer när man visualiserar eller analyserar data. Vanliga sätt är att ta ett sammanhängande utsnitt (delmängd) av en array, filtrera en array med en predikatfunktion och mappa en array till en parallell uppsättning värden med en transformationsfunktion.',
         'Innan du tittar på uppsättningen verktyg som modulen tillhandahåller bör du bekanta dig med de kraftfulla arraymetoder som är inbyggda i JavaScript.',
         'Node.js är en händelsebaserad JavaScript-motor på serversidan.'],
        'Utsnitt, predikatfunktion, transformation och JavaScripts inbyggda metoder har kontrollerats.'),
}
if __name__ == '__main__':
    staging.main()
