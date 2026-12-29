# Kontroll av kommandoalternativ i MusaCAD

En jämförelse av Weblate-kopian från granskning 393 hittade fyra poster där engelska alternativ inom hakparenteser eller vinkelparenteser skiljer sig från svenskan. Två innehåller endast beskrivande text för jokertecken respektive numeriska alternativ. De andra gäller ATTSYNC och HATCHEDIT.

MusaCADs src/ui/translate.cpp har en funktion som kopplar översatta alternativ till originalens alternativ i samma ordning. ATTSYNC-posten ska därför inte ändras enbart för att orden Ja och Nej skiljer sig från engelskan. Den lokala versionens språk-självtest verifierade svenska ja/nej och alternativen för origo samt bevarade värden och alternativ i 3 425 svenska meddelanden.

Testet kördes med den lokala byggnaden. Det bevisar inte att varje Weblate-post eller varje kommando är korrekt i en distribuerad version.
