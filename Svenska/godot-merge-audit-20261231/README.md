# Godot – sammanfogningskonflikt i svensk webbplats

PR 1480 uppdaterades med en merge av aktuell master. Versionslänken behåller upstreams cachevärde 4.8 och använder den lokaliserade tillgänglighetstexten.

GitHub bekräftade huvudet 33f227c99d30e0ab47c5825f29f869d5602ec058 och rapporterar att PR:en kan sammanfogas. Status var unstable vid kontrollen. Ingen separat check rapporterades av gh pr checks.

Samtliga 88 svenska värden matchade de engelska nycklarna. Befintliga engelska värden var oförändrade från master. JavaScript-testet för språkval, msgfmt och l10n-lint passerade. Svlang, Hunspell, svensk termbank och svenskt översättningsminne användes som stöd. Fullständig Jekyll-byggning gjordes inte.

En separat kontroll hittade 179 öppna egna PR:er. Andra PR-konflikter och CI-fel behöver bedömas separat. fetch.py i swedish-pr-live-audit-20261231 hämtar aktuell granskningsstatus.
