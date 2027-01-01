# F-Droid – uppdaterad svensk dokumentation

Jämförelsen från 5cc8983551e091e5770270d0f1f92905c325dfef till d191fea4ff34483ce4526d756d414e59dca4826c visar en ändrad källfil, Inclusion_Policy.md. Tio nya textstycken översattes och tio ersatta poster togs bort. Hela svenska dokumentationskatalogen innehåller 2 039 översatta poster.

inclusion.pot extraherades med po4a från den nya källfilen. update.py uppdaterar föregående katalog och bevarar övriga översättningar. changes.json redovisar ändringarna.

Msgfmt kontrollerade hela katalogen. L10n-lint gav 0 fel och 147 varningar för hela katalogen och 0 fel och varningar för de tio nya posterna. Svlang, Hunspell, Swedish FOSS Terminology och svenska översättningsminnen kördes på ändringarna. Kod och egennamn kan ge falska stavningsträffar.

Weblate svarade HTTP 429 med retry-after. Tidigare försök att skapa svenska för Website Docs, Pages och Posts fick HTTP 403. Den uppdaterade helfilen är därför lokalt förberedd och ännu inte uppladdad. MR 1688 är fortsatt utkast. Svenska saknas i masterkonfigurationen.
