# Shadow PR 1873, plural och tidsangivelser

Rättade pluralformen och stavningen i meddelandet om misslyckade inloggningar. Kontrollerade argumentens ordning i lib/failure.c. Första strängen är senaste tidpunkten och den andra anger terminalen. Båda svenska formerna använder nu rätt ordning.

Hela katalogen passerade msgfmt med formatkontroll. L10n-lint varnar för identiska svenska pluralformer. Ordet ”inloggningsfel” har samma form i singular och plural. Svlang, Hunspell, terminologi och översättningsminne användes som stöd. Ändringen skickades till PR-grenen och återlästes.
