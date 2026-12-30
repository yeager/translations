# xemu – kontroll av CI på fork

PR 2837 pekar på 48e0893ffab24cc7b627a41bee2b10258fdb0130. GitHub rapporterade inga körningar för denna revision på forken. En tillfällig gren med samma kod och därefter en tom CI-commit skickades till forken. Ingen ny körning registrerades vid återkontrollerna. Testgrenen togs bort efteråt.

Den tidigare körningen 40391430967 gäller 03e0e9a6a34ff93f22bf133cdcd7863151e8e414. Den hade lyckade Windows- och macOS-byggen men hela körningen misslyckades, med bland annat ett avbrutet Linux-bygge och ett misslyckat Linux aarch64-bygge. Det styrker inte att den aktuella revisionen bygger på alla plattformar. Ingen ändring gjordes i PR:en.
