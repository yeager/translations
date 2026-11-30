# Home Assistant Core, batch 134: position 16598–16717

## Omfattning och kontroll

120 Lokalise-poster granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 41 direkta källmatchningar, 75 aliasreferenser och 4 historiskt rapporterade nycklar utan aktiv källväg. Samtliga 75 aliasvärden jämfördes med sina ägare. 20 översättningar ändrades och API-lästes tillbaka. Tomma 0, pluralposter 0, platshållarmismatch 0. `svlang skrivregler` utan fynd; Hunspell 20/20 tester.

## Ändringar sparade i Lokalise

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::horizontalswing::state::fixedcenter`
- Engelska: Fixed center
- Före: Fast centrum
- Efter: Fast i mitten
- Kommentar: Luftklaffens fasta läge beskrivs som position i mitten, inte som ett fast centrum.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::horizontalswing::state::fixedcenterleft`
- Engelska: Fixed center left
- Före: Fast centrum vänster
- Efter: Fast till vänster om mitten
- Kommentar: Rättar ordställningen och anger luftklaffens position.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::horizontalswing::state::fixedcenterright`
- Engelska: Fixed center right
- Före: Fast centrum höger
- Efter: Fast till höger om mitten
- Kommentar: Rättar ordställningen och anger luftklaffens position.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::horizontalswing::state::fixedleft`
- Engelska: Fixed left
- Före: Fast vänster
- Efter: Fast till vänster
- Kommentar: Rättar ordställningen för luftklaffens fasta vänsterläge.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::horizontalswing::state::fixedleftright`
- Engelska: Fixed left right
- Före: Fast vänster höger
- Efter: Fast mellan vänster och höger
- Kommentar: Gör värdet begripligt som ett fast läge mellan vänster och höger.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::horizontalswing::state::fixedright`
- Engelska: Fixed right
- Före: Fast höger
- Efter: Fast till höger
- Kommentar: Rättar ordställningen för luftklaffens fasta högerläge.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::horizontalswing::state::rangecenter`
- Engelska: Range center
- Före: Räckvidd centrum
- Efter: Svängområde centrerat
- Kommentar: Range center anger ett centrerat oscillationsområde, inte räckviddens centrum.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::horizontalswing::state::rangefull`
- Engelska: Range full
- Före: Räckvidd hela
- Efter: Hela svängområdet
- Kommentar: Range full avser hela svängområdet.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::swing::state::fixedbottom`
- Engelska: Fixed bottom
- Före: Fast botten
- Efter: Fast längst ned
- Kommentar: Rättar den ordagranna positionstexten.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::swing::state::fixedmiddle`
- Engelska: Fixed middle
- Före: Fast mitten
- Efter: Fast i mitten
- Kommentar: Rättar den ordagranna positionstexten.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::swing::state::fixedmiddlebottom`
- Engelska: Fixed middle bottom
- Före: Fast mitten botten
- Efter: Fast mellan mitten och nederläget
- Kommentar: Gör luftklaffens fasta position tydlig.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::swing::state::fixedmiddletop`
- Engelska: Fixed middle top
- Före: Fast mitten topp
- Efter: Fast mellan mitten och överläget
- Kommentar: Gör luftklaffens fasta position tydlig.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::swing::state::fixedtop`
- Engelska: Fixed top
- Före: Fast topp
- Efter: Fast längst upp
- Kommentar: Rättar den ordagranna positionstexten.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::swing::state::rangebottom`
- Engelska: Range bottom
- Före: Räckvidd botten
- Efter: Nedre delen av svängområdet
- Kommentar: Range bottom anger den nedre delen av luftklaffens svängområde.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::swing::state::rangefull`
- Engelska: Range full
- Före: Räckvidd hela
- Efter: Hela svängområdet
- Kommentar: Range full avser hela svängområdet.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::swing::state::rangemiddle`
- Engelska: Range middle
- Före: Räckvidd mitten
- Efter: Mitten av svängområdet
- Kommentar: Range middle anger området kring mitten av luftklaffens rörelse.

### `component::sensibo::entity::sensor::climate_react_low::state_attributes::swing::state::rangetop`
- Engelska: Range top
- Före: Räckvidd topp
- Efter: Övre delen av svängområdet
- Kommentar: Range top anger den övre delen av luftklaffens svängområde.

### `component::frontend::services::set_theme::description`
- Engelska: Sets the theme Home Assistant uses. Can be overridden by a user.
- Före: Ställer in standardtema som Home Assistant använder. Kan åsidosättas av en användare.
- Efter: Ställer in det tema som Home Assistant använder. En användare kan åsidosätta det.
- Kommentar: Tar bort den tillagda betydelsen standardtema och rättar den engelska satsens betydelse.

### `component::asuswrt::entity::sensor::24ghz_temperature::name`
- Engelska: 2.4GHz temperature
- Före: 2,4GHz-temperatur
- Efter: 2,4 GHz-temperatur
- Kommentar: Sätter ut mellanslag mellan tal och enhet/frekvensband.

### `component::asuswrt::entity::sensor::5ghz_temperature::name`
- Engelska: 5GHz temperature
- Före: 5GHz-temperatur
- Efter: 5 GHz-temperatur
- Kommentar: Sätter ut mellanslag mellan tal och enhet/frekvensband.

## Oförändrat och uppföljning

Övriga källmatchande rader granskades och behölls. Samtliga 75 alias matchar sina ägare; de 4 posterna utan aktiv källväg var tidigare rapporterade och listas i `*-source-absent.json`. Ägarändringar för Sensibo slår igenom på motsvarande hög-/lågklimatreferenser.
