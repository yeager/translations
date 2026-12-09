# LMMS — radgranskning 861–910

Radgranskade 50 rader i ordning. Fem identiska strängar i andra vyer granskades samtidigt för att hålla gränssnittet konsekvent: `Attack` (2), `Release` (2) och `Mute output` (1). Sammanlagt ändrades 24 poster: 19 i sekvensen och fem relaterade UI-poster.

De viktigaste ändringarna gäller OpulenZ:s ADSR-faser och KSR/PERC, Organic-oscillatorernas överton/tonhöjds- och fasreglage, samt Peak Controllers tidsetiketter och ljudutgång. Den långa Peak Controller-feltexten stramades upp. Alla ändrade måltexter kontrollerades mot officiella manualer och verktyg.

QA: l10n-lint 0 fel/0 varningar; `msgfmt --check --check-format` godkände ändrings-PO (24 poster) och fullkatalogen (3 048); svlang hittade inga anglicismer eller skrivregelfel; alla 24 ändrade mål fick 10/10 i individuell naturlighetskontroll; platshållarkontrollen fann 0 avvikelser. Hunspell-kandidaterna granskades manuellt. Den tillgängliga TMX:en gav en exakt träff och termbanken jämfördes kontextuellt.

API-inskick och fullständig återläsning dokumenteras i separata kvitton. Transifex granskarflagga har inte försökt sättas igen efter det tidigare dokumenterade 403-behörighetsfelet för samma resurs.
