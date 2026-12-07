# Retroaktiv termkorrigering – Electrolux AirFry chips

Datum: 2026-11-28  
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`  
Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`

| Fullständig nyckel | Engelska i HA-källan | Tidigare svenska | Sparad svenska | Kommentar |
|---|---|---|---|---|
| `component::electrolux::entity::select::oven_program::state::chips` | `Hamburgers` | Hamburgare | **Pommes frites** | Core mappar apparaten `CHIPS_AIRFRY` till nyckeln `chips`. Den engelska översättningssträngen är inkonsekvent med källidentifieraren. Electrolux svenska AirFry-manualer anger pommes frites som typiskt AirFry-livsmedel; därför översätts den avsedda funktionen i stället för den felaktiga engelska etiketten. |
| `component::electrolux::entity::select::bottomoven_oven_program::state::chips` | `Hamburgers` (referens) | Hamburgare | **Pommes frites** | Ägarsträngen pekar på det kanoniska `chips`-målet; synkad via Lokalise-referensen. |
| `component::electrolux::entity::select::upperoven_oven_program::state::chips` | `Hamburgers` (referens) | Hamburgare | **Pommes frites** | Ägarsträngen pekar på det kanoniska `chips`-målet; synkad via Lokalise-referensen. |

Ändringen sparades till det kanoniska Lokalise-målet (`key_id` 987767451, `translation_id` 10458872568) och API-lästes tillbaka som `Pommes frites`. De två referensägarna använder samma mål. Samtliga tre poster synkas till Home Assistant-TM med Lokalise-identitet och spårning.

## Källor

- Home Assistant Core `homeassistant/components/electrolux/select.py`: `CHIPS_AIRFRY` mappas till `chips`.
- Home Assistant Core `homeassistant/components/electrolux/strings.json`: källsträngen för `chips` är `Hamburgers` (källavvikelse).
- [Electrolux svensk bruksanvisning – AirFry och pommes frites](https://api.electrolux-medialibrary.com/asset/045afd8f-7402-4ff0-927b-6fdedfcfb858/E4RM3Q/250705AXQ4/PDF/250705AXQ4.pdf).
