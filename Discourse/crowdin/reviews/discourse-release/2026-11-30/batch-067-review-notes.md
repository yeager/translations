# Discourse Core `release` — batch 067

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Källtexter, sammanhang och befintliga svenska översättningar uppdaterades från API:t före batchen. Samtliga 23 kandidater var fortfarande oöversatta och källtexten oförändrad.

## Resultat

- 23 svenska förslag skickades in och lästes tillbaka med exakt måltext.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release` gick från 13 153 till 13 176 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 78 586 → 78 755 av 145 569. Översättningsgrad: 54 %. QA: 594 → 596 misslyckade kontroller.

## Terminologi och kvalitet

Live-kontroller i Crowdin bekräftade `Unseen` → `Osedda`, `You have no unseen topics` → `Du har inga osedda ämnen` samt `topics you have bookmarked` → `Ämnen du har bokmärkt`. Därför används `osedda ämnen` och `bokmärktes` konsekvent. `swedish-tm` gav inga exakta källträffar; inget automatiskt TM-förslag användes.

`msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell samt egna kontroller av `YYYY-MM-DD` och upprepade bokstäver passerade. Crowdin QA flaggade två oförändrade formatmasker `YYYY-MM-DD`; de beskriver godtagbart indataformat och behölls exakt. Efterkontrollen flaggade även 23 identiska målfraser i andra strängar; de granskades mot respektive sammanhang och lämnades som förslag utan godkännande.

## Underlag

Aktuella källor/översättningar, granskad PO/POT, diff, TM- och termkontroller, QA-resultat, verktygsresultat, API-kvitton och status efter batchen finns i samma katalog. Progressen finns också i `original/batches/discourse-release-current-20261130/`.
