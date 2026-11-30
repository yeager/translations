# Granskningsåterkoppling till översättaren: flex 2.7.12 (sv)

Källa: [flex 2.7.12 svenska PO-fil](https://translationproject.org/PO-files/sv/flex-2.7.12.sv.po), hämtad 2026-11-29.

Tack för arbetet med den här uppdateringen. Översättningen är komplett och de flesta formatkontroller passerar. Jag hittade några ställen där den tekniska betydelsen eller svenskan kan bli tydligare.

## Föreslagna ändringar

| Prioritet | Rad(er) | Nuvarande formulering | Förslag | Kommentar |
| --- | ---: | --- | --- | --- |
| Hög | 228, 234–239, 241, 246, 251, 288, 384, 407 | ”Backar inte”, ”tillstånd som backar”, ”tabeller backar”, ”backningsinformation” | Använd en konsekvent formulering kring **återgång**. Exempel: `Ingen återgång krävs.`, `%d icke-accepterande tillstånd som kräver återgång.`, `Med komprimerade tabeller krävs alltid återgång.` | Här betyder *backing up* att skannern går tillbaka i indatan för att hitta den senaste accepterade regeln. Nuvarande text låter som att tillstånden eller tabellerna själva backar. Flex-dokumentationen beskriver dessa tillstånd som sådana som kräver backning. [Flex-dokumentationen](https://android.googlesource.com/platform/external/flex/%2B/144b09c2e779ebe798042d09bb0a82331f4b8ed1/doc/flex.texi) |
| Hög | 688 | `'#rad' filnamn innehåller ...` | `Filnamnet i #line innehåller en avgränsare för m4-citat.` | `#line` är ett bokstavligt direktivnamn och ska inte översättas till `#rad`. Behåll den tekniska identifieraren exakt. |
| Hög | 766 | `indata filnamnet får inte innehålla ...` | `indatafilnamnet får inte innehålla ...` | Särskrivningen är fel; sammansättningen skrivs ihop. |
| Medel | 125, 130, 213, 218 | `fel vid skrivande/stängande ...`, `indatafel vid läsande ...` | `fel vid skrivning/stängning av utdatafilen ...`; `fel vid läsning från mallfilen ...` | Verbformerna blir idiomatiskare som substantiv. `utfil` kan gärna bli `utdatafil` och användas konsekvent. |
| Medel | 199 | `bisonbrygga stöds inte för C++-inläsaren.` | `Bison-bryggan stöds inte för C++-inläsaren.` | Produkt-/verktygsnamnet Bison bör ha stor bokstav; Swedish FOSS-termbanken och TM använder `Bison-brygga`. |
| Medel | 424 | `... utöver scannern` | `... utöver inläsaren` | `scanner` återges som `inläsare` på andra ställen i samma fil. Harmonisering gör termen lättare att följa. |
| Medel | 771 | `Det gick inte att allokera %zu stack` | Förtydliga vad `%zu` mäter, exempelvis `Det gick inte att allokera %zu byte på stacken` om värdet avser byte. | Nuvarande formulering saknar en begriplig relation mellan talet och stacken. Kontrollera anropskontexten innan du väljer exakt formulering. |
| Låg | 106, 110, 120 | `pipe misslyckades`, `fork misslyckades`, `exec av %s misslyckades` | Exempelvis `pipe-anropet misslyckades`, `fork-anropet misslyckades`, `Kunde inte köra %s` | Det går att göra felmeddelandena mer naturliga utan att dölja vilka systemanrop som avses. |

## Validering

- `msgfmt --check --check-format`: godkänd; inga format- eller platshållarfel.
- `l10n-lint`: 0 fel och 1 varning. Varningen gäller att de två svenska pluralformerna för `tillstånd` är identiska. Det är i sig korrekt svensk böjning, men raden bör ändå rättas enligt betydelsekommentaren ovan.
- `svlang`: inga anglicismer hittades. Skrivegelträffar gäller främst avsiktliga dubbla blanksteg i den kolumnjusterade kommandoradshjälpen.
- `hunspell-sv`: flaggar främst kommandoflaggor, C-/POSIX-termer och Flex-/Bison-identifierare. De bör inte ändras enbart för att få stavningskontrollen grön.
- Granskad termbank: den generella posten för Flex beskriver verktyget som `snabb lexikalisk analysatorgenerator`; Swedish FOSS-termbanken innehåller ingen separat Flex-glossary. Relevant TM-stöd finns för `Bison-brygga`.

Granskningen gäller de 139 aktiva översättningsposterna i filen. De 72 inaktuella PO-posterna har inte bedömts som del av den aktuella översättningen. Jag har inte ändrat källfilen; förslagen är återkoppling för översättarens beslut.
