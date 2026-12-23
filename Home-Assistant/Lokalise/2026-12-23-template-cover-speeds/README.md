# Home Assistant – Template Cover supported speeds

Granskade två nya källnycklar och deras två aktiva options-flow-aliaser mot Core upstream `baf3d84acfeaf09d37bfd7fe1a646589c7e203d3`. `strings.json` placerar fältet under Template Cover-position och koden i `cover.py` skickar valt värde till öppna/stänga/ställ in position-åtgärder. Översättningen bevarar kodvärdena `speed` och `none`.

Lokalise-förvillkor: de två källnycklarna och deras två alias hade exakt förväntad engelsk text, tomma svenska mål och `is_unverified=true`. Samtliga fyra översättningar lästes tillbaka separat och har `is_unverified=false`.

QA finns i `qa.json`; förvillkor och readback i JSON-filerna; PO-par i `reviewed.sv.po`.

Netto-diffen av `strings.json` från Core-commit `454105a479c32624746b2b963a4a0a572799637b` (före senaste statusinventeringen) till aktuell `dev` `baf3d84acfeaf09d37bfd7fe1a646589c7e203d3` innehåller exakt dessa två nya Template Cover-källtexter. Båda är översatta och verifierade i Lokalise.

De fyra Lokalise-paren lades även till i den aktiva `swedish-tm` Core-TMX-ledgern. Valideringen gick från 54 415 till 54 419 enheter. `reviewed.tmx` är den lilla kopierbara TM-deltan; den fullständiga ledgern finns lokalt i `tools/swedish-tm/Home-Assistant/` och dess spegel i denna katalogs förälder.

Terminologisk granskning av närliggande Cover-fält noterade att befintlig UI-text använder både `luckan` och `skyddet`. Eftersom Template Cover kan representera flera slags enheter och HA:s termmaterial avråder från generiskt `lucka` för jalusi-/solskyddssammanhang används det neutrala `enheten` i den nya beskrivningen.

Efter inventeringen hittades också två tomma options-flow-aliaser. Aktuell `strings.json` pekar dem uttryckligen på respektive config-fält med `[key:...]`; därför fick båda exakt samma svenska mål. De lästes tillbaka från Lokalise med `is_unverified=false`. Den aktiva TM-ledgern innehåller nu fyra Lokalise-poster (config och alias), totalt 54 419 enheter.

Efter att aliaserna sparats kördes en ny full inventering av samtliga 81 162 aktiva Core-nycklar: 0 tomma svenska mål. Den enda kvarvarande omarkerade raden är `component::homeassistant::options::step`, vars engelska och svenska pluralvärden båda är tomma; den innehåller ingen översättningstext.
