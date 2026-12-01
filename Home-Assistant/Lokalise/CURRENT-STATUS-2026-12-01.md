# Home Assistant Core – aktuell Lokalise-status

- Senast granskad: 2026-12-01, positioner 38 438–38 557 (batch 0316).
- Nästa position: **38 558**.
- 120/120 poster radgranskade; 120 hade tidigare rapportspår. 79 direkta källträffar, 28 referensnycklar och 11 äldre sökvägar mappades till aktuell Core-källa.
- 3 ändringar sparades i Lokalise och API-lästes tillbaka. 0 tomma mål, pluralnycklar, platshållarfel eller `is_unverified=true`.
- 28 referensanvändningar jämfördes mot 36 live-ägare; 0 målkonflikter. Två historiska Immich-undantagsnycklar saknar aktuell källa och runtime-användning; se uppföljningsrapporten.
- Kanonisk TMX ligger i `swedish-tm`-rot och validerar med 64 480 enheter. En äldre Tankerkoenig-post i minnet korrigerades retroaktivt; alla 23 TMX-filer ligger direkt i roten, inga i undermappar.
- TMX-validatorns felaktiga statusalias har korrigerats; minnet validerar nu med 64 480 poster.
- Granskningen fortsätter; Core-omfattningen är inte färdig. Rapport: `2026-12-01-reviewed-core-gap-0316-position-38438-38557/`.
