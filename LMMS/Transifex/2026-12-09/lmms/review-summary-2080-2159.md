# LMMS Transifex – poster 2080–2159

Alla 80 poster granskades rad för rad mot LMMS-källkod och svenska granskningsverktyg. 42 översättningar korrigerades och verifierades genom återläsning från Transifex API. Ändringarna gäller Mallets direktljudsblandning, VST-reglage, taktartens täljare/nämnare och framför allt konfigurationsfönstret för skalor och tangentmappningar.

Källkoden visar att taktartsreglagen ställer in taktartens täljare och nämnare. Tangentmappningen kopplar MIDI-tangenter till skalsteg och återkommer periodiskt utanför angivet omfång; texten lämnar nu detta korrekt och bevarar alla fem källans rader. Parametrarna för BandedWG är tryck och stråkhastighet. Två VST-knappar hade avsiktliga utfyllnadsblanksteg, som bevarades.

QA: `msgfmt --check` lyckades. l10n-lint rapporterar 0 fel och 0 varningar. svlang hittar inga anglicismer eller skrivregelfel. Hunspell-markerade förkortningar och facktermer kontrollerades manuellt.
