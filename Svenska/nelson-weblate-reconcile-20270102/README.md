# Nelson – svensk Weblate-katalog

Den engelska Weblate-exporten jämfördes med källsnapshoten. Kandidaten innehåller samtliga 2 521 nycklar. Granskningen omfattade tekniska meddelanden, mallar, gränssnittsetiketter och tidigare översättningar. Överlagringarna i reviewed-*.json och ledger.json redovisar arbetet. changes.json visar 162 skillnader mot föregående kandidat.

Formatkontrollen omfattar printf-, Qt-, klammer- och HTML-markörer, radbrytningar och omgivande blanktecken. Inga avvikelser hittades. msgfmt passerade. l10n-lint rapporterade 0 fel och 131 varningar, huvudsakligen skiljetecken och versalisering. Svlang, Hunspell, svensk FOSS-terminologi, översättningsminne och Gitleaks kördes på hela katalogen. Stavnings- och termträffar omfattar tekniska namn och kodfragment. Gitleaks fann inga läckor.

Weblates API nekade skapande av svenska med HTTP 403 (permission_denied). Komponenten rapporterar locked=true. Ingen översättningsfil skickades. Resultatet finns i language-creation-result.json.

build.py kontrollerar den levande engelska exporten innan kandidaten byggs. validate.py kontrollerar struktur och skapar katalogen för granskning.

Tre meddelanden om skrivskyddade egenskaper förtydligades med att ett värde inte kan tilldelas. Den engelska Weblate-exporten jämfördes igen vid bygget. Den svenska katalogen är fortfarande en lokal kandidat eftersom skapande av språket nekades.
