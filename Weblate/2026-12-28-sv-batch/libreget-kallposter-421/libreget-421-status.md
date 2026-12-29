# LibreGet avstämt mot aktuella Weblate-poster

Weblates engelska komponent hämtades med API:et i fem sidor. Alla 4 646 källposter matchar den aktuella engelska filen och det nya svenska utkastet. Den äldre lokala källögonblicksbilden skilde sig i 431 formuleringar och ska inte användas för import.

27 texter granskades och korrigerades mot de aktuella källposterna. Övriga översättningar är fortfarande utkast och har fuzzy i PO-filen. JSON-filen är ett separat importutkast och saknar PO-filens granskningsmarkeringar.

msgfmt kontrollerade hela PO-filen. svlang, hunspell-sv, l10n-lint, terminologibank och svenska översättningsminnen kontrollerades för ändringarna. Lint gav noll fel och noll varningar. svlang markerade issues i en GitHub-sökväg. Inga exakta TM-träffar.

Svenska saknas fortfarande i Weblate-komponenten. Ingen import har gjorts.
