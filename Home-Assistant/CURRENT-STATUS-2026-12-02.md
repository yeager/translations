# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-02. Granskningstäckningen för Core-revision `00db2678f915838201aa13d5d2df879b032e4dbb` är **68 753/68 753 nycklar**, med **0 saknade granskningsspår**. Täckningsaudit: [JSON](Lokalise/2026-12-02-review-coverage-current.json). Samtliga strängar har radgranskats eller verifierats som referensalias mot sin aktuella ägare. Den sista kön, batch 0364, omfattade de sista 29 nycklarna.

## Sista granskade batchar

- [0364 – sista 29](Lokalise/2026-12-02-reviewed-core-uncovered-0364-final-29/report.md): 14 direkta strängar, 15 referensalias/10 ägare; fem rättelser sparades och lästes tillbaka.
- [0363](Lokalise/2026-12-02-reviewed-core-uncovered-0363-next-120/report.md): 120/120; åtta ändringar sparades och lästes tillbaka.
- [0362](Lokalise/2026-12-02-reviewed-core-uncovered-0362-next-120/report.md): 120/120; 15 ändringar sparades och lästes tillbaka.
- [0361](Lokalise/2026-12-02-reviewed-core-uncovered-0361-next-120/report.md): 120/120, inklusive retroaktiv synkning.

## Kvarstående behörighetshinder

Tre granskade Lokalise-översättningar står kvar som `Unverified`: MQTT `message_expiry_interval::description`, Velbus `set_memo_text_failed` och `sync_clock_failed`. API:t tillåter textuppdateringar men nekar statusändringar med `403 No permission to update translation status`. Innehållet är granskat; flaggorna kunde inte rensas med denna token. Ingen annan Core-nyckel saknar granskningsspår.

## TMX och verktyg

Den kanoniska Home Assistant Core-TMX:en i roten av `yeager/swedish-tm` och kopian under `Home-Assistant` i `yeager/translations` är identiska. Format- och innehållsvalidering passerade: 67 571 enheter, SHA-256 `907e2f5eeb49369b5570a249536daeeb983bab1762750a94efe0b9bbe9c6b7bb`. En lokalt föreslagen, ännu osparad Lametric-enhet redovisas separat av validatorn och räknas inte som Lokalise-sparad.

Hunspell-sv uppdaterades med `låskrok` och verifierade böjningar. svlang gav 10/10 naturlighet och inga skrivregelfel i sista batchen. Ingen release gjordes.
