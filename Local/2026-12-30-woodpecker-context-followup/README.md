# Woodpecker – svensk kontextgranskning

Källrevision 79352db346bb8c55d21ad16f8940997af813ecd9 är oförändrad på upstream main vid kontrollen. Två texter har justerats. Den generiska tomlistetexten fungerar nu med både Grener och Pullförfrågningar, som källkoden skickar in med stor begynnelsebokstav. Instruktionen för listan över tillåtna insticksmodulsavbildningar förtydligas. Se changes.tsv.

Alla 502 nycklar och interpolationsfält validerades och renderades med Vue I18n utan fel. Produktionsbygget passerade med den uppdaterade katalogen. Vite varnade om stora kodpaket och två externa skript. Msgfmt, l10n-lint och svlangs konsistenskontroll passerade utan fel. L10n-lint rapporterade tre varningar. Svlangs språkregler, svengelska, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd.

Weblates API rapporterade new_lang=contact och 28 språk utan svenska. Projektets översättningsinstruktioner hänvisar till Weblate och avvisar PR:er för andra språk än engelska. Kontakta projektet för att aktivera svenska innan uppladdning. Ingen extern ändring eller kontakt har skickats.
