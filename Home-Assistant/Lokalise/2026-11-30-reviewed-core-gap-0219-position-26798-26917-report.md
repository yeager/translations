# Home Assistant Core – granskning av Lokalise-batch 0219

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Lokalise:** projekt `130246255a974bd3b5e8a1.51616605`  
**Köpositioner:** råindexpositioner 26 798–26 917.

## Omfattning och kontroller

- 120 poster granskades. 89 direkta källsträngar, 20 referensalias och 11 tidigare dokumenterade poster utan aktuell källväg.
- 12 poster hade tidigare granskningsspår. De 11 historiska källfrånvarande posterna behålls utanför verifierad TM; den aktiva Tedee-strängen granskades på nytt.
- Alla 20 alias jämfördes live med sina 17 unika ägare; engelska källor och svenska mål matchade.
- En rättelse sparades i Lokalise och API-lästes tillbaka. Tre mål är helt tomma, men motsvarande beskrivningar saknas i aktuell Core `sensor/strings.json`; de rapporteras för käll-/Lokalise-uppföljning utan påhittad översättning.
- Pluralformer: 0. Platshållaravvikelser i direkta aktuella poster: 0.

## Rättelse sparad och API-läst tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::tedee::exceptions::open_failed::message` | Det gick inte att låsa upp dörren. Lås `{lock_id}` | Det gick inte att öppna dörrspärren. Lås `{lock_id}` | Tedee-källkoden anger att `open` drar upp dörrens spärr via pullspring. Skiljer detta fel från `unlock` och bevarar lås-ID:t. |

## Uppföljning

Tomma mål utan aktuell källtext:

- `component::sensor::issues::units_changed::description`
- `component::sensor::issues::unsupported_state_class::description`
- `component::sensor::issues::state_class_removed::description`

Källfrånvarande historiska poster finns i review-underlaget med fullständig nyckel och tidigare svensk text; de ska kontrolleras mot källans historik innan de återförs i TM.

## TM och underlag

Kanonisk HA-TMX kontrollerades efter uppdateringsförsök: validerad med 60 860 poster. Manifestet innehöll 115 aktiva käll-/referensposter; befintlig Tedee EN/SV-post var redan identisk, så innehålls-SHA-256 är oförändrad: `808653abc71fb729234b561a564c051c688124e144d29535385adeb3a1b9f97e`.

Se motsvarande `review.json` för alla 120 fullständiga nycklar, tidigare och live text, beslut, referenser och uppföljningar; `readback.json` för API-kvittot; `references.json` för aliaskontroller och `tmx-manifest.json` för TM-källspårning.

## Fortsättning

Nästa råindexposition: **26 918**. Detta är en arbetsmarkör, inte ett antal ogranskade nycklar. Kvar-räkning hålls indragen tills hela listan har stämts av med fullständiga nycklar mot äldre rapporter.
