# JASP Power – svenskt förslag för aktuell QML-katalog

Weblates svenska QML-fil hade 638 tomma poster. Det lokala underlaget täckte 559 med samma kontext och källtext samt fem med entydig källtext i annan kontext. Ytterligare 74 poster, fördelade på 72 unika nya källtexter, översattes. QML-merged.po är hela filen och changes.json redovisar varje texts ursprung.

Den tidigare granskade kandidaten bygger på källrevision cc3d5b3bdca146e896e7f058400d8c8f03d7ba86. Weblate har en annan nyckeluppsättning. build.py matchar därför kontext och exakt källtext och behåller Weblates aktuella källposter. Formatmarkörer och vissa matematiska tecken jämförs.

Weblate nekade uppladdningen med HTTP 403 eftersom översättningen är låst. R-komponentens svenska språk saknades och skapande nekades också med HTTP 403. Ingen liveöversättning är bekräftad. result.json och R-create-result.json innehåller serversvaren.

Msgfmt passerade. L10n-lint gav 0 fel och 5 varningar, bland annat skiljetecken och kolon. Svlang, skrivregler, svengelska, hunspell-sv, svenska översättningsminnen och FOSS-termbanken kördes för de nya texterna. Den tidigare kandidatens kontroller finns i jasp-power-reviewed-20261231. Fullständig JASP-körning har inte gjorts för det nya underlaget.
