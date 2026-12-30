# Peach – svensk kontroll 2026-12-30

Rapporten bygger på hämtade Weblate-enheter före den sista rättningen av tre diagnostik- och menytexter. Dessa finns separat i diagnostik-meny-20261230.

Server: 3 914 enheter. Dev: 2 224. Inga tomma eller fuzzy måltexter i ögonblicksbilden. Weblate rapporterade 749 respektive 442 enheter med kontrollanmärkningar. Dessa är inte liktydiga med lika många översättningsfel.

msgfmt passerade för båda katalogerna. Separat kontroll av dubbla klammerplatshållare hittade inga avvikelser. l10n-lint rapporterade 0 respektive 28 fel, där dev omfattade radbrytningar i löptext och ett kodexempel. Varningar från l10n-lint, svlang, svengelska och hunspell kräver språklig bedömning. Verktygens engelska språkregler har begränsad täckning för kinesiska källtexter. TM och terminologikontroll användes även för ändringsbatcherna. Fullständig manuell granskning av alla långa texter är inte styrkt.
