# LMMS Transifex – poster 1920–1999

Alla 80 poster granskades rad för rad mot LMMS-källkod och svenska granskningsverktyg. 14 översättningar korrigerades och verifierades med återläsning från Transifex API. Ändringarna gäller vågformsnamn i LB302, Moog-stavning, LFO-förkortning, konfigurationsfelmeddelanden, projektsåterställning och filbläddrarens initiering. Menytexten “Öppna…” saknar accelerator eftersom översatt Ö inte är en giltig mnemonic enligt l10n-lint.

Källkoden visar att knappen med vågformsikonen kallad `White noise wave` delar verktygstipsfunktionen för exponentialvåg respektive vitt brus; översättningen “Vågform med vitt brus” behåller en tydlig etikett medan verktygstipsen anger den valda vågformen. Dialogen för återställning varnar om borttagning av återställda filer i plural. Filbläddrarna är en del av sidopanelen. Övriga översättningar behölls efter kontextkontroll.

QA: `msgfmt --check` lyckades. l10n-lint rapporterar inga fel eller varningar. svlang hittar inga anglicismer eller skrivregelfel. Hunspell-markerade förkortningar och egennamn kontrollerades manuellt.
