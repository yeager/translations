# Källvägar – batch 0322

Aktuell Core-revision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`. Historisk källa: `aea39133d0e^`; borttagnings-/omläggningsändring: `aea39133d0e`.

- 26 Alexa-ljudkategorier (position 39 158–39 183) och två äldre `sound_variant`-strängar (39 189–39 190) finns inte i aktiv Core-källa.
- Alla 28 engelska strängar matchar exakt `homeassistant/components/alexa_devices/strings.json` före ändringen `aea39133d0e`. De är därmed spårade historiska Lokalise-nycklar, inte olösta saknade Core-strängar.
- Referenser i övriga rader löstes till aktiva ägare och API-kontrollerades. Två redundanta Lokalise-mål för `payload_off`/`payload_on` avvek från ägarna; de synkades och lästes tillbaka. Därefter 12/12 referensmål matchar.
- Olösta källvägar i intervallet: **0**.
