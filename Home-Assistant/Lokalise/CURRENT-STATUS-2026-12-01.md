# Home Assistant Core – aktuell Lokalise-status

- Senast granskad: 2026-12-01, positioner 38 798–38 917 (batch 0319).
- Nästa position: **38 918**.
- 120/120 rader granskades; alla hade tidigare rapportspår. Samtliga engelska källtexter matchar den äldre Alexa-källan före ljudlistebytet; 0 olösta källvägar.
- 8 ändringar sparades i Lokalise och API-lästes tillbaka. 0 tomma, pluralnycklar, platshållarfel eller `is_unverified=true`.
- Kanonisk TMX i `swedish-tm`-rot uppdaterades retroaktivt och validerar med 64 480 enheter; inga TMX-filer ligger i undermappar. Hunspell-sv fick `pipsignal`; 22 tester passerade, ingen release skapades.
- Kvarstående dokumenterade historiska källvägar från tidigare block: Datadog (2), Immich (2) och Tuya (1), samtliga utan belagd aktuell runtime-mappning.
- Granskningen fortsätter; Core-omfattningen är inte färdig. Rapport: `2026-12-01-reviewed-core-gap-0319-position-38798-38917/`.
