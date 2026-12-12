# Stellarium: svensk granskning — 2026-12-12

## Omfattning och status

Den aktuella Transifex-snapshoten innehåller 48 390 översatta rader: 22 575 markerade som granskade och 25 815 ogranskade. Alla 11 790 rader i den valda omfattningen är granskade. Kopior av de tio PO-resurserna finns i `full-scope-qa/`.

Sky Cultures, Sky-culture descriptions och Planetary Features är uttryckligen undantagna. De har 3 349, 1 394 respektive 21 072 ogranskade rader. De resurserna lästes eller ändrades inte i denna genomgång.

## Granskningar och ändringar

Batch 030 verifierade 88 svenska stjärnbildsnamn och 88 genitivformer mot källan; texten ändrades inte. Batch 031–037 rättade 109 strängar i den tillåtna omfattningen. Varje ändring kontrollerades mot aktuell Transifex-rad, skickades via API, markerades granskad och lästes tillbaka. API-bevis finns i `full-scope-qa/proposal-batch-*-api-readback.json`.

Arbetet rättade bland annat felaktig HTML, stavfel, osvenska formuleringar, fel i tekniska beskrivningar, saknade snabbtangenter och inkonsekvent terminologi. `plugin`/`plug-in` standardiserades till `insticksprogram`. Referenstitlar inne i `<em>` behölls på originalspråket.

## Kvalitetskontroller

- `msgfmt --check --check-format`: godkänd för alla 17 PO-filer (10 kompletta resursfiler och 7 ändringsfiler).
- `l10n-lint`: 10 kompletta PO-filer, 11 790 poster, 1 fel och 55 varningar. Det enda felet orsakas av felaktig HTML i den engelska källan för meteorbeskrivningen; svenska använder korrekt `</dd>`.
- `svlang`: 2 träffar för stjärnnamnen `Meshir` och `Merga`, samt 4 skrivregelträffar för IP-exemplet `aaa.bbb.ccc.ddd` och kodidentifieraren `deleteAllLabels`.
- Konsistenskontroll mellan Stellariums webbtext och programtext: inga avvikelser.
- Hunspell okända ord granskades i varje ändringsbatch; kvarvarande träffar är främst namn, referenstitlar, produktnamn och format-/kodtoken.

Se `full-scope-qa/known-lint-exceptions.md` för källbelagda undantag och falska positiva resultat. De fullständiga ändringsfilerna finns i PO- och TMX-format.

Inga issues, pull requests eller rapporter skickades till Stellarium.
