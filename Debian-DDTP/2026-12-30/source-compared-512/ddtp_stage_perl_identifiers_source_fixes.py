#!/usr/bin/env python3
"""Stage source-compared drafts preserving Perl and R identifiers."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'liblog-message-perl': (
        'Kraftfull och flexibel mekanism för meddelandeloggning',
        ['Log::Message är en generell mekanism för att lagra meddelanden. Du kan lagra meddelanden på en gemensam eller privat stack och tilldela dem metadata. Vissa metadata läggs till automatiskt, till exempel en tidsstämpel och ett stackspår. Andra kan du ange själv, till exempel en tagg för att identifiera eller gruppera meddelandet och en nivå för hur det ska hanteras, exempelvis om det ska loggas eller utlösa ett undantag.',
         'Log::Message har också kraftfulla funktioner för att söka bland poster med reguljära uttryck för meddelanden, taggar och nivå.'],
        'Log::Message, metadata och de tre sökfälten har kontrollerats.'),
    'libfuture-asyncawait-perl': (
        'Syntax för att skjuta upp subrutiner i väntan på futures',
        ['Future::AsyncAwait tillhandahåller syntax för att skjuta upp och återuppta subrutiner medan de väntar på att futures ska bli klara. Syftet är att göra kod som utför asynkrona operationer med futures tydligare och mer uttrycksfull än när man enbart kedjar med then och använder andra tekniker på objekten själva. Liknande syntax används i flera andra språk, särskilt C# 5, ECMAScript 6 och Python 3. Även Rust överväger att införa den.',
         'Den nya syntaxen använder två nya nyckelord, async och await.',
         'Modulen utvecklas fortfarande aktivt. Den verkar nu tillräckligt stabil för de flesta användningsfall och har testats mycket i många olika situationer. Enstaka minnesläckor kan dock fortfarande förekomma, särskilt om futures som ännu väntar överges.'],
        'Modulnamn, nyckelord, språkversioner och förbehållet om minnesläckor har kontrollerats.'),
    'libb-hooks-op-check-perl': (
        'Perl-gränssnitt för OP-kontrollåteranrop',
        ['B::Hooks::OP::Check tillhandahåller ett gränssnitt för XS-moduler att ansluta till återanropen i PL_check, som ingår i Perls kärna. Det gör att en C-funktion kan anropas i det sista steget av kompileringen av operationsträdet, beroende på det angivna operationsnumret (op_type).'],
        'Modulnamn, PL_check, XS och op_type har kontrollerats.'),
    'libgit-wrapper-perl': (
        'Perl-modul för gränssnitt till gits kommandorad',
        ['Git::Wrapper tillhandahåller ett API för git som använder Perl-datastrukturer för att skicka argument i stället för alternativ på kommandoraden som git gör.',
         'Om inget annat anges i dokumentationen är varje git-underkommando tillgängligt som en metod på ett Git::Wrapper-objekt. Byt ut eventuella bindestreck i git-kommandot mot understreck.'],
        'Git::Wrapper och skillnaden mellan argument och kommandoradsalternativ har kontrollerats.'),
    'r-cran-rio': (
        'GNU R-paket med verktyg för dataimport och dataexport',
        ['Förenklad import och export bygger på antaganden som användaren troligen kan godta. import() och export() avgör datastrukturen utifrån filändelsen. Rimliga standardvärden används vid import och export, till exempel stringsAsFactors=FALSE. Webbaserad import stöds direkt, även via SSL/HTTPS. Komprimerade filer kan läsas utan uttrycklig uppackning och snabba importpaket används där det är lämpligt. En extra hjälpfunktion, convert(), gör det enkelt att konvertera mellan filtyper.'],
        'Funktionsnamnen och stringsAsFactors=FALSE har bevarats och importfunktionerna kontrollerats.'),
    'python3-marshmallow': (
        'Lättviktsbibliotek för konvertering av komplexa datatyper',
        ['Ett bibliotek som är oberoende av ORM, ODM och ramverk och som konverterar komplexa datatyper, till exempel objekt, till och från Pythons inbyggda datatyper.'],
        'Konverteringens båda riktningar och oberoendet av ramverk har kontrollerats.'),
    'flatseal': (
        'Hantera Flatpak-behörigheter',
        ['Flatseal är ett grafiskt verktyg för att granska och ändra behörigheterna för dina Flatpak-program.'],
        'Behörigheterna tillhör programmen och Flatpak-namnet har korrigerats.'),
}
if __name__ == '__main__':
    staging.main()
