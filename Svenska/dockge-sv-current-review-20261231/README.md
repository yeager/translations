# Dockge – svensk komplettering

Vid kontroll av master saknades 20 av 150 svenska nycklar. sv-SE.json innehåller hela katalogen med kompletteringarna. Befintliga översättningar har behållits. Ändringarna listas i changes.json.

Källkoden för Security.vue och Console.vue kontrollerades för namngivna interpoleringar. De nya värdenas platshållare matchar engelskan. Två befintliga säkerhetstexter använder redan lokal HTML i stället för namngivna platshållare. Dessa ändrades inte.

Msgfmt, l10n-lint, svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes. Vue-gränssnittet kördes inte.

Weblates API svarade HTTP 401 för komponenten. Ingen uppladdning eller GitHub-PR gjordes. Hela JSON-filen är förberedd för projektets Weblate-flöde.
