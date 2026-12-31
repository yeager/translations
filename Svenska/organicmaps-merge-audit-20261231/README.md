# Organic Maps – svensk PR 14218

Sammanfogningskonflikten löstes mot aktuell master utan att skriva om PR-historiken. De 88 svenska posterna återfördes till uppströms språkfilen efter kontroll av oförändrade engelska källtexter. Qt-katalogen jämfördes med samma poster.

PR-huvudet uppdaterades till 07f4311d849fb099bd3266e288a5999ef5359f0a. GitHub rapporterade sammanfogningsbar men blockerad för sammanslagning. Båda filernas blobhashar verifierades via API:t.

Qt lrelease6 kompilerade 278 färdiga översättningar. Msgfmt och l10n-lint passerade för de 88 granskade posterna. Svlang, Hunspell, svensk termbank och svenskt översättningsminne användes som stöd. Fullständig appbyggnad gjordes inte.

swedish.patch visar ändringarna relativt master. refs.json, changes.json, result.json och readback.json dokumenterar underlaget och återläsningen.
