# Shadow PR 1825 – efterkontroll

[PR 1825](https://github.com/shadow-maint/shadow/pull/1825) godkändes och slogs samman 29 december 2026. Merge-commit `dc543062813bb2946fbb9184bbaf8963544785a6`.

De två ändrade användningsmeddelandena har rätt UID/GID och rätt upprepning av ANTAL. Ingen ytterligare ändring av PR:en gjordes. `msgfmt --check --check-format` godkände hela den svenska filen. Alla rapporterade PR-kontroller passerade.

Den riktade kontrollen med l10n-lint hittade en extra radbrytning i vardera översättningen. Den fanns redan före PR:en och ger en extra tom rad i utskriften. svlang och hunspell markerade tekniska identifierare. Terminologibanken och 15 installerade översättningsminnen gav inga exakta relevanta träffar för hela meddelandena. Kontroll av källkoden bekräftade argumentordningen.
