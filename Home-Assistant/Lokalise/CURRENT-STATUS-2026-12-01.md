# Home Assistant Core – aktuell Lokalise-status

- Senast granskad: 2026-12-01, positioner 38 678–38 797 (batch 0318).
- Nästa position: **38 798**.
- 120/120 rader granskades; alla hade tidigare rapportspår. Källhistorik användes där Lokalise behåller nycklar som tagits bort eller fått delade referenser i aktuell Core.
- 2 ändringar sparades i Lokalise och API-lästes tillbaka; 1 korrekt befintlig översättning markerades verifierad. Slutlig avläsning: 0 tomma, 0 pluralnycklar, 0 platshållarfel och 0 `is_unverified=true`.
- 30 aktuella eller historiska referensanvändningar jämfördes med ägare; två gamla mål synkades med aktuella Cover device-class-ägare (`shade` → `Rullgardin`, `shutter` → `Fönsterlucka`).
- 84 Alexa-ljudalternativ verifierades mot upstream-källan före bytet av ljudlista; de är granskade historiska Lokalise-poster utan motsvarighet i aktuell Core. 14 Template-alias/referenser mappades till nuvarande kanoniska delade mål. 0 olösta källvägar.
- Kanonisk TMX i `swedish-tm`-rot uppdaterades retroaktivt och validerar med 64 480 enheter. Ingen verktygsrelease skapades.
- Kvarstående dokumenterade historiska sökvägar från tidigare block: Datadog (2), Immich (2) och Tuya (1), samtliga utan belagd aktuell runtime-mappning.
- Granskningen fortsätter; Core-omfattningen är inte färdig. Rapport: `2026-12-01-reviewed-core-gap-0318-position-38678-38797/`.
