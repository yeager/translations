# Hypha – svensk granskning

Administrationsfiltret för ansökningsomgångars status hade översatts med ”tillstånd”. Källkoden visar alternativen öppen, stängd, inte påbörjad och opublicerad. Strängen ändrades till ”status”.

Hela PO-filen skickades till Weblate och ändringen verifierades genom ny nedladdning.

Exporten innehåller också en tom ”Verify Email”. En tidigare import med föreslagen översättning ändrade inte exporten. API-sökningen visar endast ”Verify email” med svensk översättning. Den versaliserade posten behöver därför utredas i källfilen eller Weblates komponentkonfiguration. Den rapporteras inte som rättad.

Msgfmt godkände filen med en varning om projektnamn i huvudet. L10n-lint rapporterar 0 fel och 42 varningar efter rättelsen. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes.
