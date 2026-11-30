# Home Assistant Core, batch 112: position 14078–14197

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 93 direkta källmatchningar, 15 referenser och 12 poster utan aktiv källväg. Tio historiska nycklar fanns i tidigare rapporter; två äldre UPB-nycklar mappades till redan granskade aktiva `blink_rate`-nycklar. En aktiv nyckel hade tidigare fullnyckelgranskats.

Tolv rättelser sparades och API-lästes tillbaka. 96 av de 108 aktiva värdena behölls. Alla 15 aliasreferenser matchar sina elva ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd; naturlighetspoängen var 10,0/10. Hunspell-SV kompletterades med autolåsning och Core-termerna NVR, Lockguard, Protect-instans, SmartCam, UPB-scen, VelbusLink, ViCare-läge, Viessmann och Vizio; 20 tester passerade, commit `5caac21`. Kvarvarande Hunspell-flaggor gäller kodidentifierare, engelska UI-termer och modellbeteckningar. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 14078. `component::unifiprotect::services::add_doorbell_text::description`
- Engelska: Adds a new custom message for doorbells.
- Befintlig svenska: Lägger till ett nytt anpassat meddelande för dörrklockor.
- Granskad svenska: Lägger till ett anpassat meddelande bland de texter som kan visas på dörrklockorna.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Home Assistants actionsida anger att meddelandet läggs i en lista och väljs separat på dörrklockan; formuleringen förebygger att åtgärden uppfattas som direkt visning.

### 14079. `component::unifiprotect::services::add_doorbell_text::fields::device_id::description`
- Engelska: Any device from the UniFi Protect instance you want to change. In case you have multiple Protect instances.
- Befintlig svenska: En enhet från den UniFi Protect-instans som du vill ändra. Används om du har flera Protect-instanser.
- Granskad svenska: En enhet från den UniFi Protect-instans som du vill ändra. Används om du har flera Protect-instanser.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14080. `component::unifiprotect::services::add_doorbell_text::fields::device_id::name`
- Engelska: UniFi Protect NVR
- Befintlig svenska: UniFi Protect NVR
- Granskad svenska: UniFi Protect NVR
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14081. `component::unifiprotect::services::add_doorbell_text::fields::message::description`
- Engelska: New custom message to add. Must be less than 30 characters.
- Befintlig svenska: Nytt meddelande att lägga till. Måste vara färre än 30 tecken.
- Granskad svenska: Nytt meddelande att lägga till. Måste vara färre än 30 tecken.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14082. `component::unifiprotect::services::add_doorbell_text::fields::message::name`
- Engelska: Custom message
- Befintlig svenska: Anpassat meddelande
- Granskad svenska: Anpassat meddelande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14083. `component::unifiprotect::services::add_doorbell_text::name`
- Engelska: Add doorbell text
- Befintlig svenska: Lägg till text för dörrklockan
- Granskad svenska: Lägg till meddelande för dörrklockor
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Anpassar etiketten till att meddelandet blir tillgängligt för dörrklockorna i instansen.

### 14084. `component::unifiprotect::services::remove_doorbell_text::description`
- Engelska: Removes an existing custom message for doorbells.
- Befintlig svenska: Tar bort ett befintligt anpassat meddelande för dörrklockor.
- Granskad svenska: Tar bort ett befintligt anpassat meddelande för dörrklockor.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14085. `component::unifiprotect::services::remove_doorbell_text::fields::device_id::description`
- Engelska: Any device from the UniFi Protect instance you want to change. In case you have multiple Protect instances.
- Befintlig svenska: En enhet från den UniFi Protect-instans som du vill ändra. Används om du har flera Protect-instanser.
- Granskad svenska: En enhet från den UniFi Protect-instans som du vill ändra. Används om du har flera Protect-instanser.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14086. `component::unifiprotect::services::remove_doorbell_text::fields::device_id::name`
- Engelska: UniFi Protect NVR
- Befintlig svenska: UniFi Protect NVR
- Granskad svenska: UniFi Protect NVR
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14087. `component::unifiprotect::services::remove_doorbell_text::fields::message::description`
- Engelska: Existing custom message to remove.
- Befintlig svenska: Ett befintligt anpassat meddelande som ska tas bort.
- Granskad svenska: Ett befintligt anpassat meddelande som ska tas bort.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14088. `component::unifiprotect::services::remove_doorbell_text::fields::message::name`
- Engelska: Custom message
- Befintlig svenska: Anpassat meddelande
- Granskad svenska: Anpassat meddelande
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14089. `component::unifiprotect::services::remove_doorbell_text::name`
- Engelska: Remove doorbell text
- Befintlig svenska: Ta bort text för dörrklockan
- Granskad svenska: Ta bort meddelande för dörrklockor
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder samma benämning som åtgärden för att lägga till meddelandet.

### 14090. `component::unifiprotect::services::set_chime_paired_doorbells::description`
- Engelska: Pairs doorbell(s) with a smart chime.
- Befintlig svenska: Para ihop dörrklockor med en smart ringklocka.
- Granskad svenska: Para ihop dörrklockor med en smart ringklocka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14091. `component::unifiprotect::services::set_chime_paired_doorbells::fields::device_id::description`
- Engelska: The chimes to link to the doorbells.
- Befintlig svenska: Ringklockor som ska länkas ihop med dörrklockorna.
- Granskad svenska: Ringklockor som ska kopplas till dörrklockorna.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar den oidiomatiska konstruktionen ”länkas ihop” och beskriver kopplingen mellan chime och dörrklockor.

### 14092. `component::unifiprotect::services::set_chime_paired_doorbells::fields::device_id::name`
- Engelska: Chime
- Befintlig svenska: Ringklocka
- Granskad svenska: Ringklocka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14093. `component::unifiprotect::services::set_chime_paired_doorbells::fields::doorbells::description`
- Engelska: The doorbells to link to the chime.
- Befintlig svenska: Dörrklockorna som ska länkas till ringklockan.
- Granskad svenska: Dörrklockor som ska kopplas till ringklockan.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör fältbeskrivningen parallell med beskrivningen av ringklockorna.

### 14094. `component::unifiprotect::services::set_chime_paired_doorbells::fields::doorbells::name`
- Engelska: Doorbells
- Befintlig svenska: Dörrklockor
- Granskad svenska: Dörrklockor
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14095. `component::unifiprotect::services::set_chime_paired_doorbells::name`
- Engelska: Set chime paired doorbells
- Befintlig svenska: Ställ in parade dörrklockor
- Granskad svenska: Koppla dörrklockor till ringklockan
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar en oklar etikett; Home Assistants dokumentation visar att åtgärden kopplar valda dörrklockor till en smart ringklocka.

### 14096. `component::upb::services::light_blink::description`
- Engelska: Blinks a light.
- Befintlig svenska: Får en lampa att blinka.
- Granskad svenska: Får en lampa att blinka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14099. `component::upb::services::light_blink::name`
- Engelska: Blink light
- Befintlig svenska: Låt lampan blinka
- Granskad svenska: Låt lampan blinka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14100. `component::upb::services::light_fade_start::description`
- Engelska: Starts fading a light either up or down from current brightness.
- Befintlig svenska: Börjar tona upp eller ned en lampa från den aktuella ljusstyrkan.
- Granskad svenska: Börjar tona upp eller ned en lampa från den aktuella ljusstyrkan.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14101. `component::upb::services::light_fade_start::fields::brightness::description`
- Engelska: Number indicating brightness, where 0 turns the light off, 1 is the minimum brightness and 255 is the maximum brightness.
- Befintlig svenska: Tal som anger ljusstyrka, där 0 släcker ljuset, 1 är lägsta ljusstyrka och 255 är högsta ljusstyrka.
- Granskad svenska: Tal som anger ljusstyrka, där 0 släcker ljuset, 1 är lägsta ljusstyrka och 255 är högsta ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14102. `component::upb::services::light_fade_start::fields::brightness::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14103. `component::upb::services::light_fade_start::fields::brightness_pct::description`
- Engelska: Number indicating percentage of full brightness, where 0 turns the light off, 1 is the minimum brightness and 100 is the maximum brightness.
- Befintlig svenska: Tal som anger procent av full ljusstyrka, där 0 släcker ljuset, 1 är lägsta ljusstyrka och 100 är högsta ljusstyrka.
- Granskad svenska: Tal som anger procent av full ljusstyrka, där 0 släcker ljuset, 1 är lägsta ljusstyrka och 100 är högsta ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14104. `component::upb::services::light_fade_start::fields::brightness_pct::name`
- Engelska: Brightness percentage
- Befintlig svenska: Ljusstyrka i procent
- Granskad svenska: Ljusstyrka i procent
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14105. `component::upb::services::light_fade_start::fields::rate::description`
- Engelska: Rate for light to transition to new brightness.
- Befintlig svenska: Hastighet med vilken ljuset övergår till den nya ljusstyrkan.
- Granskad svenska: Hastighet med vilken ljuset övergår till den nya ljusstyrkan.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14106. `component::upb::services::light_fade_start::fields::rate::name`
- Engelska: Rate
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 14107. `component::upb::services::light_fade_start::name`
- Engelska: Start light fade
- Befintlig svenska: Börja tona ljuset
- Granskad svenska: Börja tona ljuset
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14108. `component::upb::services::light_fade_stop::description`
- Engelska: Stops a light fade.
- Befintlig svenska: Stoppar en pågående ljustoning.
- Granskad svenska: Stoppar en pågående ljustoning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14109. `component::upb::services::light_fade_stop::name`
- Engelska: Stop light fade
- Befintlig svenska: Stoppa ljustoningen
- Granskad svenska: Stoppa ljustoningen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14110. `component::upb::services::link_blink::description`
- Engelska: Blinks a link.
- Befintlig svenska: Får en länk att blinka.
- Granskad svenska: Får en länk att blinka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14111. `component::upb::services::link_blink::fields::blink_rate::description`
- Engelska: Amount of time that the link flashes on.
- Befintlig svenska: Hur länge länken lyser vid varje blinkning.
- Granskad svenska: Hur länge länken lyser vid varje blinkning.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14112. `component::upb::services::link_blink::fields::blink_rate::name`
- Engelska: Blink rate
- Befintlig svenska: Blinkhastighet
- Granskad svenska: Blinkhastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14113. `component::upb::services::link_blink::name`
- Engelska: Blink link
- Befintlig svenska: Låt länken blinka
- Granskad svenska: Låt länken blinka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14114. `component::upb::services::link_deactivate::description`
- Engelska: Deactivates a UPB scene.
- Befintlig svenska: Inaktiverar en UPB-scen.
- Granskad svenska: Inaktiverar en UPB-scen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14115. `component::upb::services::link_deactivate::name`
- Engelska: Deactivate link
- Befintlig svenska: Inaktivera länk
- Granskad svenska: Inaktivera länk
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14116. `component::upb::services::link_fade_start::description`
- Engelska: Starts fading a link either up or down from current brightness.
- Befintlig svenska: Börjar tona upp eller ned en länk från den aktuella ljusstyrkan.
- Granskad svenska: Börjar tona upp eller ned en länk från den aktuella ljusstyrkan.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14117. `component::upb::services::link_fade_start::fields::brightness::description`
- Engelska: Number indicating brightness, where 0 turns the scene off, 1 is the minimum brightness and 255 is the maximum brightness.
- Befintlig svenska: Tal som anger ljusstyrka, där 0 stänger av scenen, 1 är lägsta ljusstyrka och 255 är högsta ljusstyrka.
- Granskad svenska: Tal som anger ljusstyrka, där 0 stänger av scenen, 1 är lägsta ljusstyrka och 255 är högsta ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14118. `component::upb::services::link_fade_start::fields::brightness::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14119. `component::upb::services::link_fade_start::fields::brightness_pct::description`
- Engelska: Number indicating percentage of full brightness, where 0 turns the scene off, 1 is the minimum brightness and 100 is the maximum brightness.
- Befintlig svenska: Tal som anger procent av full ljusstyrka, där 0 släcker scenen, 1 är lägsta ljusstyrka och 100 är högsta ljusstyrka.
- Granskad svenska: Tal som anger procent av full ljusstyrka, där 0 släcker scenen, 1 är lägsta ljusstyrka och 100 är högsta ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14120. `component::upb::services::link_fade_start::fields::brightness_pct::name`
- Engelska: Brightness percentage
- Befintlig svenska: Ljusstyrka i procent
- Granskad svenska: Ljusstyrka i procent
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14121. `component::upb::services::link_fade_start::fields::rate::description`
- Engelska: Amount of time for scene to transition to new brightness.
- Befintlig svenska: Hur lång tid det tar för scenen att övergå till ny ljusstyrka.
- Granskad svenska: Hur lång tid det tar för scenen att övergå till ny ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14122. `component::upb::services::link_fade_start::fields::rate::name`
- Engelska: Rate
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14123. `component::upb::services::link_fade_start::name`
- Engelska: Start link fade
- Befintlig svenska: Börja tona länken
- Granskad svenska: Börja tona länken
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14124. `component::upb::services::link_fade_stop::description`
- Engelska: Stops a link fade.
- Befintlig svenska: Stoppar en länktoning.
- Granskad svenska: Stoppar en länktoning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14125. `component::upb::services::link_fade_stop::name`
- Engelska: Stop link fade
- Befintlig svenska: Stoppa länktoningen
- Granskad svenska: Stoppa länktoningen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14126. `component::upb::services::link_goto::description`
- Engelska: Set scene to brightness.
- Befintlig svenska: Ställ in scenens ljusstyrka.
- Granskad svenska: Ställ in scenens ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14127. `component::upb::services::link_goto::fields::brightness::description`
- Engelska: Number indicating brightness, where 0 turns the scene off, 1 is the minimum brightness and 255 is the maximum brightness.
- Befintlig svenska: Tal som anger ljusstyrka, där 0 stänger av scenen, 1 är lägsta ljusstyrka och 255 är högsta ljusstyrka.
- Granskad svenska: Tal som anger ljusstyrka, där 0 stänger av scenen, 1 är lägsta ljusstyrka och 255 är högsta ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14128. `component::upb::services::link_goto::fields::brightness::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14129. `component::upb::services::link_goto::fields::brightness_pct::description`
- Engelska: Number indicating percentage of full brightness, where 0 turns the scene off, 1 is the minimum brightness and 100 is the maximum brightness.
- Befintlig svenska: Tal som anger procent av full ljusstyrka, där 0 släcker scenen, 1 är lägsta ljusstyrka och 100 är högsta ljusstyrka.
- Granskad svenska: Tal som anger procent av full ljusstyrka, där 0 släcker scenen, 1 är lägsta ljusstyrka och 100 är högsta ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14130. `component::upb::services::link_goto::fields::brightness_pct::name`
- Engelska: Brightness percentage
- Befintlig svenska: Ljusstyrka i procent
- Granskad svenska: Ljusstyrka i procent
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14131. `component::upb::services::link_goto::fields::rate::description`
- Engelska: Amount of time for scene to transition to new brightness.
- Befintlig svenska: Hur lång tid det tar för scenen att övergå till ny ljusstyrka.
- Granskad svenska: Hur lång tid det tar för scenen att övergå till ny ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14132. `component::upb::services::link_goto::fields::rate::name`
- Engelska: Rate
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14133. `component::upb::services::link_goto::name`
- Engelska: Go to link
- Befintlig svenska: Gå till länk
- Granskad svenska: Gå till länk
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14134. `component::utility_meter::services::calibrate::description`
- Engelska: Calibrates a utility meter sensor.
- Befintlig svenska: Kalibrerar en förbrukningsmätare.
- Granskad svenska: Kalibrerar en förbrukningsmätare.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14135. `component::utility_meter::services::calibrate::fields::value::description`
- Engelska: Value to which set the meter.
- Befintlig svenska: Värde som mätaren ska ställas in på.
- Granskad svenska: Värde som mätaren ska ställas in på.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14136. `component::utility_meter::services::calibrate::fields::value::name`
- Engelska: Value
- Befintlig svenska: Värde
- Granskad svenska: Värde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14137. `component::utility_meter::services::calibrate::name`
- Engelska: Calibrate
- Befintlig svenska: Kalibrera
- Granskad svenska: Kalibrera
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14138. `component::utility_meter::services::reset::description`
- Engelska: Resets all counters of a utility meter.
- Befintlig svenska: Nollställer alla räknare i en förbrukningsmätare.
- Granskad svenska: Nollställer alla räknare i en förbrukningsmätare.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14139. `component::utility_meter::services::reset::name`
- Engelska: Reset
- Befintlig svenska: Nollställ
- Granskad svenska: Nollställ
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14140. `component::vallox::services::set_profile_fan_speed_away::description`
- Engelska: Sets the fan speed of the Away profile.
- Befintlig svenska: Ställer in fläkthastigheten för Borta-profilen.
- Granskad svenska: Ställer in fläkthastigheten för Borta-profilen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14141. `component::vallox::services::set_profile_fan_speed_away::fields::fan_speed::description`
- Engelska: Relative speed of the built-in fans.
- Befintlig svenska: Relativ hastighet för de inbyggda fläktarna.
- Granskad svenska: Relativ hastighet för de inbyggda fläktarna.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14142. `component::vallox::services::set_profile_fan_speed_away::fields::fan_speed::name`
- Engelska: Fan speed
- Befintlig svenska: Fläkthastighet
- Granskad svenska: Fläkthastighet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14143. `component::vallox::services::set_profile_fan_speed_away::name`
- Engelska: Set profile fan speed away
- Befintlig svenska: Ställ in fläkthastigheten för Borta-profilen
- Granskad svenska: Ställ in fläkthastigheten för Borta-profilen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14144. `component::vallox::services::set_profile_fan_speed_boost::description`
- Engelska: Sets the fan speed of the Boost profile.
- Befintlig svenska: Ställer in fläkthastigheten för Boost-profilen.
- Granskad svenska: Ställer in fläkthastigheten för Boost-profilen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14145. `component::vallox::services::set_profile_fan_speed_boost::fields::fan_speed::description`
- Engelska: Relative speed of the built-in fans.
- Befintlig svenska: Relativ hastighet för de inbyggda fläktarna.
- Granskad svenska: Relativ hastighet för de inbyggda fläktarna.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14146. `component::vallox::services::set_profile_fan_speed_boost::fields::fan_speed::name`
- Engelska: Fan speed
- Befintlig svenska: Fläkthastighet
- Granskad svenska: Fläkthastighet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14147. `component::vallox::services::set_profile_fan_speed_boost::name`
- Engelska: Set profile fan speed boost
- Befintlig svenska: Ställ in fläkthastigheten för Boost-profilen
- Granskad svenska: Ställ in fläkthastigheten för Boost-profilen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14148. `component::vallox::services::set_profile_fan_speed_home::description`
- Engelska: Sets the fan speed of the Home profile.
- Befintlig svenska: Ställer in fläkthastigheten för Hemma-profilen.
- Granskad svenska: Ställer in fläkthastigheten för Hemma-profilen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14149. `component::vallox::services::set_profile_fan_speed_home::fields::fan_speed::description`
- Engelska: Relative speed of the built-in fans.
- Befintlig svenska: Relativ hastighet för de inbyggda fläktarna.
- Granskad svenska: Relativ hastighet för de inbyggda fläktarna.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14150. `component::vallox::services::set_profile_fan_speed_home::fields::fan_speed::name`
- Engelska: Fan speed
- Befintlig svenska: Fläkthastighet
- Granskad svenska: Fläkthastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14151. `component::vallox::services::set_profile_fan_speed_home::name`
- Engelska: Set profile fan speed home
- Befintlig svenska: Ställ in fläkthastigheten för Hemma-profilen
- Granskad svenska: Ställ in fläkthastigheten för Hemma-profilen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14152. `component::velbus::services::clear_cache::description`
- Engelska: Clears the Velbus cache and then starts a new scan.
- Befintlig svenska: Rensar cachen för Velbus och startar sedan en ny skanning.
- Granskad svenska: Rensar cachen för Velbus och startar sedan en ny skanning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14153. `component::velbus::services::clear_cache::fields::address::description`
- Engelska: The module address in decimal format, if this is provided we only clear this module, if nothing is provided we clear the whole cache directory (all modules) The decimal addresses are displayed in front of the modules listed at the integration page.
- Befintlig svenska: Modulens adress i decimalformat. Om den anges rensas endast denna modul. Om inget anges rensas hela cachekatalogen (alla moduler). Decimaladresserna visas framför modulerna på integrationssidan.
- Granskad svenska: Modulens adress i decimalformat. Om den anges rensas endast denna modul. Om inget anges rensas hela cachekatalogen (alla moduler). Decimaladresserna visas framför modulerna på integrationssidan.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14154. `component::velbus::services::clear_cache::fields::address::name`
- Engelska: Address
- Befintlig svenska: Adress
- Granskad svenska: Adress
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14157. `component::velbus::services::clear_cache::name`
- Engelska: Clear cache
- Befintlig svenska: Rensa cache
- Granskad svenska: Rensa cache
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14158. `component::velbus::services::scan::description`
- Engelska: Scans the Velbus modules, this will be needed if you see unknown module warnings in the logs, or when you added new modules.
- Befintlig svenska: Skannar Velbus-modulerna. Det behövs om du ser varningar för okända moduler i loggarna eller har lagt till nya moduler.
- Granskad svenska: Skannar Velbus-modulerna. Det behövs om du ser varningar för okända moduler i loggarna eller har lagt till nya moduler.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14161. `component::velbus::services::scan::name`
- Engelska: Scan
- Befintlig svenska: Skanna
- Granskad svenska: Skanna
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14162. `component::velbus::services::set_memo_text::description`
- Engelska: Sets the memo text to the display of modules like VMBGPO, VMBGPOD. Be sure the pages of the modules are configured to display the memo text.
- Befintlig svenska: Ställer in PM-texten på displayen för moduler som VMBGPO och VMBGPOD. Se till att modulsidorna är konfigurerade för att visa PM-texten.
- Granskad svenska: Ställer in texten som visas på moduler som VMBGPO och VMBGPOD. Se till att modulsidorna är konfigurerade för att visa anteckningstexten.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den tvetydiga förkortningen PM-text. Velbus och tidigare HA-TM använder anteckningstext för memo text.

### 14163. `component::velbus::services::set_memo_text::fields::address::description`
- Engelska: The module address in decimal format. The decimal addresses are displayed in front of the modules listed at the integration page.
- Befintlig svenska: Modulens adress i decimalformat. Decimaladresserna visas framför de moduler som listas på integrationssidan.
- Granskad svenska: Modulens adress i decimalformat. Decimaladresserna visas framför de moduler som listas på integrationssidan.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14164. `component::velbus::services::set_memo_text::fields::address::name`
- Engelska: Address
- Befintlig svenska: Adress
- Granskad svenska: Adress
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14167. `component::velbus::services::set_memo_text::fields::memo_text::description`
- Engelska: The actual text to be displayed. Text is limited to 64 characters.
- Befintlig svenska: Den faktiska text som ska visas. Texten är begränsad till 64 tecken.
- Granskad svenska: Texten som ska visas. Högst 64 tecken.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort den onödiga förstärkningen ”faktiska” och gör gränsen mer lättläst.

### 14168. `component::velbus::services::set_memo_text::fields::memo_text::name`
- Engelska: Memo text
- Befintlig svenska: PM-text
- Granskad svenska: Anteckningstext
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer etablerad formulering i HA-TM för Velbus-funktionen.

### 14169. `component::velbus::services::set_memo_text::name`
- Engelska: Set memo text
- Befintlig svenska: Ange PM-text
- Granskad svenska: Ange anteckningstext
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Synkar åtgärdsnamnet med fältetiketten och tidigare HA-terminologi.

### 14170. `component::velbus::services::sync_clock::description`
- Engelska: Syncs the clock of the Velbus modules to the Home Assistant clock, this is the same as the 'sync clock' from VelbusLink.
- Befintlig svenska: Synkroniserar Velbus-modulernas klocka med Home Assistant-klockan. Detta är samma som ”sync clock” från VelbusLink.
- Granskad svenska: Synkroniserar Velbus-modulernas klocka med Home Assistant-klockan. Detta är samma som ”sync clock” från VelbusLink.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14173. `component::velbus::services::sync_clock::name`
- Engelska: Sync clock
- Befintlig svenska: Synkronisera klockan
- Granskad svenska: Synkronisera klockan
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14176. `component::verisure::services::capture_smartcam::description`
- Engelska: Captures a new image from a Verisure SmartCam.
- Befintlig svenska: Tar en ny bild från en Verisure SmartCam.
- Granskad svenska: Tar en ny bild från en Verisure SmartCam.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14177. `component::verisure::services::capture_smartcam::name`
- Engelska: Capture SmartCam image
- Befintlig svenska: Ta en SmartCam-bild
- Granskad svenska: Ta en bild med SmartCam
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör åtgärdsnamnet idiomatiskt på svenska.

### 14178. `component::verisure::services::disable_autolock::description`
- Engelska: Disables autolock of a Verisure Lockguard Smartlock.
- Befintlig svenska: Inaktiverar autolåsning för ett Verisure Lockguard Smartlock.
- Granskad svenska: Inaktiverar autolåsning för ett Verisure Lockguard Smartlock.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14179. `component::verisure::services::disable_autolock::name`
- Engelska: Disable autolock
- Befintlig svenska: Inaktivera autolåsning
- Granskad svenska: Inaktivera autolåsning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14180. `component::verisure::services::enable_autolock::description`
- Engelska: Enables autolock of a Verisure Lockguard Smartlock.
- Befintlig svenska: Aktiverar autolåsning för ett Verisure Lockguard Smartlock.
- Granskad svenska: Aktiverar autolåsning för ett Verisure Lockguard Smartlock.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14181. `component::verisure::services::enable_autolock::name`
- Engelska: Enable autolock
- Befintlig svenska: Aktivera autolåsning
- Granskad svenska: Aktivera autolåsning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14182. `component::vesync::services::update_devices::description`
- Engelska: Adds new VeSync devices to Home Assistant.
- Befintlig svenska: Lägger till nya VeSync-enheter i Home Assistant.
- Granskad svenska: Lägger till nya VeSync-enheter i Home Assistant.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14183. `component::vesync::services::update_devices::name`
- Engelska: Update devices
- Befintlig svenska: Uppdatera enheter
- Granskad svenska: Uppdatera enheter
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14184. `component::vicare::services::set_vicare_mode::description`
- Engelska: Sets the mode of the climate device as defined by Viessmann.
- Befintlig svenska: Ställer in klimatenhetens läge som definierats av Viessmann.
- Granskad svenska: Ställer in klimatenhetens läge som definierats av Viessmann.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14185. `component::vicare::services::set_vicare_mode::fields::vicare_mode::description`
- Engelska: For supported values, see the `vicare_modes` attribute of the climate entity.
- Befintlig svenska: För värden som stöds, se attributet `vicare_modes` för klimatentiteten.
- Granskad svenska: För värden som stöds, se attributet `vicare_modes` för klimatentiteten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14186. `component::vicare::services::set_vicare_mode::fields::vicare_mode::name`
- Engelska: ViCare mode
- Befintlig svenska: ViCare-läge
- Granskad svenska: ViCare-läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14187. `component::vicare::services::set_vicare_mode::name`
- Engelska: Set ViCare mode
- Befintlig svenska: Ställ in ViCare-läge
- Granskad svenska: Ställ in ViCare-läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14188. `component::vizio::services::update_setting::description`
- Engelska: Updates the value of a setting on a Vizio media player device.
- Befintlig svenska: Uppdaterar värdet för en inställning på en Vizio-mediaspelarenhet.
- Granskad svenska: Uppdaterar värdet för en inställning på en Vizio-mediaspelare.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Minskar en svårhanterlig nominal sammansättning utan att ändra betydelsen.

### 14189. `component::vizio::services::update_setting::fields::new_value::description`
- Engelska: The new value for the setting.
- Befintlig svenska: Inställningens nya värde.
- Granskad svenska: Inställningens nya värde.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14190. `component::vizio::services::update_setting::fields::new_value::name`
- Engelska: New value
- Befintlig svenska: Nytt värde
- Granskad svenska: Nytt värde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14191. `component::vizio::services::update_setting::fields::setting_name::description`
- Engelska: The name of the setting to be changed. Available settings for a given setting_type are listed in the '[setting_type]_settings' property.
- Befintlig svenska: Namnet på den inställning som ska ändras. Tillgängliga inställningar för en viss `setting_type` listas i egenskapen `[setting_type]_settings`.
- Granskad svenska: Namnet på den inställning som ska ändras. Tillgängliga inställningar för en viss `setting_type` listas i egenskapen `[setting_type]_settings`.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14192. `component::vizio::services::update_setting::fields::setting_name::name`
- Engelska: Setting name
- Befintlig svenska: Inställningens namn
- Granskad svenska: Inställningens namn
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14193. `component::vizio::services::update_setting::fields::setting_type::description`
- Engelska: The type of setting to be changed. Available types are listed in the 'setting_types' property.
- Befintlig svenska: Typ av inställning som ska ändras. Tillgängliga typer listas i egenskapen `setting_types`.
- Granskad svenska: Typ av inställning som ska ändras. Tillgängliga typer listas i egenskapen `setting_types`.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14194. `component::vizio::services::update_setting::fields::setting_type::name`
- Engelska: Setting type
- Befintlig svenska: Typ av inställning
- Granskad svenska: Typ av inställning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14195. `component::vizio::services::update_setting::name`
- Engelska: Update setting
- Befintlig svenska: Uppdatera inställning
- Granskad svenska: Uppdatera inställning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14196. `component::time::services::set_value::description`
- Engelska: Sets the value of a time entity.
- Befintlig svenska: Ställer in värdet för en tidsentitet.
- Granskad svenska: Ställer in värdet för en tidsentitet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14197. `component::time::services::set_value::fields::time::description`
- Engelska: The time to set.
- Befintlig svenska: Tiden som ska ställas in.
- Granskad svenska: Tiden som ska ställas in.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 14097: `component::upb::services::light_blink::fields::rate::description` — `Amount of time that the link flashes on.` → `Hur lång tid som länken blinkar.`. Den äldre `rate`-nyckeln saknar aktiv leaf; efterföljaren `component::upb::services::light_blink::fields::blink_rate::description` granskades redan i `2026-11-29-reviewed-core-77177-77296.md`. Den gamla Lokalise-posten lämnades orörd.
- Position 14098: `component::upb::services::light_blink::fields::rate::name` — `Rate` → `Hastighet`. Den äldre `rate`-nyckeln saknar aktiv leaf; efterföljaren `component::upb::services::light_blink::fields::blink_rate::name` granskades redan i `2026-11-29-reviewed-core-77177-77296.md`. Den gamla Lokalise-posten lämnades orörd.
- Position 14155: `component::velbus::services::clear_cache::fields::interface::description` — `The Velbus interface to send the command to, this will be the same value as used during configuration.` → `Velbus-gränssnittet som kommandot ska skickas till. Detta är samma värde som används under konfigurationen.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 14156: `component::velbus::services::clear_cache::fields::interface::name` — `Interface` → `Gränssnitt`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 14159: `component::velbus::services::scan::fields::interface::description` — `The Velbus interface to send the command to, this will be the same value as used during configuration.` → `Velbus-gränssnittet som kommandot ska skickas till. Detta är samma värde som används under konfigurationen.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 14160: `component::velbus::services::scan::fields::interface::name` — `Interface` → `Gränssnitt`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 14165: `component::velbus::services::set_memo_text::fields::interface::description` — `The Velbus interface to send the command to, this will be the same value as used during configuration.` → `Velbus-gränssnittet som kommandot ska skickas till. Detta är samma värde som används under konfigurationen.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 14166: `component::velbus::services::set_memo_text::fields::interface::name` — `Interface` → `Gränssnitt`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 14171: `component::velbus::services::sync_clock::fields::interface::description` — `The Velbus interface to send the command to, this will be the same value as used during configuration.` → `Velbus-gränssnittet som kommandot ska skickas till. Detta är samma värde som används under konfigurationen.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 14172: `component::velbus::services::sync_clock::fields::interface::name` — `Interface` → `Gränssnitt`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 14174: `component::velux::services::reboot_gateway::description` — `Reboots the KLF200 Gateway` → `Startar om KLF200-gatewayen.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 14175: `component::velux::services::reboot_gateway::name` — `Reboot gateway` → `Starta om gatewayen`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Referensvärden synkades automatiskt med sina ägare.

## TMX och fortsatt status

TMX: 54036 poster (75 nya och 45 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `da792f87b22174fc1c03c0448b6e11bbb509dbacb558200e1c1b1329923342ec`.

Nästa position: **14198**. Core-granskningen fortsätter; omfattningen är inte färdig.
