# OpenClaw – svensk lokalisering efter ombasering

PR 199519 och 199526 ombaserades till a17cdcb734bae225733d59c95eb81e44c12207cd. De tidigare granskade svenska värdena överfördes till aktuella källor. 152 UI-segment och sex inbyggda katalogvärden ändrades. Inga andra språk ändrades i de inbyggda katalogerna.

ledger.json redovisar värden före och efter. publication.json innehåller publicerade commit- och blob-ID:n. Fullständiga kataloger finns i respektive PR. De lokala arbetsfilerna finns kvar separat.

Msgfmt, l10n-lint, svlang, skrivregler, svengelska, Hunspell, svenska översättningsminnen och FOSS-termbanken kördes. L10n-lint gav noll fel och varningar. PR-huvudena verifierades efter uppdateringen. GitHub rapporterade sammanfogningsbara grenar med blockerad sammanfogning. Fullständig CI och godkännande är ännu inte verifierade.
