# Källvägar och uppföljningar

- Fyra legacy selector-nycklar för `Measurement angle` mappades till aktuell gemensam `sensor.entity_component` state-class-källa. Den redan dokumenterade termrättelsen från ”Vinkelmätvärde” till ”Vinkel” skrevs retroaktivt även över ägarsträngen och alla fyra integrationstexterna.
- Telegram Bot använder numera `sections::additional_settings` för proxyfält. Fem gamla källvägar mappades till aktuella värden. De två beskrivningarna använder nu `{socks_url}` och Lokalise-läsningen bekräftade samma mål som den aktuella ägaröversättningen.
- 60 referensanvändningar kontrollerades mot 16 live-ägare; 0 källtext- eller målkonflikter.
- Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`.
