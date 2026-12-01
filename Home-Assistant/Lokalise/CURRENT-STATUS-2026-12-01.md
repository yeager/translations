# Home Assistant Core – aktuell Lokalise-status

- Senast granskad: 2026-12-01, positioner 38 918–39 037 (batch 0320).
- Nästa position: **39 038**.
- 120/120 rader granskades; alla hade tidigare rapportspår. Varje historisk källtext matchar exakt; inga källvägar förblir olösta.
- 7 ändringar sparades i Lokalise och API-lästes tillbaka. 0 tomma, pluralnycklar, platshållarfel eller `is_unverified=true`.
- Kanonisk TMX i `swedish-tm`-rot uppdaterades retroaktivt och validerar med 64 480 enheter; inga TMX-filer ligger i undermappar. Hunspell-sv kompletterades med `pipsignaler` och `studsljud`; 22 tester passerade, ingen release skapades.
- Kvarstående dokumenterade historiska källvägar från tidigare block: Datadog (2), Immich (2) och Tuya (1), samtliga utan belagd aktuell runtime-mappning.
- Granskningen fortsätter; Core-omfattningen är inte färdig. Rapport: `2026-12-01-reviewed-core-gap-0320-position-38918-39037/`.
