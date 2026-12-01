# Radrapport – Home Assistant Core, batch 0301

Positionsintervall 36 638–36 757; 120/120 rader granskade. Källrevision `45570187c1096169efe67aad1dcf0890aef6f935`.

## 36638 — `component::zha::entity::select::external_switch_type::name`

- Källtext (EN): External switch type
- Befintlig text (SV): Extern brytartyp
- Slutlig text (SV): Typ av extern brytare
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Mer idiomatisk svensk ordföljd för inställningsnamnet.

## 36639 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::data::state_off`

- Källtext (EN): State "off"
- Befintlig text (SV): Tillstånd "av"
- Slutlig text (SV): Tillstånd ”av”
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder svenska citattecken runt tillståndsvärdet.

## 36640 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::data::state_on`

- Källtext (EN): State "on"
- Befintlig text (SV): Tillstånd "på"
- Slutlig text (SV): Tillstånd ”på”
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder svenska citattecken runt tillståndsvärdet.

## 36641 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::data_description::state_off`

- Källtext (EN): The incoming payload that represents the "off" state. Use only when the value that represents "off" state in the state topic is different from value that should be sent to the command topic to turn the device off.
- Befintlig text (SV): Den inkommande nyttolasten som representerar tillståndet ”av”. Används endast när värdet för ”av” i topic för tillstånd skiljer sig från värdet som ska skickas till topic för kommandon för att stänga av enheten.
- Slutlig text (SV): Den inkommande nyttolasten som representerar tillståndet ”av”. Används endast när värdet för ”av” på tillståndsämnet skiljer sig från värdet som ska skickas till kommandoämnet för att stänga av enheten.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot etablerad svensk MQTT-term och gör skillnaden mellan inkommande tillståndsämne och utgående kommandoämne tydlig.

## 36642 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::data_description::state_on`

- Källtext (EN): The incoming payload that represents the "on" state. Use only when the value that represents "on" state in the state topic is different from value that should be sent to the command topic to turn the device on.
- Befintlig text (SV): Den inkommande nyttolasten som representerar tillståndet ”på”. Används endast när värdet för ”på” i topic för tillstånd skiljer sig från värdet som ska skickas till topic för kommandon för att slå på enheten.
- Slutlig text (SV): Den inkommande nyttolasten som representerar tillståndet ”på”. Används endast när värdet för ”på” på tillståndsämnet skiljer sig från värdet som ska skickas till kommandoämnet för att slå på enheten.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot etablerad svensk MQTT-term och gör skillnaden mellan inkommande tillståndsämne och utgående kommandoämne tydlig.

## 36643 — `component::homee::entity::event::up_down_remote::name`

- Källtext (EN): Up/down remote
- Befintlig text (SV): Fjärrkontroll för upp och ner
- Slutlig text (SV): Fjärrkontroll för upp och ner
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36644 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::a_button`

- Källtext (EN): A button
- Befintlig text (SV): A-knapp
- Slutlig text (SV): A-knapp
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36645 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::b_button`

- Källtext (EN): B button
- Befintlig text (SV): B-knapp
- Slutlig text (SV): B-knapp
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36646 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::c_button`

- Källtext (EN): C button
- Befintlig text (SV): C-knapp
- Slutlig text (SV): C-knapp
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36647 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::down`

- Källtext (EN): Down
- Befintlig text (SV): Ner
- Slutlig text (SV): Ned
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder den etablerade riktningstermen Upp/Ned konsekvent för fjärrkontrollens händelser.

## 36648 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::down_long`

- Källtext (EN): Down (long press)
- Befintlig text (SV): Ner (långt tryck)
- Slutlig text (SV): Ned (långt tryck)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Följer samma Upp/Ned-par och Home Assistant-termen långt tryck.

## 36649 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::release`

- Källtext (EN): Released
- Befintlig text (SV): Släppt
- Slutlig text (SV): Släppt
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::homee::entity::event::button_state::state_attributes::event_type::state::released`

## 36650 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::stop`

- Källtext (EN): Stop
- Befintlig text (SV): Stopp
- Slutlig text (SV): Stopp
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36651 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::stop_long`

- Källtext (EN): Stop (long press)
- Befintlig text (SV): Stopp (långt tryck)
- Slutlig text (SV): Stopp (långt tryck)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36652 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::up`

- Källtext (EN): Up
- Befintlig text (SV): Upp
- Slutlig text (SV): Upp
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36653 — `component::homee::entity::event::up_down_remote::state_attributes::event_type::state::up_long`

- Källtext (EN): Up (long press)
- Befintlig text (SV): Upp (långt tryck)
- Slutlig text (SV): Upp (långt tryck)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36654 — `component::miele::entity::sensor::program_id::state::almond_macaroons_1_tray`

- Källtext (EN): Almond macaroons (1 tray)
- Befintlig text (SV): Mandelmakroner (1 plåt)
- Slutlig text (SV): Mandelmakroner (1 plåt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36655 — `component::miele::entity::sensor::program_id::state::almond_macaroons_2_trays`

- Källtext (EN): Almond macaroons (2 trays)
- Befintlig text (SV): Mandelmakroner (2 plåtar)
- Slutlig text (SV): Mandelmakroner (2 plåtar)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36656 — `component::miele::entity::sensor::program_id::state::apple_pie`

- Källtext (EN): Apple pie
- Befintlig text (SV): Äppelpaj
- Slutlig text (SV): Äppelpaj
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36657 — `component::miele::entity::sensor::program_id::state::apple_sponge`

- Källtext (EN): Apple sponge
- Befintlig text (SV): Äppelkaka
- Slutlig text (SV): Äppelkaka
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36658 — `component::miele::entity::sensor::program_id::state::baguettes`

- Källtext (EN): Baguettes
- Befintlig text (SV): Baguetter
- Slutlig text (SV): Baguetter
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36659 — `component::miele::entity::sensor::program_id::state::beef_fillet_low_temperature_cooking`

- Källtext (EN): Beef fillet (low temperature cooking)
- Befintlig text (SV): Oxfilé (tillagning på låg temperatur)
- Slutlig text (SV): Oxfilé (tillagning på låg temperatur)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36660 — `component::miele::entity::sensor::program_id::state::beef_fillet_roast`

- Källtext (EN): Beef fillet (roast)
- Befintlig text (SV): Oxfilé (stekt)
- Slutlig text (SV): Oxfilé (stekt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36661 — `component::miele::entity::sensor::program_id::state::beef_hash`

- Källtext (EN): Beef hash
- Befintlig text (SV): Pytt i panna
- Slutlig text (SV): Pytt i panna
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36662 — `component::miele::entity::sensor::program_id::state::beef_wellington`

- Källtext (EN): Beef Wellington
- Befintlig text (SV): Biff Wellington
- Slutlig text (SV): Biff Wellington
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36663 — `component::miele::entity::sensor::program_id::state::belgian_sponge_cake`

- Källtext (EN): Belgian sponge cake
- Befintlig text (SV): Belgisk sockerkaka
- Slutlig text (SV): Belgisk sockerkaka
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36664 — `component::miele::entity::sensor::program_id::state::biscuits_short_crust_pastry_1_tray`

- Källtext (EN): Biscuits, short crust pastry (1 tray)
- Befintlig text (SV): Mördegskakor (1 plåt)
- Slutlig text (SV): Mördegskakor (1 plåt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36665 — `component::miele::entity::sensor::program_id::state::biscuits_short_crust_pastry_2_trays`

- Källtext (EN): Biscuits, short crust pastry (2 trays)
- Befintlig text (SV): Mördegskakor (2 plåtar)
- Slutlig text (SV): Mördegskakor (2 plåtar)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36666 — `component::miele::entity::sensor::program_id::state::blueberry_muffins`

- Källtext (EN): Blueberry muffins
- Befintlig text (SV): Blåbärsmuffins
- Slutlig text (SV): Blåbärsmuffins
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36667 — `component::miele::entity::sensor::program_id::state::braised_beef`

- Källtext (EN): Braised beef
- Befintlig text (SV): Bräserat nötkött
- Slutlig text (SV): Bräserat nötkött
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36668 — `component::miele::entity::sensor::program_id::state::braised_veal`

- Källtext (EN): Braised veal
- Befintlig text (SV): Bräserad kalv
- Slutlig text (SV): Bräserad kalv
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36669 — `component::miele::entity::sensor::program_id::state::butter_cake`

- Källtext (EN): Butter cake
- Befintlig text (SV): Smörkaka
- Slutlig text (SV): Smörkaka
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36670 — `component::miele::entity::sensor::program_id::state::cheese_souffle`

- Källtext (EN): Cheese souffle
- Befintlig text (SV): Ostsufflé
- Slutlig text (SV): Ostsufflé
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36671 — `component::miele::entity::sensor::program_id::state::chicken_thighs`

- Källtext (EN): Chicken thighs
- Befintlig text (SV): Kycklinglår
- Slutlig text (SV): Kycklinglår
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36672 — `component::miele::entity::sensor::program_id::state::chicken_whole`

- Källtext (EN): Chicken
- Befintlig text (SV): Kyckling
- Slutlig text (SV): Kyckling
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36673 — `component::miele::entity::sensor::program_id::state::chocolate_hazlenut_cake_one_large`

- Källtext (EN): Chocolate hazelnut cake (one large)
- Befintlig text (SV): Choklad- och hasselnötskaka (en stor)
- Slutlig text (SV): Stor chokladkaka med hasselnötter
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Flyttar storleksangivelsen till en naturligare svensk ordföljd; stavar hasselnöt korrekt trots stavfelet i källtexten.
- Källnot: engelskan stavar hazelnut som “hazlenut”; översättningen använder korrekt svensk stavning.

## 36674 — `component::miele::entity::sensor::program_id::state::chocolate_hazlenut_cake_several_small`

- Källtext (EN): Chocolate hazelnut cake (several small)
- Befintlig text (SV): Choklad- och hasselnötskakor (flera små)
- Slutlig text (SV): Flera små chokladkakor med hasselnötter
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Flyttar storleksangivelsen till en naturligare svensk ordföljd; stavar hasselnöt korrekt trots stavfelet i källtexten.
- Källnot: engelskan stavar hazelnut som “hazlenut”; översättningen använder korrekt svensk stavning.

## 36675 — `component::miele::entity::sensor::program_id::state::choux_buns`

- Källtext (EN): Choux buns
- Befintlig text (SV): Chouxbullar
- Slutlig text (SV): Petit-chouer
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Mieles svenska recept använder benämningen petit-chouer för denna typ av bakverk.
- Terminologikälla: [Mieles svenska receptbok](https://media.miele.com/ex/se/PDF/Kokbok/21-1314_Kokbok_DGC_XXL_sv_SE.pdf#page=77) använder “Petit-chouer”.

## 36676 — `component::miele::entity::sensor::program_id::state::custom_program_1`

- Källtext (EN): Custom program 1
- Befintlig text (SV): Anpassat program 1
- Slutlig text (SV): Anpassat program 1
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36677 — `component::miele::entity::sensor::program_id::state::custom_program_10`

- Källtext (EN): Custom program 10
- Befintlig text (SV): Anpassat program 10
- Slutlig text (SV): Anpassat program 10
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36678 — `component::miele::entity::sensor::program_id::state::custom_program_11`

- Källtext (EN): Custom program 11
- Befintlig text (SV): Anpassat program 11
- Slutlig text (SV): Anpassat program 11
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36679 — `component::miele::entity::sensor::program_id::state::custom_program_12`

- Källtext (EN): Custom program 12
- Befintlig text (SV): Anpassat program 12
- Slutlig text (SV): Anpassat program 12
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36680 — `component::miele::entity::sensor::program_id::state::custom_program_13`

- Källtext (EN): Custom program 13
- Befintlig text (SV): Anpassat program 13
- Slutlig text (SV): Anpassat program 13
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36681 — `component::miele::entity::sensor::program_id::state::custom_program_14`

- Källtext (EN): Custom program 14
- Befintlig text (SV): Anpassat program 14
- Slutlig text (SV): Anpassat program 14
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36682 — `component::miele::entity::sensor::program_id::state::custom_program_15`

- Källtext (EN): Custom program 15
- Befintlig text (SV): Anpassat program 15
- Slutlig text (SV): Anpassat program 15
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36683 — `component::miele::entity::sensor::program_id::state::custom_program_16`

- Källtext (EN): Custom program 16
- Befintlig text (SV): Anpassat program 16
- Slutlig text (SV): Anpassat program 16
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36684 — `component::miele::entity::sensor::program_id::state::custom_program_17`

- Källtext (EN): Custom program 17
- Befintlig text (SV): Anpassat program 17
- Slutlig text (SV): Anpassat program 17
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36685 — `component::miele::entity::sensor::program_id::state::custom_program_18`

- Källtext (EN): Custom program 18
- Befintlig text (SV): Anpassat program 18
- Slutlig text (SV): Anpassat program 18
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36686 — `component::miele::entity::sensor::program_id::state::custom_program_19`

- Källtext (EN): Custom program 19
- Befintlig text (SV): Anpassat program 19
- Slutlig text (SV): Anpassat program 19
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36687 — `component::miele::entity::sensor::program_id::state::custom_program_2`

- Källtext (EN): Custom program 2
- Befintlig text (SV): Anpassat program 2
- Slutlig text (SV): Anpassat program 2
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36688 — `component::miele::entity::sensor::program_id::state::custom_program_20`

- Källtext (EN): Custom program 20
- Befintlig text (SV): Anpassat program 20
- Slutlig text (SV): Anpassat program 20
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36689 — `component::miele::entity::sensor::program_id::state::custom_program_3`

- Källtext (EN): Custom program 3
- Befintlig text (SV): Anpassat program 3
- Slutlig text (SV): Anpassat program 3
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36690 — `component::miele::entity::sensor::program_id::state::custom_program_4`

- Källtext (EN): Custom program 4
- Befintlig text (SV): Anpassat program 4
- Slutlig text (SV): Anpassat program 4
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36691 — `component::miele::entity::sensor::program_id::state::custom_program_5`

- Källtext (EN): Custom program 5
- Befintlig text (SV): Anpassat program 5
- Slutlig text (SV): Anpassat program 5
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36692 — `component::miele::entity::sensor::program_id::state::custom_program_6`

- Källtext (EN): Custom program 6
- Befintlig text (SV): Anpassat program 6
- Slutlig text (SV): Anpassat program 6
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36693 — `component::miele::entity::sensor::program_id::state::custom_program_7`

- Källtext (EN): Custom program 7
- Befintlig text (SV): Anpassat program 7
- Slutlig text (SV): Anpassat program 7
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36694 — `component::miele::entity::sensor::program_id::state::custom_program_8`

- Källtext (EN): Custom program 8
- Befintlig text (SV): Anpassat program 8
- Slutlig text (SV): Anpassat program 8
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36695 — `component::miele::entity::sensor::program_id::state::custom_program_9`

- Källtext (EN): Custom program 9
- Befintlig text (SV): Anpassat program 9
- Slutlig text (SV): Anpassat program 9
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36696 — `component::miele::entity::sensor::program_id::state::dark_mixed_grain_bread`

- Källtext (EN): Dark mixed grain bread
- Befintlig text (SV): Mörkt blandkornsbröd
- Slutlig text (SV): Mörkt blandkornsbröd
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36697 — `component::miele::entity::sensor::program_id::state::drop_cookies_1_tray`

- Källtext (EN): Drop cookies (1 tray)
- Befintlig text (SV): Droppkakor (1 plåt)
- Slutlig text (SV): Spritskakor (1 plåt)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Rättar den felaktiga direktöversättningen droppkakor. Mieles recept använder spritspåse och spritsar kakdegen i längder; svensk term är spritskakor.
- Terminologikälla: [Mieles recept](https://media.miele.com/downloads/0e/5e/02_96106EC61D151EED91C05B15165F0E5E.pdf#page=42) beskriver hur kakdegen spritsas; svensk termposten har uppdaterats i FOSS-ordlistan.

## 36698 — `component::miele::entity::sensor::program_id::state::drop_cookies_2_trays`

- Källtext (EN): Drop cookies (2 trays)
- Befintlig text (SV): Droppkakor (2 plåtar)
- Slutlig text (SV): Spritskakor (2 plåtar)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Rättar den felaktiga direktöversättningen droppkakor. Mieles recept använder spritspåse och spritsar kakdegen i längder; svensk term är spritskakor.
- Terminologikälla: [Mieles recept](https://media.miele.com/downloads/0e/5e/02_96106EC61D151EED91C05B15165F0E5E.pdf#page=42) beskriver hur kakdegen spritsas; svensk termposten har uppdaterats i FOSS-ordlistan.

## 36699 — `component::miele::entity::sensor::program_id::state::duck`

- Källtext (EN): Duck
- Befintlig text (SV): Anka
- Slutlig text (SV): Anka
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36700 — `component::miele::entity::sensor::program_id::state::flat_bread`

- Källtext (EN): Flat bread
- Befintlig text (SV): Tunnbröd
- Slutlig text (SV): Tunnbröd
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36701 — `component::miele::entity::sensor::program_id::state::fruit_flan_puff_pastry`

- Källtext (EN): Fruit flan, puff pastry
- Befintlig text (SV): Fruktpaj med smördeg
- Slutlig text (SV): Fruktpaj med smördeg
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36702 — `component::miele::entity::sensor::program_id::state::fruit_flan_short_crust_pastry`

- Källtext (EN): Fruit flan, short crust pastry
- Befintlig text (SV): Fruktpaj med mördeg
- Slutlig text (SV): Fruktpaj med mördeg
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36703 — `component::miele::entity::sensor::program_id::state::fruit_streusel_cake`

- Källtext (EN): Fruit streusel cake
- Befintlig text (SV): Fruktkaka med smultäcke
- Slutlig text (SV): Fruktkaka med smultäcke
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36704 — `component::miele::entity::sensor::program_id::state::ginger_loaf`

- Källtext (EN): Ginger loaf
- Befintlig text (SV): Ingefärabröd
- Slutlig text (SV): Ingefärsbröd
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Rättar sammansättningen: ingefärsbröd.

## 36705 — `component::miele::entity::sensor::program_id::state::goose_stuffed`

- Källtext (EN): Goose stuffed
- Befintlig text (SV): Fylld gås
- Slutlig text (SV): Fylld gås
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36706 — `component::miele::entity::sensor::program_id::state::goose_unstuffed`

- Källtext (EN): Goose unstuffed
- Befintlig text (SV): Ofylld gås
- Slutlig text (SV): Ofylld gås
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36707 — `component::miele::entity::sensor::program_id::state::ham_roast`

- Källtext (EN): Ham roast
- Befintlig text (SV): Skinkstek
- Slutlig text (SV): Skinkstek
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36708 — `component::miele::entity::sensor::program_id::state::leg_of_lamb`

- Källtext (EN): Leg of lamb
- Befintlig text (SV): Lammstek
- Slutlig text (SV): Lammstek
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36709 — `component::miele::entity::sensor::program_id::state::linzer_augen_1_tray`

- Källtext (EN): Linzer Augen (1 tray)
- Befintlig text (SV): Linzer Augen (1 plåt)
- Slutlig text (SV): Linzer Augen (1 plåt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36710 — `component::miele::entity::sensor::program_id::state::linzer_augen_2_trays`

- Källtext (EN): Linzer Augen (2 trays)
- Befintlig text (SV): Linzer Augen (2 plåtar)
- Slutlig text (SV): Linzer Augen (2 plåtar)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36711 — `component::miele::entity::sensor::program_id::state::madeira_cake`

- Källtext (EN): Madeira cake
- Befintlig text (SV): Madeirakaka
- Slutlig text (SV): Madeirakaka
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36712 — `component::miele::entity::sensor::program_id::state::marble_cake`

- Källtext (EN): Marble cake
- Befintlig text (SV): Marmorkaka
- Slutlig text (SV): Marmorkaka
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36713 — `component::miele::entity::sensor::program_id::state::meat_loaf`

- Källtext (EN): Meat loaf
- Befintlig text (SV): Köttfärslimpa
- Slutlig text (SV): Köttfärslimpa
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36714 — `component::miele::entity::sensor::program_id::state::mixed_rye_bread`

- Källtext (EN): Mixed rye bread
- Befintlig text (SV): Blandat rågbröd
- Slutlig text (SV): Blandat rågbröd
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36715 — `component::miele::entity::sensor::program_id::state::multigrain_rolls`

- Källtext (EN): Multigrain rolls
- Befintlig text (SV): Frallor med flera sädesslag
- Slutlig text (SV): Frallor med flera sädesslag
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36716 — `component::miele::entity::sensor::program_id::state::osso_buco`

- Källtext (EN): Osso buco
- Befintlig text (SV): Osso buco
- Slutlig text (SV): Osso buco
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36717 — `component::miele::entity::sensor::program_id::state::pizza_oil_cheese_dough_baking_tray`

- Källtext (EN): Pizza, oil cheese dough (baking tray)
- Befintlig text (SV): Pizza med kvarg- och oljedeg (bakplåt)
- Slutlig text (SV): Pizza med kvarg- och oljedeg (bakplåt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36718 — `component::miele::entity::sensor::program_id::state::pizza_oil_cheese_dough_round_baking_tine`

- Källtext (EN): Pizza, oil cheese dough (round baking tine)
- Befintlig text (SV): Pizza med kvarg- och oljedeg (rund bakform)
- Slutlig text (SV): Pizza med kvarg- och oljedeg (rund bakform)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36719 — `component::miele::entity::sensor::program_id::state::pizza_yeast_dough_baking_tray`

- Källtext (EN): Pizza, yeast dough (baking tray)
- Befintlig text (SV): Pizza, jästdeg (bakplåt)
- Slutlig text (SV): Pizza, jästdeg (bakplåt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36720 — `component::miele::entity::sensor::program_id::state::pizza_yeast_dough_round_baking_tine`

- Källtext (EN): Pizza, yeast dough (round baking tine)
- Befintlig text (SV): Pizza, jästdeg (rund bakform)
- Slutlig text (SV): Pizza, jästdeg (rund bakform)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36721 — `component::miele::entity::sensor::program_id::state::plaited_loaf`

- Källtext (EN): Plaited loaf
- Befintlig text (SV): Flätad limpa
- Slutlig text (SV): Flätad limpa
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36722 — `component::miele::entity::sensor::program_id::state::plaited_swiss_loaf`

- Källtext (EN): Plaited swiss loaf
- Befintlig text (SV): Flätad schweizerlimpa
- Slutlig text (SV): Flätad schweizerlimpa
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36723 — `component::miele::entity::sensor::program_id::state::pork_belly`

- Källtext (EN): Pork belly
- Befintlig text (SV): Sidfläsk
- Slutlig text (SV): Sidfläsk
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36724 — `component::miele::entity::sensor::program_id::state::pork_fillet_low_temperature_cooking`

- Källtext (EN): Pork fillet (low temperature cooking)
- Befintlig text (SV): Fläskfilé (tillagning på låg temperatur)
- Slutlig text (SV): Fläskfilé (tillagning på låg temperatur)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36725 — `component::miele::entity::sensor::program_id::state::pork_fillet_roast`

- Källtext (EN): Pork fillet (roast)
- Befintlig text (SV): Fläskfilé (stekt)
- Slutlig text (SV): Fläskfilé (stekt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36726 — `component::miele::entity::sensor::program_id::state::pork_smoked_ribs_low_temperature_cooking`

- Källtext (EN): Pork smoked ribs (low temperature cooking)
- Befintlig text (SV): Rökta revbensspjäll av fläsk (tillagning vid låg temperatur)
- Slutlig text (SV): Rökta revbensspjäll av fläsk (tillagning vid låg temperatur)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36727 — `component::miele::entity::sensor::program_id::state::pork_smoked_ribs_roast`

- Källtext (EN): Pork smoked ribs (roast)
- Befintlig text (SV): Rökta revbensspjäll av fläsk (stekta)
- Slutlig text (SV): Rökta revbensspjäll av fläsk (stekta)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36728 — `component::miele::entity::sensor::program_id::state::pork_with_crackling`

- Källtext (EN): Pork with crackling
- Befintlig text (SV): Fläskkött med knaprig svål
- Slutlig text (SV): Fläskkött med knaprig svål
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36729 — `component::miele::entity::sensor::program_id::state::potato_cheese_gratin`

- Källtext (EN): Potato cheese gratin
- Befintlig text (SV): Potatisgratäng med ost
- Slutlig text (SV): Potatisgratäng med ost
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36730 — `component::miele::entity::sensor::program_id::state::potato_gratin`

- Källtext (EN): Potato gratin
- Befintlig text (SV): Potatisgratäng
- Slutlig text (SV): Potatisgratäng
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36731 — `component::miele::entity::sensor::program_id::state::pumpkin_risotto`

- Källtext (EN): Pumpkin risotto
- Befintlig text (SV): Pumparisotto
- Slutlig text (SV): Risotto med pumpa
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Naturligare svensk ordföljd än den svårlästa sammansättningen pumparisotto.

## 36732 — `component::miele::entity::sensor::program_id::state::quiche_lorraine`

- Källtext (EN): Quiche Lorraine
- Befintlig text (SV): Quiche Lorraine
- Slutlig text (SV): Quiche Lorraine
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36733 — `component::miele::entity::sensor::program_id::state::rabbit`

- Källtext (EN): Rabbit
- Befintlig text (SV): Kanin
- Slutlig text (SV): Kanin
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36734 — `component::miele::entity::sensor::program_id::state::rack_of_lamb_with_vegetables`

- Källtext (EN): Rack of lamb with vegetables
- Befintlig text (SV): Lammracks med grönsaker
- Slutlig text (SV): Lammracks med grönsaker
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36735 — `component::miele::entity::sensor::program_id::state::roast_beef_low_temperature_cooking`

- Källtext (EN): Roast beef (low temperature cooking)
- Befintlig text (SV): Rostbiff (tillagning på låg temperatur)
- Slutlig text (SV): Rostbiff (tillagning på låg temperatur)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36736 — `component::miele::entity::sensor::program_id::state::roast_beef_roast`

- Källtext (EN): Roast beef (roast)
- Befintlig text (SV): Rostbiff (stekt)
- Slutlig text (SV): Rostbiff (stekt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36737 — `component::miele::entity::sensor::program_id::state::rye_rolls`

- Källtext (EN): Rye rolls
- Befintlig text (SV): Rågfrallor
- Slutlig text (SV): Rågfrallor
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36738 — `component::miele::entity::sensor::program_id::state::sachertorte`

- Källtext (EN): Sachertorte
- Befintlig text (SV): Sachertårta
- Slutlig text (SV): Sachertårta
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36739 — `component::miele::entity::sensor::program_id::state::saddle_of_lamb_low_temperature_cooking`

- Källtext (EN): Saddle of lamb (low temperature cooking)
- Befintlig text (SV): Lammsadel (tillagning på låg temperatur)
- Slutlig text (SV): Lammsadel (tillagning på låg temperatur)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36740 — `component::miele::entity::sensor::program_id::state::saddle_of_lamb_roast`

- Källtext (EN): Saddle of lamb (roast)
- Befintlig text (SV): Lammsadel (stekt)
- Slutlig text (SV): Lammsadel (stekt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36741 — `component::miele::entity::sensor::program_id::state::saddle_of_roebuck`

- Källtext (EN): Saddle of roebuck
- Befintlig text (SV): Rådjurssadel
- Slutlig text (SV): Rådjurssadel
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36742 — `component::miele::entity::sensor::program_id::state::saddle_of_veal_low_temperature_cooking`

- Källtext (EN): Saddle of veal (low temperature cooking)
- Befintlig text (SV): Kalvsadel (tillagning på låg temperatur)
- Slutlig text (SV): Kalvsadel (tillagning på låg temperatur)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36743 — `component::miele::entity::sensor::program_id::state::saddle_of_veal_roast`

- Källtext (EN): Saddle of veal (roast)
- Befintlig text (SV): Kalvsadel (stekt)
- Slutlig text (SV): Kalvsadel (stekt)
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36744 — `component::miele::entity::sensor::program_id::state::saddle_of_venison`

- Källtext (EN): Saddle of venison
- Befintlig text (SV): Hjortsadel
- Slutlig text (SV): Hjortsadel
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36745 — `component::miele::entity::sensor::program_id::state::salmon_fillet`

- Källtext (EN): Salmon fillet
- Befintlig text (SV): Laxfilé
- Slutlig text (SV): Laxfilé
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36746 — `component::miele::entity::sensor::program_id::state::savoury_flan_puff_pastry`

- Källtext (EN): Savoury flan, puff pastry
- Befintlig text (SV): Matpaj med smördeg
- Slutlig text (SV): Matpaj med smördeg
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36747 — `component::miele::entity::sensor::program_id::state::savoury_flan_short_crust_pastry`

- Källtext (EN): Savoury flan, short crust pastry
- Befintlig text (SV): Matpaj med mördeg
- Slutlig text (SV): Matpaj med mördeg
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36748 — `component::miele::entity::sensor::program_id::state::seeded_loaf`

- Källtext (EN): Seeded loaf
- Befintlig text (SV): Frölimpa
- Slutlig text (SV): Frölimpa
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36749 — `component::miele::entity::sensor::program_id::state::spelt_bread`

- Källtext (EN): Spelt bread
- Befintlig text (SV): Dinkelbröd
- Slutlig text (SV): Dinkelbröd
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36750 — `component::miele::entity::sensor::program_id::state::sponge_base`

- Källtext (EN): Sponge base
- Befintlig text (SV): Tårtbotten
- Slutlig text (SV): Tårtbotten
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36751 — `component::miele::entity::sensor::program_id::state::springform_tin_15cm`

- Källtext (EN): Springform tin 15cm
- Befintlig text (SV): Springform 15 cm
- Slutlig text (SV): Springform 15 cm
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36752 — `component::miele::entity::sensor::program_id::state::springform_tin_20cm`

- Källtext (EN): Springform tin 20cm
- Befintlig text (SV): Springform 20 cm
- Slutlig text (SV): Springform 20 cm
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36753 — `component::miele::entity::sensor::program_id::state::springform_tin_25cm`

- Källtext (EN): Springform tin 25cm
- Befintlig text (SV): Springform 25 cm
- Slutlig text (SV): Springform 25 cm
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36754 — `component::miele::entity::sensor::program_id::state::stollen`

- Källtext (EN): Stollen
- Befintlig text (SV): Stollen
- Slutlig text (SV): Stollen
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36755 — `component::miele::entity::sensor::program_id::state::swiss_farmhouse_bread`

- Källtext (EN): Swiss farmhouse bread
- Befintlig text (SV): Schweiziskt lantbröd
- Slutlig text (SV): Schweiziskt lantbröd
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36756 — `component::miele::entity::sensor::program_id::state::swiss_roll`

- Källtext (EN): Swiss roll
- Befintlig text (SV): Rulltårta
- Slutlig text (SV): Rulltårta
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36757 — `component::miele::entity::sensor::program_id::state::tart_flambe`

- Källtext (EN): Tart flambè
- Befintlig text (SV): Tarte flambée
- Slutlig text (SV): Tarte flambée
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Källnot: källtexten har felaktig fransk stavning “Tart flambè”; den svenska texten använder det korrekta maträttsnamnet.
