# Home Assistant Core – aktuell Lokalise-status

- Senast granskad: 2026-12-01, positioner 37 718–37 837 (batch 0310).
- Nästa position: **37 838**.
- 120/120 poster radgranskade; 120 hade tidigare rapportspår. 70 direkta källträffar, 28 referensanvändningar och 15 äldre sökvägar mappades till aktuella Core-strängar.
- 16 rättelser sparades i Lokalise och API-lästes tillbaka. 0 tomma mål, pluralnycklar, platshållarfel eller `is_unverified=true`; 7 poster har källuppföljning, varav fem Alexa-strängar saknas i aktuell strings.json trots att koden refererar till dem.
- 28 referensanvändningar och 15 äldre sökvägar jämfördes mot 37 live-ägare; 0 konflikter efter synkronisering av firmwarereferenserna och Telegram-aliasen.
- Kanonisk TMX ligger i `swedish-tm`-rot och validerar med 64 480 enheter; alla 23 TMX-filer ligger direkt i roten, inga i undermappar.
- Källkodsfynd med fem saknade Alexa-strängar är detaljerade i batchrapportens `source-code-followups.md`. Granskningen fortsätter; Core-omfattningen är inte färdig. Rapport: `2026-12-01-reviewed-core-gap-0310-position-37718-37837/`.
