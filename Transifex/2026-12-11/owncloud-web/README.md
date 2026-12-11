# ownCloud Infinite Scale – svensk l10n

Datum: 2026-12-11  
Transifex-projekt: `o:owncloud-org:p:owncloud-web`

## Resultat

Granskade och kompletterade samtliga 90 tomma översättningsposter i 4 resurser: `web-runtime`, `web-files`, `web-pkg` och `web-extensions-space-report`. De 13 pluralposterna omfattar tillsammans 26 singular- och pluralformer; totalt granskades 103 käll-/målformspar.

Alla 90 poster skickades till Transifex och lästes tillbaka från API:t. Nycklar, pluralformer och översättningstexter stämde exakt. En fullständig API-statistik efter ändringarna visar 2 371 av 2 371 strängar översatta, 0 tomma och 0 markerade som granskade. Kontot saknar granskarroll i detta projekt.

## Terminologi och återanvändning

- Använde `Inte tillräckligt med utrymme` och `Skriv ut` enligt exakta TMX-träffar. `Checking`, `Project`, `Reason`, `Used` och `Report saved` jämfördes också med TMX och återanvändes där kontexten stämde.
- `vault` översätts som `valv`, `share` som `delning`, `personal space` som `personligt utrymme` och `project space` som `projektutrymme`.
- Behöll placeholders och escaped `&quot;`-markeringar i webbsträngar. Båda formerna i pluralposter granskades separat.

## QA

- Plats­hållarjämförelse: 0 avvikelser i 103 former.
- `msgfmt --check`: godkänd.
- `l10n-lint --terminology`: inga problem.
- `svlang svengelska`: inga träffar.
- `svlang skrivregler`: inga skrivregelfel.
- Hunspell flaggade placeholders och vissa produktiva sammansättningar; inga ord lades till i ordlistan utan separat verifiering.
- TMX validerad som XML; 90 unika Transifex-ID:n i batchfilen och 49 647 unika ID:n i masterfilen.

## Filer

`live-rows.json`, `resources.json`, `stats.json`, `stats-after.json`, `proposal.json`, `review.sv.po`, `readback.json`, QA-resultat, `apply.py` och `owncloud-infinite-scale-sv-reviewed-20261211.tmx` sparar arbets- och verifieringsunderlaget.
