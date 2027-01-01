# F-Droid – svensk Weblate-uppladdning

Tre fullständiga granskade PO-filer för website-docs, website-pages och website-posts. Svenska målspråk har ännu inte kunnat skapas med tillgänglig Weblate-behörighet. Ingen uppladdning av dessa tre filer är bekräftad.

Den aktiva användartimern fdroid-sv-po-upload kör dagligen från 1 januari 2027 kl. 11.15 CET. Skriptet hämtar befintliga mål, jämför källnycklar och fyller endast tomma översättningar. Befintliga avvikande eller fuzzy översättningar skrivs inte över. Det hanterar rate limit med väntetid och verifierar via återläsning innan timern stängs av och arbetet arkiveras.

Nio simulerade tester passerade. msgfmt kontrollerades för alla tre kataloger. l10n-lint rapporterade 0 fel och sammanlagt 996 varningar (147 för docs och 849 för posts). Varningarna är automatiska träffar och är inte i sig bekräftade språkfel. Tidigare språkgranskning och underlag finns i fdroid-editorial-followup-20270101.
