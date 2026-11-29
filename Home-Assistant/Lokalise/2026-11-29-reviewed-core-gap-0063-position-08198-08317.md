# Home Assistant Core – granskning batch 63

Granskade Lokalise-positioner **8198–8317** (120 rader).

- 96 direkta källmatchningar, 21 live-referenser och tre föråldrade ljusnycklar. 21/21 referenser verifierades live. Tomma mål 0; platshållaravvikelser 0. Fyra nycklar hade tidigare fullständig granskning.
- De tre gamla mired-nycklarna är borttagna ur aktuell Core-källa och ersatta med aktiva Kelvin-fält (`color_temp_kelvin`, `max_color_temp_kelvin`, `min_color_temp_kelvin`). Källorna och svenska texter kontrollerades mot aktuella ersättningsnycklar; de äldre texterna mappas inte som direkta alias eftersom enheterna skiljer sig. De bevaras enbart i historikunderlaget.
- Inga Lokalise-värden ändrades. `svlang` utan skrivregelfel eller anglicismer; Hunspell-flaggarna (förkortningar och de tre historiska `mireds`) kontrollerades manuellt. Inga källkodsfel hittades i dessa rader.

Nästa Lokalise-position: **8318**.
