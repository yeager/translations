# Nelson – avstämning mot Weblate

Den aktuella engelska Weblate-exporten jämfördes med den lokala källfilen. Kandidaten behåller alla 2 521 nycklar. Granskade texter från Nelsons källkatalog användes där källsträngen stämde exakt eller endast skilde sig i omgivande blanktecken. Återkommande grammatikfel i skalärdiagnostik och omgivande blanktecken korrigerades. changes.json visar 22 ändringar jämfört med föregående kandidat.

Ledger.json redovisar ursprung per post. Många poster bygger fortfarande på mallar, termlistor eller tidigare utkast. En fullständig manuell betydelsekontroll av Weblates egen katalog är därför ännu inte verifierad.

Gettext och formatkontrollen passerade. L10n-lint rapporterade 0 fel och 152 varningar. Svlang, Hunspell, svensk FOSS-terminologi, översättningsminne och Gitleaks kördes på katalogen. Stavnings- och termträffar omfattar tekniska namn och behöver bedömas i sammanhang. Gitleaks fann inga läckor.

Weblate svarade 404 för svensk översättning. Ingen uppladdning gjordes.
