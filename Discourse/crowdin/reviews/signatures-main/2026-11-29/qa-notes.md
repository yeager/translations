# Signatures – granskning 2026-11-29

- 14 källfraser radgranskades; 9 nya översättningar skickades in, 4 befintliga översättningar korrigerades och en befintlig översättning (`Min signatur`) granskades och behölls. Pluralnyckeln består av två former, vilket gav 14 uppladdade översättningsposter.
- `msgfmt --check --check-format`: godkänd. `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv --reference source.pot`: inga fel eller varningar.
- `svlang skrivregler` och `svlang svengelska`: inga fynd.
- Hunspell-sv markerar endast den tekniska platshållaren `count`; den ska förbli oförändrad.
- Crowdin preflight QA: inga varningar. Efter uppladdning: 14/14 QA-kontroller passerar. Samtliga 14 ändrade poster återlästes exakt. Översättningsgrad 100 %, godkännandegrad 23 % oförändrad.
- Ingen HTML, Markdown, genväg eller länk behövde bevaras. `%{count}` bevarades exakt i båda pluralformerna. Känslig varning `RESETS` behåller versal betoning som `ÅTERSTÄLLER`.
