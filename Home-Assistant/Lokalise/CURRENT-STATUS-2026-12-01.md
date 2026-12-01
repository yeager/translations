# Home Assistant Core – aktuell Lokalise-status

- Senast granskad: 2026-12-01, positioner 38 558–38 677 (batch 0317).
- Nästa position: **38 678**.
- 120/120 rader granskades; 120 hade tidigare rapportspår. 83 direkta källmatchningar, 28 referensnycklar och 8 äldre sökvägsalias.
- 8 ändringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralnycklar, platshållarfel eller `is_unverified=true`.
- 28 referensanvändningar mot 31 live-ägare och 8 mappade äldre nycklar verifierades utan målkonflikt. En historisk Tuya-nyckel följs upp i batchrapporten.
- Två äldre Tankerkoenig-poster i kanonisk TMX korrigerades retroaktivt; TMX validerar med 64 480 enheter och ligger fortsatt direkt i `swedish-tm`-rot. Hunspell-ordlistan uppdaterades och 22 tester passerade; ingen release skapades.
- Kvarstående dokumenterade historiska källvägar: Datadog (2), Immich (2) och Tuya (1), samtliga utan belagd aktuell runtime-mappning.
- Granskningen fortsätter; Core-omfattningen är inte färdig. Rapport: `2026-12-01-reviewed-core-gap-0317-position-38558-38677/`.
