# Valideringssummering

- l10n-lint (utan `--gtk`): delta 46/46 och helfil 6399/6399, inga fel eller varningar.
- msgfmt --check: delta 46 meddelanden och helfil 6399 meddelanden, godkända.
- svlang: delta 10/10; helfil 8,4/10 med dokumenterade signaler i `qa-exceptions.md`.
- Hunspell sv_SE: delta okända tokens dokumenterade i QA-undantagen; helfil 912 unika flaggor (bland annat befintliga namn, API-värden, filformat och kodexempel).
- TBX: de två tillgängliga generella TBX-filerna saknar termer som gäller dessa Wiki.js-strängar.
- Egen helfilsjämförelse: 0 placeholder-, markup- och radbrytningsskillnader; pluralavgränsare i röststrängen bevarade.
- Crowdin QA före uppladdning gav enbart de dokumenterade stavningsflaggorna för korrekta tekniska namn, varumärken och tidsformat.
- Fullfilens serverrekonstruktion jämfördes med den granskade JSON-katalogen: identisk, 0 differenser.
- Gitleaks staged scan: inga läckor.
