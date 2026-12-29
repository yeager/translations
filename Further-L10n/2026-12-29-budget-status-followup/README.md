# Budget – transaktionsstatus

Ändrade ”Cleared” från ”Avstämd” till ”Bokförd”. Källkoden skiljer transaktionens status cleared, scheduled eller pending från dess avstämningsflagga. ”Reconciled” förblir ”Avstämd”. Även texten om väntande banktransaktioner använder bokföring.

[Källkod för transaktionsstatus](https://github.com/otherworld-dev/Budget/blob/dev/budget/lib/Controller/ApiV1TransactionController.php) och [transaktionsrader](https://github.com/otherworld-dev/Budget/blob/dev/budget/src/modules/transactions/transactionRow.js).

Weblate accepterade posten och återläsning bekräftade den. Msgfmt, l10n-lint, svlang, svengelska, hunspell-sv och terminologibanken användes. Detta var en riktad kontroll.
