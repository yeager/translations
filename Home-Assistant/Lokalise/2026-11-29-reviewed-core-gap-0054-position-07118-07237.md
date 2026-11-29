# Home Assistant Core – granskning batch 54

Granskade Lokalise-positioner **7118–7237** (120 rader).

- 45 direkta källmatchningar, 37 live-referenser och 38 historiska källvägar.
- Alla 37 referenser jämfördes med liveägare; tomma mål 0; platshållaravvikelser 0.
- 19 ändringar sparades och API-återlästes. KNX-nyckelfilsfel, routningstermer och SwitchBot-krypteringsnyckelbeskrivning synkades retroaktivt med aktiva ägare där texten matchar.
- Historiska HomeWizard, PurpleAir, SwitchBot och KNX-poster utan motsvarande aktuell källa behålls som historik, inte aktuella luckor.
- `svlang`: inga skrivregelfel eller anglicismer. Hunspell flaggar namn, filnamn och enhetsprotokoll.

## Källkodsfel rapporterade

- [Home Assistant Core #195319](https://github.com/home-assistant/core/issues/195319): AirVisual Pro migrationstexten använder felaktiga orden “as opposed to be included”.
- [Home Assistant Core #195320](https://github.com/home-assistant/core/issues/195320): SwitchBot-beskrivningen saknar artikel före “encryption key” och fogar ihop två huvudsatser med kommatecken.

Nästa Lokalise-position: **7238**.
