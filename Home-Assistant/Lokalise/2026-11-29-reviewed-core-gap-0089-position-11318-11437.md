# Home Assistant Core, batch 89: position 11318–11437

## Omfattning

120 Lokalise-nycklar hämtades på nytt och granskades rad för rad mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Alla 120 hade tidigare rapporttäckning. Källstatus: 53 direkta källmatchningar, 55 referensrader och 12 historiska källvägar utan aktivt blad. Samtliga 55 referensrader jämfördes efter ändring med sina 29 aktuella ägare; **55/55 stämmer**. Tomma mål 0, platshållaravvikelser 0, pluralrader 0.

## Ändringar sparade i Lokalise

20 nycklar inom intervallet ändrades eller följde automatiskt sina uppdaterade gemensamma ägare. Därtill rättades 6 gemensamma ljusägare. Alla aktiva värden verifierades med Lokalise API-återläsning.

| Position | Fullständig nyckel | Engelska | Befintlig svenska | Sparad/verifierad svenska | Kommentar |
|---:|---|---|---|---|---|
| 11318 | `component::light::selector::color_name::options::springgreen` | Spring green | Vårgrön | Vårgrön | Oförändrad efter granskning. |
| 11319 | `component::light::selector::color_name::options::steelblue` | Steel blue | Stålblå | Stålblå | Oförändrad efter granskning. |
| 11320 | `component::light::selector::color_name::options::tan` | Tan | Tanfärgad | Tanfärgad | Oförändrad efter granskning. |
| 11321 | `component::light::selector::color_name::options::teal` | Teal | Teal | Blågrön | Svensk-FOSS-termbanken belägger färgnamnet Teal → Blågrön (Sticky-projektet). |
| 11322 | `component::light::selector::color_name::options::thistle` | Thistle | Tistel | Tistel | Oförändrad efter granskning. |
| 11323 | `component::light::selector::color_name::options::tomato` | Tomato | Tomatröd | Tomatröd | Oförändrad efter granskning. |
| 11324 | `component::light::selector::color_name::options::turquoise` | Turquoise | Turkos | Turkos | Oförändrad efter granskning. |
| 11325 | `component::light::selector::color_name::options::violet` | Violet | Violett | Violett | Oförändrad efter granskning. |
| 11326 | `component::light::selector::color_name::options::wheat` | Wheat | Vete | Vete | Oförändrad efter granskning. |
| 11327 | `component::light::selector::color_name::options::white` | White | Vit | Vit | Oförändrad efter granskning. |
| 11328 | `component::light::selector::color_name::options::whitesmoke` | White smoke | Vit rök | Vit rök | Oförändrad efter granskning. |
| 11329 | `component::light::selector::color_name::options::yellow` | Yellow | Gul | Gul | Oförändrad efter granskning. |
| 11330 | `component::light::selector::color_name::options::yellowgreen` | Yellow green | Gulgrön | Gulgrön | Oförändrad efter granskning. |
| 11331 | `component::light::services::toggle::description` | Toggles one or more lights, from on to off, or off to on, based on their current state. | Växlar en eller flera lampor från på till av, eller från av till på, baserat på deras aktuella tillstånd. | Växlar en eller flera lampor från på till av, eller från av till på, baserat på deras aktuella tillstånd. | Oförändrad efter granskning. |
| 11332 | `component::light::services::toggle::fields::brightness::description` | Number indicating brightness, where 0 turns the light off, 1 is the minimum brightness, and 255 is the maximum brightness. | Tal som anger ljusstyrka, där 0 släcker ljuset, 1 är den lägsta ljusstyrkan och 255 är den maximala ljusstyrkan. | Tal som anger ljusstyrka, där 0 släcker ljuset, 1 är den lägsta ljusstyrkan och 255 är den maximala ljusstyrkan. | Referens verifierad mot \`component::light::common::field_brightness_description\`. |
| 11333 | `component::light::services::toggle::fields::brightness::name` | Brightness value | Värde för ljusstyrka | Värde för ljusstyrka | Referens verifierad mot \`component::light::common::field_brightness_name\`. |
| 11334 | `component::light::services::toggle::fields::brightness_pct::description` | Number indicating the percentage of full brightness, where 0 turns the light off, 1 is the minimum brightness, and 100 is the maximum brightness. | Tal som anger procentandelen av full ljusstyrka, där 0 släcker ljuset, 1 är den lägsta ljusstyrkan och 100 är den maximala ljusstyrkan. | Tal som anger procentandelen av full ljusstyrka, där 0 släcker ljuset, 1 är den lägsta ljusstyrkan och 100 är den maximala ljusstyrkan. | Referens verifierad mot \`component::light::common::field_brightness_pct_description\`. |
| 11335 | `component::light::services::toggle::fields::brightness_pct::name` | Brightness | Ljusstyrka | Ljusstyrka | Referens verifierad mot \`component::light::common::field_brightness_pct_name\`. |
| 11336 | `component::light::services::toggle::fields::color_name::description` | A human-readable color name. | Ett mänskligt läsbart färgnamn. | Ett mänskligt läsbart färgnamn. | Referens verifierad mot \`component::light::common::field_color_name_description\`. |
| 11337 | `component::light::services::toggle::fields::color_name::name` | Color name | Färgnamn | Färgnamn | Referens verifierad mot \`component::light::common::field_color_name_name\`. |
| 11338 | `component::light::services::toggle::fields::color_temp::description` | Color temperature in mireds. | Färgtemperatur i mireds. | Färgtemperatur i mireds. | Äldre källväg; mappning/uppföljning beskrivs nedan. |
| 11339 | `component::light::services::toggle::fields::color_temp::name` | Color temperature | Färgtemperatur | Färgtemperatur | Äldre källväg; mappning/uppföljning beskrivs nedan. |
| 11340 | `component::light::services::toggle::fields::effect::description` | Light effect. | Ljuseffekt. | Ljuseffekt. | Referens verifierad mot \`component::light::common::field_effect_description\`. |
| 11341 | `component::light::services::toggle::fields::effect::name` | Effect | Effekt | Effekt | Referens verifierad mot \`component::light::common::field_effect_name\`. |
| 11342 | `component::light::services::toggle::fields::flash::description` | Tell light to flash, can be either value short or long. | Säg till lampan att blinka, kan vara antingen kort eller lång. | Anger hur lampan ska blinka: kort eller lång blinkning. | Synkroniserad med gemensam referensägare \`component::light::common::field_flash_description\`. |
| 11343 | `component::light::services::toggle::fields::flash::name` | Flash | Blinka | Blinka | Referens verifierad mot \`component::light::common::field_flash_name\`. |
| 11344 | `component::light::services::toggle::fields::hs_color::description` | Color in hue/sat format. A list of two integers. Hue is 0-360 and Sat is 0-100. | Färg i hue/sat-format. En lista med två heltal. Hue (nyans) är 0–360 och sat (mättnad) är 0–100. | Färg i nyans-/mättnadsformat. En lista med två heltal: nyans 0–360 och mättnad 0–100. | Synkroniserad med gemensam referensägare \`component::light::common::field_hs_color_description\`. |
| 11345 | `component::light::services::toggle::fields::hs_color::name` | Hue/Sat color | Nyans-/mättnadsfärg | Nyans och mättnad | Synkroniseras med den granskade gemensamma referensägaren component::light::common::field_hs_color_name. |
| 11346 | `component::light::services::toggle::fields::kelvin::description` | Color temperature in Kelvin. | Färgtemperatur i Kelvin. | Färgtemperatur i kelvin. | Äldre fältnyckel, mappad till aktuell kelvin-baserad ljusparameter; svensk enhetsstavning med liten bokstav. |
| 11347 | `component::light::services::toggle::fields::kelvin::name` | Color temperature | Färgtemperatur | Färgtemperatur | Äldre källväg; mappning/uppföljning beskrivs nedan. |
| 11348 | `component::light::services::toggle::fields::profile::description` | Name of a light profile to use. | Namn på en ljusprofil att använda. | Namn på en ljusprofil att använda. | Referens verifierad mot \`component::light::common::field_profile_description\`. |
| 11349 | `component::light::services::toggle::fields::profile::name` | Profile | Profil | Profil | Referens verifierad mot \`component::light::common::field_profile_name\`. |
| 11350 | `component::light::services::toggle::fields::rgb_color::description` | The color in RGB format. A list of three integers between 0 and 255 representing the values of red, green, and blue. | Färgen i RGB-format. En lista med tre heltal mellan 0 och 255 som representerar värdena för rött, grönt och blått. | Färgen i RGB-format. En lista med tre heltal mellan 0 och 255 som representerar värdena för rött, grönt och blått. | Referens verifierad mot \`component::light::common::field_rgb_color_description\`. |
| 11351 | `component::light::services::toggle::fields::rgb_color::name` | Color | Färg | Färg | Referens verifierad mot \`component::light::common::field_rgb_color_name\`. |
| 11352 | `component::light::services::toggle::fields::transition::description` | Duration it takes to get to next state. | Varaktighet det tar att komma till nästa tillstånd. | Tiden det tar att nå nästa tillstånd. | Synkroniserad med gemensam referensägare \`component::light::common::field_transition_description\`. |
| 11353 | `component::light::services::toggle::fields::transition::name` | Transition | Övergång | Övergång | Referens verifierad mot \`component::light::common::field_transition_name\`. |
| 11354 | `component::light::services::toggle::fields::white::description` | Set the light to white mode. | Ställ in ljuset på vitt läge. | Ställ in ljuset på vitt läge. | Referens verifierad mot \`component::light::common::field_white_description\`. |
| 11355 | `component::light::services::toggle::fields::white::name` | White | Vitt | Vitt | Referens verifierad mot \`component::light::common::field_white_name\`. |
| 11356 | `component::light::services::toggle::fields::xy_color::description` | Color in XY-format. A list of two decimal numbers between 0 and 1. | Färg i XY-format, (färgton och färgintensitet). En lista med två decimaltal mellan 0 och 1. | Färg i XY-format. En lista med två decimaltal mellan 0 och 1. | Synkroniserad med gemensam referensägare \`component::light::common::field_xy_color_description\`. |
| 11357 | `component::light::services::toggle::fields::xy_color::name` | XY-color | XY-färg | XY-färg | Referens verifierad mot \`component::light::common::field_xy_color_name\`. |
| 11358 | `component::light::services::toggle::name` | Toggle light | Växla lampa | Växla lampa | Oförändrad efter granskning. |
| 11359 | `component::light::services::turn_off::description` | Turns off one or more lights. | Stänger av en eller flera lampor. | Stänger av en eller flera lampor. | Oförändrad efter granskning. |
| 11360 | `component::light::services::turn_off::fields::flash::description` | Tell light to flash, can be either value short or long. | Säg till lampan att blinka, kan vara antingen kort eller lång. | Anger hur lampan ska blinka: kort eller lång blinkning. | Synkroniserad med gemensam referensägare \`component::light::common::field_flash_description\`. |
| 11361 | `component::light::services::turn_off::fields::flash::name` | Flash | Blinka | Blinka | Referens verifierad mot \`component::light::common::field_flash_name\`. |
| 11362 | `component::light::services::turn_off::fields::transition::description` | Duration it takes to get to next state. | Varaktighet det tar att komma till nästa tillstånd. | Tiden det tar att nå nästa tillstånd. | Synkroniserad med gemensam referensägare \`component::light::common::field_transition_description\`. |
| 11363 | `component::light::services::turn_off::fields::transition::name` | Transition | Övergång | Övergång | Referens verifierad mot \`component::light::common::field_transition_name\`. |
| 11364 | `component::light::services::turn_off::name` | Turn off light | Släck lampa | Släck lampa | Oförändrad efter granskning. |
| 11365 | `component::light::services::turn_on::description` | Turns on one or more lights and adjusts their properties, even when they are turned on already. | Tänder en eller flera lampor och justerar deras egenskaper, även om de redan är tända. | Tänder en eller flera lampor och justerar deras egenskaper, även om de redan är tända. | Oförändrad efter granskning. |
| 11366 | `component::light::services::turn_on::fields::brightness::description` | Number indicating brightness, where 0 turns the light off, 1 is the minimum brightness, and 255 is the maximum brightness. | Tal som anger ljusstyrka, där 0 släcker ljuset, 1 är den lägsta ljusstyrkan och 255 är den maximala ljusstyrkan. | Tal som anger ljusstyrka, där 0 släcker ljuset, 1 är den lägsta ljusstyrkan och 255 är den maximala ljusstyrkan. | Referens verifierad mot \`component::light::common::field_brightness_description\`. |
| 11367 | `component::light::services::turn_on::fields::brightness::name` | Brightness value | Värde för ljusstyrka | Värde för ljusstyrka | Referens verifierad mot \`component::light::common::field_brightness_name\`. |
| 11368 | `component::light::services::turn_on::fields::brightness_pct::description` | Number indicating the percentage of full brightness, where 0 turns the light off, 1 is the minimum brightness, and 100 is the maximum brightness. | Tal som anger procentandelen av full ljusstyrka, där 0 släcker ljuset, 1 är den lägsta ljusstyrkan och 100 är den maximala ljusstyrkan. | Tal som anger procentandelen av full ljusstyrka, där 0 släcker ljuset, 1 är den lägsta ljusstyrkan och 100 är den maximala ljusstyrkan. | Referens verifierad mot \`component::light::common::field_brightness_pct_description\`. |
| 11369 | `component::light::services::turn_on::fields::brightness_pct::name` | Brightness | Ljusstyrka | Ljusstyrka | Referens verifierad mot \`component::light::common::field_brightness_pct_name\`. |
| 11370 | `component::light::services::turn_on::fields::brightness_step::description` | Change brightness by an amount. | Ändra ljusstyrkan med ett belopp. | Ändra ljusstyrkan med ett belopp. | Referens verifierad mot \`component::light::common::field_brightness_step_description\`. |
| 11371 | `component::light::services::turn_on::fields::brightness_step::name` | Brightness step value | Stegvärde för ljusstyrka | Stegvärde för ljusstyrka | Referens verifierad mot \`component::light::common::field_brightness_step_name\`. |
| 11372 | `component::light::services::turn_on::fields::brightness_step_pct::description` | Change brightness by a percentage. | Ändra ljusstyrkan procentuellt. | Ändra ljusstyrkan procentuellt. | Referens verifierad mot \`component::light::common::field_brightness_step_pct_description\`. |
| 11373 | `component::light::services::turn_on::fields::brightness_step_pct::name` | Brightness step | Steg för ljusstyrka | Steg för ljusstyrka | Referens verifierad mot \`component::light::common::field_brightness_step_pct_name\`. |
| 11374 | `component::light::services::turn_on::fields::color_name::description` | A human-readable color name. | Ett mänskligt läsbart färgnamn. | Ett mänskligt läsbart färgnamn. | Referens verifierad mot \`component::light::common::field_color_name_description\`. |
| 11375 | `component::light::services::turn_on::fields::color_name::name` | Color name | Färgnamn | Färgnamn | Referens verifierad mot \`component::light::common::field_color_name_name\`. |
| 11376 | `component::light::services::turn_on::fields::color_temp::description` | Color temperature in mireds. | Färgtemperatur i mireds. | Färgtemperatur i mireds. | Äldre källväg; mappning/uppföljning beskrivs nedan. |
| 11377 | `component::light::services::turn_on::fields::color_temp::name` | Color temperature | Färgtemperatur | Färgtemperatur | Äldre källväg; mappning/uppföljning beskrivs nedan. |
| 11378 | `component::light::services::turn_on::fields::effect::description` | Light effect. | Ljuseffekt. | Ljuseffekt. | Referens verifierad mot \`component::light::common::field_effect_description\`. |
| 11379 | `component::light::services::turn_on::fields::effect::name` | Effect | Effekt | Effekt | Referens verifierad mot \`component::light::common::field_effect_name\`. |
| 11380 | `component::light::services::turn_on::fields::flash::description` | Tell light to flash, can be either value short or long. | Säg till lampan att blinka, kan vara antingen kort eller lång. | Anger hur lampan ska blinka: kort eller lång blinkning. | Synkroniserad med gemensam referensägare \`component::light::common::field_flash_description\`. |
| 11381 | `component::light::services::turn_on::fields::flash::name` | Flash | Blinka | Blinka | Referens verifierad mot \`component::light::common::field_flash_name\`. |
| 11382 | `component::light::services::turn_on::fields::hs_color::description` | Color in hue/sat format. A list of two integers. Hue is 0-360 and Sat is 0-100. | Färg i hue/sat-format. En lista med två heltal. Hue (nyans) är 0–360 och sat (mättnad) är 0–100. | Färg i nyans-/mättnadsformat. En lista med två heltal: nyans 0–360 och mättnad 0–100. | Synkroniserad med gemensam referensägare \`component::light::common::field_hs_color_description\`. |
| 11383 | `component::light::services::turn_on::fields::hs_color::name` | Hue/Sat color | Nyans-/mättnadsfärg | Nyans och mättnad | Synkroniseras med den granskade gemensamma referensägaren component::light::common::field_hs_color_name. |
| 11384 | `component::light::services::turn_on::fields::kelvin::description` | Color temperature in Kelvin. | Färgtemperatur i Kelvin. | Färgtemperatur i kelvin. | Äldre fältnyckel, mappad till aktuell kelvin-baserad ljusparameter; svensk enhetsstavning med liten bokstav. |
| 11385 | `component::light::services::turn_on::fields::kelvin::name` | Color temperature | Färgtemperatur | Färgtemperatur | Äldre källväg; mappning/uppföljning beskrivs nedan. |
| 11386 | `component::light::services::turn_on::fields::profile::description` | Name of a light profile to use. | Namn på en ljusprofil att använda. | Namn på en ljusprofil att använda. | Referens verifierad mot \`component::light::common::field_profile_description\`. |
| 11387 | `component::light::services::turn_on::fields::profile::name` | Profile | Profil | Profil | Referens verifierad mot \`component::light::common::field_profile_name\`. |
| 11388 | `component::light::services::turn_on::fields::rgb_color::description` | The color in RGB format. A list of three integers between 0 and 255 representing the values of red, green, and blue. | Färgen i RGB-format. En lista med tre heltal mellan 0 och 255 som representerar värdena för rött, grönt och blått. | Färgen i RGB-format. En lista med tre heltal mellan 0 och 255 som representerar värdena för rött, grönt och blått. | Referens verifierad mot \`component::light::common::field_rgb_color_description\`. |
| 11389 | `component::light::services::turn_on::fields::rgb_color::name` | Color | Färg | Färg | Referens verifierad mot \`component::light::common::field_rgb_color_name\`. |
| 11390 | `component::light::services::turn_on::fields::rgbw_color::name` | RGBW-color | RGBW-färg | RGBW-färg | Referens verifierad mot \`component::light::common::field_rgbw_color_name\`. |
| 11391 | `component::light::services::turn_on::fields::rgbww_color::description` | The color in RGBWW format. A list of five integers between 0 and 255 representing the values of red, green, blue, cold white, and warm white. | Färgen i RGBWW-format. En lista med fem heltal mellan 0 och 255 som representerar värdena för rött, grönt, blått, kallvitt och varmvitt. | Färgen i RGBWW-format. En lista med fem heltal mellan 0 och 255 som representerar värdena för rött, grönt, blått, kallvitt och varmvitt. | Referens verifierad mot \`component::light::common::field_rgbww_color_description\`. |
| 11392 | `component::light::services::turn_on::fields::rgbww_color::name` | RGBWW-color | RGBWW-färg | RGBWW-färg | Referens verifierad mot \`component::light::common::field_rgbww_color_name\`. |
| 11393 | `component::light::services::turn_on::fields::transition::description` | Duration it takes to get to next state. | Varaktighet det tar att komma till nästa tillstånd. | Tiden det tar att nå nästa tillstånd. | Synkroniserad med gemensam referensägare \`component::light::common::field_transition_description\`. |
| 11394 | `component::light::services::turn_on::fields::transition::name` | Transition | Övergång | Övergång | Referens verifierad mot \`component::light::common::field_transition_name\`. |
| 11395 | `component::light::services::turn_on::fields::white::description` | Set the light to white mode. | Ställ in ljuset på vitt läge. | Ställ in ljuset på vitt läge. | Referens verifierad mot \`component::light::common::field_white_description\`. |
| 11396 | `component::light::services::turn_on::fields::white::name` | White | Vitt | Vitt | Referens verifierad mot \`component::light::common::field_white_name\`. |
| 11397 | `component::light::services::turn_on::fields::xy_color::description` | Color in XY-format. A list of two decimal numbers between 0 and 1. | Färg i XY-format, (färgton och färgintensitet). En lista med två decimaltal mellan 0 och 1. | Färg i XY-format. En lista med två decimaltal mellan 0 och 1. | Synkroniserad med gemensam referensägare \`component::light::common::field_xy_color_description\`. |
| 11398 | `component::light::services::turn_on::fields::xy_color::name` | XY-color | XY-färg | XY-färg | Referens verifierad mot \`component::light::common::field_xy_color_name\`. |
| 11399 | `component::light::services::turn_on::name` | Turn on light | Tänd lampa | Tänd lampa | Oförändrad efter granskning. |
| 11400 | `component::reolink::entity::select::floodlight_mode::state::adaptive` | Adaptive | Anpassningsbar | Anpassningsbar | Oförändrad efter granskning. |
| 11401 | `component::reolink::entity::select::floodlight_mode::state::autoadaptive` | Auto adaptive | Automatiskt anpassningsbar | Automatiskt anpassningsbar | Oförändrad efter granskning. |
| 11402 | `component::ukraine_alarm::entity::binary_sensor::air::name` | Air | Luft | Luftlarm | HA-dokumentationen beskriver detta som larmtyp; Luft ensam är en ofullständig sensoretikett. |
| 11403 | `component::ukraine_alarm::entity::binary_sensor::artillery::name` | Artillery | Artilleri | Artillerilarm | Gör larmtypen tydlig i sensorlistan. |
| 11404 | `component::ukraine_alarm::entity::binary_sensor::chemical::name` | Chemical | Kemisk | Kemiskt larm | Kemisk ensam är en ofullständig adjektivform; etiketten avser en larmtyp. |
| 11405 | `component::ukraine_alarm::entity::binary_sensor::nuclear::name` | Nuclear | Kärnvapen | Kärnvapenlarm | Gör larmtypen tydlig i sensorlistan. |
| 11406 | `component::ukraine_alarm::entity::binary_sensor::unknown::name` | Unknown | Okänd | Okänd | Oförändrad efter granskning. |
| 11407 | `component::ukraine_alarm::entity::binary_sensor::urban_fights::name` | Urban fights | Strider i städer | Strider i städer | Oförändrad efter granskning. |
| 11408 | `component::solarlog::entity::sensor::alternator_loss::name` | Alternator loss | Växelriktarförlust | Växelriktarförlust | Oförändrad efter granskning. |
| 11409 | `component::solarlog::entity::sensor::capacity::name` | Capacity | Kapacitet | Kapacitet | Oförändrad efter granskning. |
| 11410 | `component::solarlog::entity::sensor::consumption_ac::name` | Consumption AC | AC-förbrukning | AC-förbrukning | Oförändrad efter granskning. |
| 11411 | `component::solarlog::entity::sensor::consumption_day::name` | Consumption day | Dagens förbrukning | Dagens förbrukning | Oförändrad efter granskning. |
| 11412 | `component::solarlog::entity::sensor::consumption_month::name` | Consumption month | Månadens förbrukning | Månadens förbrukning | Oförändrad efter granskning. |
| 11413 | `component::solarlog::entity::sensor::consumption_total::name` | Consumption total | Total förbrukning | Total förbrukning | Oförändrad efter granskning. |
| 11414 | `component::solarlog::entity::sensor::consumption_year::name` | Consumption year | Årets förbrukning | Årets förbrukning | Oförändrad efter granskning. |
| 11415 | `component::solarlog::entity::sensor::consumption_yesterday::name` | Consumption yesterday | Förbrukning i går | Förbrukning i går | Oförändrad efter granskning. |
| 11416 | `component::solarlog::entity::sensor::efficiency::name` | Efficiency | Verkningsgrad | Verkningsgrad | Oförändrad efter granskning. |
| 11417 | `component::solarlog::entity::sensor::last_update::name` | Last update | Senaste uppdatering | Senaste uppdatering | Oförändrad efter granskning. |
| 11418 | `component::solarlog::entity::sensor::power_ac::name` | Power AC | AC-effekt | AC-effekt | Oförändrad efter granskning. |
| 11419 | `component::solarlog::entity::sensor::power_available::name` | Power available | Tillgänglig effekt | Tillgänglig effekt | Oförändrad efter granskning. |
| 11420 | `component::solarlog::entity::sensor::power_dc::name` | Power DC | DC-effekt | DC-effekt | Oförändrad efter granskning. |
| 11421 | `component::solarlog::entity::sensor::total_power::name` | Installed peak power | Installerad toppeffekt | Installerad toppeffekt | Oförändrad efter granskning. |
| 11422 | `component::solarlog::entity::sensor::usage::name` | Usage | Användning | Användning | Oförändrad efter granskning. |
| 11423 | `component::solarlog::entity::sensor::voltage_ac::name` | Voltage AC | AC-spänning | AC-spänning | Oförändrad efter granskning. |
| 11424 | `component::solarlog::entity::sensor::voltage_dc::name` | Voltage DC | DC-spänning | DC-spänning | Oförändrad efter granskning. |
| 11425 | `component::solarlog::entity::sensor::yield_day::name` | Yield day | Dagens produktion | Dagens produktion | Oförändrad efter granskning. |
| 11426 | `component::solarlog::entity::sensor::yield_month::name` | Yield month | Månadens produktion | Månadens produktion | Oförändrad efter granskning. |
| 11427 | `component::solarlog::entity::sensor::yield_total::name` | Yield total | Total produktion | Total produktion | Oförändrad efter granskning. |
| 11428 | `component::solarlog::entity::sensor::yield_year::name` | Yield year | Årets produktion | Årets produktion | Oförändrad efter granskning. |
| 11429 | `component::solarlog::entity::sensor::yield_yesterday::name` | Yield yesterday | Gårdagens produktion | Gårdagens produktion | Oförändrad efter granskning. |
| 11430 | `component::rainforest_eagle::entity::sensor::meter_price::name` | Meter price | Mätarpris | Energipris | Den gamla nyckeln saknar aktiv källtext. Aktuell Rainforest Eagle-källa använder Energy price, liveöversatt Energipris. |
| 11431 | `component::rainforest_eagle::entity::sensor::power_demand::name` | Power demand | Effektbehov | Effektbehov | Oförändrad efter granskning. |
| 11432 | `component::rainforest_eagle::entity::sensor::total_energy_delivered::name` | Total energy delivered | Total levererad energi | Total levererad energi | Oförändrad efter granskning. |
| 11433 | `component::rainforest_eagle::entity::sensor::total_energy_received::name` | Total energy received | Total mottagen energi | Total mottagen energi | Oförändrad efter granskning. |
| 11434 | `component::roomba::entity::binary_sensor::bin_full::name` | Bin full | Behållaren är full | Behållaren är full | Oförändrad efter granskning. |
| 11435 | `component::juicenet::entity::number::amperage_limit::name` | Amperage limit | Gräns för strömstyrka | Gräns för strömstyrka | Äldre källväg; mappning/uppföljning beskrivs nedan. |
| 11436 | `component::juicenet::entity::sensor::charge_time::name` | Charge time | Laddningstid | Laddningstid | Äldre källväg; mappning/uppföljning beskrivs nedan. |
| 11437 | `component::juicenet::entity::sensor::energy_added::name` | Energy added | Tillförd energi | Tillförd energi | Äldre källväg; mappning/uppföljning beskrivs nedan. |

## Uppdaterade gemensamma ägare

| Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---|---|---|---|
| `component::light::common::field_color_temp_kelvin_description` | Färgtemperatur i Kelvin. | **Färgtemperatur i kelvin.** | Svensk löptext skriver enhetsnamnet kelvin med liten bokstav. |
| `component::light::common::field_flash_description` | Säg till lampan att blinka, kan vara antingen kort eller lång. | **Anger hur lampan ska blinka: kort eller lång blinkning.** | Gör fältbeskrivningen idiomatisk och tydlig utan att ändra kort/lång-värdena. |
| `component::light::common::field_hs_color_description` | Färg i hue/sat-format. En lista med två heltal. Hue (nyans) är 0–360 och sat (mättnad) är 0–100. | **Färg i nyans-/mättnadsformat. En lista med två heltal: nyans 0–360 och mättnad 0–100.** | Ersätter onödig engelska med etablerade svenska facktermer och bevarar intervallen. |
| `component::light::common::field_hs_color_name` | Nyans-/mättnadsfärg | **Nyans och mättnad** | Beskriver de två värdena i HS-paret tydligare. |
| `component::light::common::field_transition_description` | Varaktighet det tar att komma till nästa tillstånd. | **Tiden det tar att nå nästa tillstånd.** | Korrigerar en oidiomatisk formulering. |
| `component::light::common::field_xy_color_description` | Färg i XY-format, (färgton och färgintensitet). En lista med två decimaltal mellan 0 och 1. | **Färg i XY-format. En lista med två decimaltal mellan 0 och 1.** | Tar bort en missvisande parentetisk förklaring som inte finns i källan och inte beskriver XY-värdena korrekt. |

## Källvägar utan aktivt blad och uppföljning

- De fyra äldre `light`-raderna för `color_temp` beskriver mireds. De har ingen exakt motsvarighet i aktuell servicekälla, som nu använder `color_temp_kelvin`; miredvärden ska inte felaktigt likställas med kelvin. De två beskrivningsraderna för Kelvin har mappats och synkroniserats med den aktiva kelvinparametern; namntexterna är redan `Färgtemperatur`.
- `component::rainforest_eagle::entity::sensor::meter_price::name` saknar aktuell källrad. Koden använder nu `energy_price` med källtexten “Energy price”; den äldre Lokalise-raden korrigerades till samma svenska `Energipris`. [Aktuell Home Assistant-källtext](https://github.com/home-assistant/core/blob/7c74666feee00510df9b690fd6bcbdc5cc40e700/homeassistant/components/rainforest_eagle/strings.json).
- De tre `juicenet`-raderna har ingen aktuell integration eller exakt aktiv ersättningsnyckel i denna Core-revision. Deras nuvarande svenska texter behölls och de står kvar som historiska uppföljningar.
- Ukraina-larmens namn tydliggjordes som larmtyper: `Luftlarm`, `Artillerilarm`, `Kemiskt larm`, `Kärnvapenlarm`. Home Assistant beskriver dessa fält som separata larmtyper och endast luftlarmet använder röd/gul nivå; se [integrationsdokumentationen](https://www.home-assistant.io/integrations/ukraine_alarm/).


## Terminologi, stavning och verktyg

- `Teal` översattes till **Blågrön** enligt befintlig Svensk-FOSS-term för samma färgterm (granskad post för Sticky i `tools/swedish-foss-terminology/reviewed/data/sticky.jsonl`).
- De delade ljusfältens HS- och XY-beskrivningar jämfördes med aktuell Core-källa: HS beskriver nyans 0–360 och mättnad 0–100; XY anger två decimaltal 0–1. Den felaktiga parentesen om ”färgton och färgintensitet” togs bort.
- `svlang skrivregler`: inga fynd. `svlang svengelska`: inga fynd. Hunspell-SV: inga okända ord bland måltexterna. **Arsin** och böjningsformer finns redan i Hunspell-SV efter den tidigare granskningen; denna batch gav inga ytterligare belagda ord att lägga till.


## TM och verifiering

- Kanonisk Home Assistant-TMX uppdaterades med 120 rader från intervallet och 7 verifierade ägare/aktuella ägarnycklar (127 poster totalt i manifestet). Validerarens historiska statusmappning rättades: äldre `review-status` och kompatibla äldre statusvärden godtas nu utan att metadata skrivs om. Riktade tester: 12/12 passerade. TMX-validering och SHA redovisas i statusfilen.
- Alla 120 mål är ifyllda. Pluralposter 0; platshållaravvikelser 0; tidigare rapporttäckning 120/120. Referenser 55/55 matchar sina liveägare.
- Lokalise innehåll är sparat och återläst. `is_reviewed`-flaggan kan inte sättas med rollen som används (tidigare HTTP 403); textvärdena är ändå sparade.


Nästa position: **11438**. Core-granskningen fortsätter.
