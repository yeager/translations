# Home Assistant Core, batch 97: position 12278–12397

## Omfattning och verifiering

120 Lokalise-rader kontrollerades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Batchen innehåller 96 direkta källmatchningar, 14 referenser och 10 äldre LCN-nycklar utan aktiv sträng i Core. Samtliga tio saknade källvägar finns redan i full-core missing-audit från 2026-11-25. Totalt 15 nycklar hade tidigare rapporttäckning; resterande 105 aktiva rader saknade tidigare fullnyckelgranskning.

24 ändringar sparades i Lokalise och lästes tillbaka via API. 86 aktuella värden behölls. Alla 14 referenser matchar efter livekontroll sina 10 ägare på engelska och svenska. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` utan fynd. Hunspell-sv har fått de saknade LCN-/LIFX-termerna och källbelagda produkt-/effektnamnen; alla aktiva målsträngar godkänns och testsviten passerade 20/20. Ordlistans ändringar är pushade i commit `45baaee`; ingen release skapades.

## Aktuella nycklar

### 12278. `component::lcn::services::pck::fields::pck::description`
- Engelska: PCK command (without address header).
- Befintlig svenska: PCK-kommando (utan adresshuvud).
- Granskad svenska: PCK-kommando (utan adresshuvud).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12279. `component::lcn::services::pck::fields::pck::name`
- Engelska: PCK
- Befintlig svenska: PCK
- Granskad svenska: PCK
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12280. `component::lcn::services::pck::name`
- Engelska: PCK
- Befintlig svenska: PCK
- Granskad svenska: PCK
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12281. `component::lcn::services::relays::description`
- Engelska: Sets the relay states.
- Befintlig svenska: Ställer in relästatus.
- Granskad svenska: Ställer in relästatus.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12284. `component::lcn::services::relays::fields::state::description`
- Engelska: Relay states as string (1=on, 2=off, t=toggle, -=no change).
- Befintlig svenska: Relätillstånd i strängformat (1 = på, 2 = av, t = växla, - = ingen ändring).
- Granskad svenska: Relätillstånd i strängformat (1 = på, 2 = av, t = växla, - = ingen ändring).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att värdet är en sträng med tillstånd för flera reläer; symbolernas betydelse behålls.

### 12285. `component::lcn::services::relays::fields::state::name`
- Engelska: State
- Befintlig svenska: Tillstånd
- Granskad svenska: Tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12286. `component::lcn::services::relays::name`
- Engelska: Relays
- Befintlig svenska: Reläer
- Granskad svenska: Reläer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12287. `component::lcn::services::send_keys::description`
- Engelska: Sends keys (which executes bound commands).
- Befintlig svenska: Skickar knapptryckningar som utför kopplade kommandon.
- Granskad svenska: Skickar knapptryckningar som utför kopplade kommandon.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att det är knapptryckningar som skickas och ersätter den oidiomatiska passiva konstruktionen.

### 12290. `component::lcn::services::send_keys::fields::keys::description`
- Engelska: Keys to send.
- Befintlig svenska: Knappar som ska skickas.
- Granskad svenska: Knappar som ska skickas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12291. `component::lcn::services::send_keys::fields::keys::name`
- Engelska: Keys
- Befintlig svenska: Knappar
- Granskad svenska: Knappar
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12292. `component::lcn::services::send_keys::fields::state::description`
- Engelska: Key state upon sending (must be hit for deferred).
- Befintlig svenska: Knappens tillstånd vid sändning (måste vara tryckt för fördröjd sändning).
- Granskad svenska: Knappens tillstånd vid sändning (måste vara tryckt för fördröjd sändning).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12293. `component::lcn::services::send_keys::fields::state::name`
- Engelska: State
- Befintlig svenska: Tillstånd
- Granskad svenska: Tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12294. `component::lcn::services::send_keys::fields::time::description`
- Engelska: Send delay.
- Befintlig svenska: Sändningsfördröjning.
- Granskad svenska: Sändningsfördröjning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12295. `component::lcn::services::send_keys::fields::time::name`
- Engelska: Time
- Befintlig svenska: Tid
- Granskad svenska: Tid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12296. `component::lcn::services::send_keys::fields::time_unit::description`
- Engelska: Time unit of send delay.
- Befintlig svenska: Tidsenhet för sändningsfördröjning.
- Granskad svenska: Tidsenhet för sändningsfördröjning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12297. `component::lcn::services::send_keys::fields::time_unit::name`
- Engelska: Time unit
- Befintlig svenska: Tidsenhet
- Granskad svenska: Tidsenhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12298. `component::lcn::services::send_keys::name`
- Engelska: Send keys
- Befintlig svenska: Skicka knapptryckningar
- Granskad svenska: Skicka knapptryckningar
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver tjänsten med svenska termen knapptryckningar.

### 12299. `component::lcn::services::var_abs::description`
- Engelska: Sets absolute value of a variable or setpoint.
- Befintlig svenska: Ställer in det absoluta värdet på en variabel eller ett börvärde.
- Granskad svenska: Ställer in det absoluta värdet på en variabel eller ett börvärde.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör bestämd form och referensen till ett börvärde idiomatisk.

### 12302. `component::lcn::services::var_abs::fields::unit_of_measurement::description`
- Engelska: Unit of value.
- Befintlig svenska: Värdeenhet.
- Granskad svenska: Värdeenhet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12303. `component::lcn::services::var_abs::fields::unit_of_measurement::name`
- Engelska: Unit of measurement
- Befintlig svenska: Måttenhet
- Granskad svenska: Måttenhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12304. `component::lcn::services::var_abs::fields::value::description`
- Engelska: Value to set.
- Befintlig svenska: Värde att ställa in.
- Granskad svenska: Värde att ställa in.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12305. `component::lcn::services::var_abs::fields::value::name`
- Engelska: Value
- Befintlig svenska: Värde
- Granskad svenska: Värde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12306. `component::lcn::services::var_abs::fields::variable::description`
- Engelska: Variable or setpoint name.
- Befintlig svenska: Namn på variabel eller börvärde.
- Granskad svenska: Namn på variabel eller börvärde.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12307. `component::lcn::services::var_abs::fields::variable::name`
- Engelska: Variable
- Befintlig svenska: Variabel
- Granskad svenska: Variabel
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12308. `component::lcn::services::var_abs::name`
- Engelska: Set absolute variable
- Befintlig svenska: Ställ in variabelns absoluta värde
- Granskad svenska: Ställ in variabelns absoluta värde
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tjänsteetiketten naturlig och knyter den till variabelns absoluta värde.

### 12309. `component::lcn::services::var_rel::description`
- Engelska: Shift value of a variable, setpoint or threshold.
- Befintlig svenska: Förskjuter värdet för en variabel, ett börvärde eller ett tröskelvärde.
- Granskad svenska: Förskjuter värdet för en variabel, ett börvärde eller ett tröskelvärde.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12312. `component::lcn::services::var_rel::fields::unit_of_measurement::description`
- Engelska: Unit of value.
- Befintlig svenska: Värdeenhet.
- Granskad svenska: Värdeenhet.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12313. `component::lcn::services::var_rel::fields::unit_of_measurement::name`
- Engelska: Unit of measurement
- Befintlig svenska: Måttenhet
- Granskad svenska: Måttenhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12314. `component::lcn::services::var_rel::fields::value::description`
- Engelska: Shift value.
- Befintlig svenska: Förskjutningsvärde.
- Granskad svenska: Förskjutningsvärde.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12315. `component::lcn::services::var_rel::fields::value::name`
- Engelska: Value
- Befintlig svenska: Värde
- Granskad svenska: Värde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12316. `component::lcn::services::var_rel::fields::value_reference::description`
- Engelska: Reference value for setpoint and threshold.
- Befintlig svenska: Referensvärde för börvärde och tröskelvärde.
- Granskad svenska: Referensvärde för börvärde och tröskelvärde.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12317. `component::lcn::services::var_rel::fields::value_reference::name`
- Engelska: Reference value
- Befintlig svenska: Referensvärde
- Granskad svenska: Referensvärde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12318. `component::lcn::services::var_rel::fields::variable::description`
- Engelska: Variable or setpoint name.
- Befintlig svenska: Namn på variabel eller börvärde.
- Granskad svenska: Namn på variabel eller börvärde.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12319. `component::lcn::services::var_rel::fields::variable::name`
- Engelska: Variable
- Befintlig svenska: Variabel
- Granskad svenska: Variabel
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12320. `component::lcn::services::var_rel::name`
- Engelska: Shift variable
- Befintlig svenska: Förskjut variabelvärdet
- Granskad svenska: Förskjut variabelvärdet
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Återger Shift som en förskjutning av variabelvärdet, i linje med tjänstens beskrivning.

### 12321. `component::lcn::services::var_reset::description`
- Engelska: Resets value of variable or setpoint.
- Befintlig svenska: Återställer värdet på en variabel eller ett börvärde.
- Granskad svenska: Återställer värdet på en variabel eller ett börvärde.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar bestämdhet och artiklar i beskrivningen.

### 12324. `component::lcn::services::var_reset::fields::variable::description`
- Engelska: Variable or setpoint name.
- Befintlig svenska: Namn på variabel eller börvärde.
- Granskad svenska: Namn på variabel eller börvärde.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12325. `component::lcn::services::var_reset::fields::variable::name`
- Engelska: Variable
- Befintlig svenska: Variabel
- Granskad svenska: Variabel
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12326. `component::lcn::services::var_reset::name`
- Engelska: Reset variable
- Befintlig svenska: Återställ variabel
- Granskad svenska: Återställ variabel
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12327. `component::lifx::services::effect_colorloop::description`
- Engelska: Runs an effect with looping colors.
- Befintlig svenska: Kör en färgväxlingseffekt.
- Granskad svenska: Kör en färgväxlingseffekt.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter det engelsknära färgloop med färgväxling.

### 12328. `component::lifx::services::effect_colorloop::fields::brightness::description`
- Engelska: Number indicating brightness of the color loop, where 1 is the minimum brightness and 255 is the maximum brightness supported by the light.
- Befintlig svenska: Tal som anger färgväxlingens ljusstyrka, där 1 är lägsta och 255 högsta ljusstyrka som lampan har stöd för.
- Granskad svenska: Tal som anger färgväxlingens ljusstyrka, där 1 är lägsta och 255 högsta ljusstyrka som lampan har stöd för.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder färgväxling och stramar upp formuleringen utan att ändra gränsvärden.

### 12329. `component::lifx::services::effect_colorloop::fields::brightness::name`
- Engelska: Brightness value
- Befintlig svenska: Värde för ljusstyrka
- Granskad svenska: Värde för ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12330. `component::lifx::services::effect_colorloop::fields::brightness_pct::description`
- Engelska: Percentage indicating the brightness of the color loop, where 1 is the minimum brightness and 100 is the maximum brightness supported by the light.
- Befintlig svenska: Procent som anger färgväxlingens ljusstyrka, där 1 är lägsta och 100 högsta ljusstyrka som lampan har stöd för.
- Granskad svenska: Procent som anger färgväxlingens ljusstyrka, där 1 är lägsta och 100 högsta ljusstyrka som lampan har stöd för.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder färgväxling och stramar upp formuleringen utan att ändra gränsvärden.

### 12331. `component::lifx::services::effect_colorloop::fields::brightness_pct::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12332. `component::lifx::services::effect_colorloop::fields::change::description`
- Engelska: Hue movement per period, in degrees on a color wheel.
- Befintlig svenska: Nyansförändring per period, i grader på ett färghjul.
- Granskad svenska: Nyansförändring per period, i grader på ett färghjul.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12333. `component::lifx::services::effect_colorloop::fields::change::name`
- Engelska: Change
- Befintlig svenska: Ändring
- Granskad svenska: Ändring
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12334. `component::lifx::services::effect_colorloop::fields::period::description`
- Engelska: Duration between color changes.
- Befintlig svenska: Varaktighet mellan färgbytena.
- Granskad svenska: Varaktighet mellan färgbytena.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12335. `component::lifx::services::effect_colorloop::fields::period::name`
- Engelska: Period
- Befintlig svenska: Period
- Granskad svenska: Period
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12336. `component::lifx::services::effect_colorloop::fields::power_on::description`
- Engelska: Powered off lights are temporarily turned on during the effect.
- Befintlig svenska: Lampor som är släckta tänds tillfälligt under effekten.
- Granskad svenska: Lampor som är släckta tänds tillfälligt under effekten.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12337. `component::lifx::services::effect_colorloop::fields::power_on::name`
- Engelska: Power on
- Befintlig svenska: Slå på
- Granskad svenska: Slå på
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12338. `component::lifx::services::effect_colorloop::fields::saturation_max::description`
- Engelska: Percentage indicating the maximum saturation of the colors in the loop.
- Befintlig svenska: Procent som anger färgernas högsta mättnad i färgväxlingen.
- Granskad svenska: Procent som anger färgernas högsta mättnad i färgväxlingen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att procentvärdet avser färgernas högsta mättnad under färgväxlingen.

### 12339. `component::lifx::services::effect_colorloop::fields::saturation_max::name`
- Engelska: Maximum saturation
- Befintlig svenska: Maximal mättnad
- Granskad svenska: Maximal mättnad
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12340. `component::lifx::services::effect_colorloop::fields::saturation_min::description`
- Engelska: Percentage indicating the minimum saturation of the colors in the loop.
- Befintlig svenska: Procent som anger färgernas lägsta mättnad i färgväxlingen.
- Granskad svenska: Procent som anger färgernas lägsta mättnad i färgväxlingen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att procentvärdet avser färgernas lägsta mättnad under färgväxlingen.

### 12341. `component::lifx::services::effect_colorloop::fields::saturation_min::name`
- Engelska: Minimum saturation
- Befintlig svenska: Minimal mättnad
- Granskad svenska: Minimal mättnad
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör minsta/maximala etiketter konsekventa.

### 12342. `component::lifx::services::effect_colorloop::fields::spread::description`
- Engelska: Maximum hue difference between participating lights, in degrees on a color wheel.
- Befintlig svenska: Maximal nyansskillnad mellan berörda ljuskällor, i grader på ett färghjul.
- Granskad svenska: Maximal nyansskillnad mellan berörda ljuskällor, i grader på ett färghjul.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12343. `component::lifx::services::effect_colorloop::fields::spread::name`
- Engelska: Spread
- Befintlig svenska: Spridning
- Granskad svenska: Spridning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12344. `component::lifx::services::effect_colorloop::name`
- Engelska: Color loop effect
- Befintlig svenska: Effekt med färgväxling
- Granskad svenska: Effekt med färgväxling
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter oidiomatiskt färgloopeffekt med en tydlig svensk etikett.

### 12345. `component::lifx::services::effect_flame::description`
- Engelska: Starts the firmware-based Flame effect on LIFX Tiles or Candle.
- Befintlig svenska: Startar den inbyggda Flame-effekten på LIFX Tiles eller Candle.
- Granskad svenska: Startar den inbyggda Flame-effekten på LIFX Tiles eller Candle.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter firmware-based som inbyggd och behåller LIFX-effektens produktnamn.

### 12346. `component::lifx::services::effect_flame::fields::power_on::description`
- Engelska: Powered off lights will be turned on before starting the effect.
- Befintlig svenska: Avstängda lampor slås på innan effekten startar.
- Granskad svenska: Avstängda lampor slås på innan effekten startar.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12347. `component::lifx::services::effect_flame::fields::power_on::name`
- Engelska: Power on
- Befintlig svenska: Slå på
- Granskad svenska: Slå på
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12348. `component::lifx::services::effect_flame::fields::speed::description`
- Engelska: How fast the flames will move.
- Befintlig svenska: Hur snabbt lågorna rör sig.
- Granskad svenska: Hur snabbt lågorna rör sig.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12349. `component::lifx::services::effect_flame::fields::speed::name`
- Engelska: Speed
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12350. `component::lifx::services::effect_flame::name`
- Engelska: Flame effect
- Befintlig svenska: Flame-effekt
- Granskad svenska: Flame-effekt
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12351. `component::lifx::services::effect_morph::description`
- Engelska: Starts the firmware-based Morph effect on LIFX Tiles or Candle.
- Befintlig svenska: Startar den inbyggda Morph-effekten på LIFX Tiles eller Candle.
- Granskad svenska: Startar den inbyggda Morph-effekten på LIFX Tiles eller Candle.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter firmware-based som inbyggd och behåller LIFX-effektens produktnamn.

### 12352. `component::lifx::services::effect_morph::fields::palette::description`
- Engelska: List of at least 2 and at most 16 colors as hue (0-360), saturation (0-100), brightness (0-100) and Kelvin (1500-9000) values to use for this effect. Overrides the 'Theme' attribute.
- Befintlig svenska: Lista med minst 2 och högst 16 färger som värden för nyans (0–360), mättnad (0–100), ljusstyrka (0–100) och kelvin (1 500–9 000) som ska användas för effekten. Åsidosätter attributet ”Tema”.
- Granskad svenska: Lista med minst 2 och högst 16 färger som värden för nyans (0–360), mättnad (0–100), ljusstyrka (0–100) och kelvin (1 500–9 000) som ska användas för effekten. Åsidosätter attributet ”Tema”.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Skriver enheten kelvin enligt svensk brukspraxis och översätter attributnamnet som det visas i gränssnittet.

### 12353. `component::lifx::services::effect_morph::fields::palette::name`
- Engelska: Palette
- Befintlig svenska: Palett
- Granskad svenska: Palett
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12354. `component::lifx::services::effect_morph::fields::power_on::description`
- Engelska: Powered off lights will be turned on before starting the effect.
- Befintlig svenska: Avstängda lampor slås på innan effekten startar.
- Granskad svenska: Avstängda lampor slås på innan effekten startar.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12355. `component::lifx::services::effect_morph::fields::power_on::name`
- Engelska: Power on
- Befintlig svenska: Slå på
- Granskad svenska: Slå på
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12356. `component::lifx::services::effect_morph::fields::speed::description`
- Engelska: How fast the colors will move.
- Befintlig svenska: Hur snabbt färgerna rör sig.
- Granskad svenska: Hur snabbt färgerna rör sig.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12357. `component::lifx::services::effect_morph::fields::speed::name`
- Engelska: Speed
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12358. `component::lifx::services::effect_morph::fields::theme::description`
- Engelska: Predefined color theme to use for the effect. Overridden by the 'Palette' attribute.
- Befintlig svenska: Fördefinierat färgtema att använda för effekten. Åsidosätts av attributet ”Palett”.
- Granskad svenska: Fördefinierat färgtema att använda för effekten. Åsidosätts av attributet ”Palett”.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter attributnamnet som det visas i gränssnittet.

### 12359. `component::lifx::services::effect_morph::fields::theme::name`
- Engelska: Theme
- Befintlig svenska: Tema
- Granskad svenska: Tema
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12360. `component::lifx::services::effect_morph::name`
- Engelska: Morph effect
- Befintlig svenska: Morph-effekt
- Granskad svenska: Morph-effekt
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12361. `component::lifx::services::effect_move::description`
- Engelska: Starts the firmware-based Move effect on a LIFX Z, Lightstrip or Beam.
- Befintlig svenska: Startar den inbyggda Move-effekten på en LIFX Z, Lightstrip eller Beam.
- Granskad svenska: Startar den inbyggda Move-effekten på en LIFX Z, Lightstrip eller Beam.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter firmware-based som inbyggd och behåller LIFX-enheternas namn.

### 12362. `component::lifx::services::effect_move::fields::direction::description`
- Engelska: Direction the effect will move across the device.
- Befintlig svenska: Riktning som effekten rör sig över enheten.
- Granskad svenska: Riktning som effekten rör sig över enheten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12363. `component::lifx::services::effect_move::fields::direction::name`
- Engelska: Direction
- Befintlig svenska: Riktning
- Granskad svenska: Riktning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12364. `component::lifx::services::effect_move::fields::power_on::description`
- Engelska: Powered off lights will be turned on before starting the effect.
- Befintlig svenska: Avstängda lampor slås på innan effekten startar.
- Granskad svenska: Avstängda lampor slås på innan effekten startar.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12365. `component::lifx::services::effect_move::fields::power_on::name`
- Engelska: Power on
- Befintlig svenska: Slå på
- Granskad svenska: Slå på
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12366. `component::lifx::services::effect_move::fields::speed::description`
- Engelska: How long in seconds for the effect to move across the length of the light.
- Befintlig svenska: Hur lång tid i sekunder det tar för effekten att förflytta sig över lampans längd.
- Granskad svenska: Hur lång tid i sekunder det tar för effekten att förflytta sig över lampans längd.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12367. `component::lifx::services::effect_move::fields::speed::name`
- Engelska: Speed
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12368. `component::lifx::services::effect_move::fields::theme::description`
- Engelska: (Optional) set one of the predefined themes onto the device before starting the effect.
- Befintlig svenska: Valfritt: ange ett av de fördefinierade temana på enheten innan effekten startas.
- Granskad svenska: Valfritt: ange ett av de fördefinierade temana på enheten innan effekten startas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12369. `component::lifx::services::effect_move::fields::theme::name`
- Engelska: Theme
- Befintlig svenska: Tema
- Granskad svenska: Tema
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12370. `component::lifx::services::effect_move::name`
- Engelska: Move effect
- Befintlig svenska: Move-effekt
- Granskad svenska: Move-effekt
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12371. `component::lifx::services::effect_pulse::description`
- Engelska: Runs a flash effect by changing to a color and back.
- Befintlig svenska: Kör en ljuseffekt som växlar till en färg och sedan tillbaka.
- Granskad svenska: Kör en ljuseffekt som växlar till en färg och sedan tillbaka.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör beskrivningen naturlig och återger flash effect som en ljuseffekt.

### 12372. `component::lifx::services::effect_pulse::fields::brightness::description`
- Engelska: Number indicating brightness of the temporary color, where 1 is the minimum brightness and 255 is the maximum brightness supported by the light.
- Befintlig svenska: Tal som anger den tillfälliga färgens ljusstyrka, där 1 är lägsta och 255 är den högsta ljusstyrkan som lampan har stöd för.
- Granskad svenska: Tal som anger den tillfälliga färgens ljusstyrka, där 1 är lägsta och 255 är den högsta ljusstyrkan som lampan har stöd för.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12373. `component::lifx::services::effect_pulse::fields::brightness::name`
- Engelska: Brightness value
- Befintlig svenska: Värde för ljusstyrka
- Granskad svenska: Värde för ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12374. `component::lifx::services::effect_pulse::fields::brightness_pct::description`
- Engelska: Percentage indicating the brightness of the temporary color, where 1 is the minimum brightness and 100 is the maximum brightness supported by the light.
- Befintlig svenska: Procent som anger den tillfälliga färgens ljusstyrka, där 1 är lägsta och 100 är den högsta ljusstyrkan som lampan har stöd för.
- Granskad svenska: Procent som anger den tillfälliga färgens ljusstyrka, där 1 är lägsta och 100 är den högsta ljusstyrkan som lampan har stöd för.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12375. `component::lifx::services::effect_pulse::fields::brightness_pct::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12376. `component::lifx::services::effect_pulse::fields::color_name::description`
- Engelska: A human-readable color name.
- Befintlig svenska: Ett färgnamn som kan läsas och förstås av människor.
- Granskad svenska: Ett färgnamn som kan läsas och förstås av människor.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den ordagranna och onaturliga översättningen av human-readable.

### 12377. `component::lifx::services::effect_pulse::fields::color_name::name`
- Engelska: Color name
- Befintlig svenska: Färgnamn
- Granskad svenska: Färgnamn
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12378. `component::lifx::services::effect_pulse::fields::cycles::description`
- Engelska: Number of times the effect should run.
- Befintlig svenska: Antal gånger effekten ska köras.
- Granskad svenska: Antal gånger effekten ska köras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12379. `component::lifx::services::effect_pulse::fields::cycles::name`
- Engelska: Cycles
- Befintlig svenska: Cykler
- Granskad svenska: Cykler
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12380. `component::lifx::services::effect_pulse::fields::mode::description`
- Engelska: Decides how colors are changed.
- Befintlig svenska: Bestämmer hur färgerna ändras.
- Granskad svenska: Bestämmer hur färgerna ändras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12381. `component::lifx::services::effect_pulse::fields::mode::name`
- Engelska: Mode
- Befintlig svenska: Läge
- Granskad svenska: Läge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12382. `component::lifx::services::effect_pulse::fields::period::description`
- Engelska: Duration of the effect.
- Befintlig svenska: Effektens varaktighet.
- Granskad svenska: Effektens varaktighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12383. `component::lifx::services::effect_pulse::fields::period::name`
- Engelska: Period
- Befintlig svenska: Period
- Granskad svenska: Period
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12384. `component::lifx::services::effect_pulse::fields::power_on::description`
- Engelska: Powered off lights are temporarily turned on during the effect.
- Befintlig svenska: Lampor som är släckta tänds tillfälligt under effekten.
- Granskad svenska: Lampor som är släckta tänds tillfälligt under effekten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12385. `component::lifx::services::effect_pulse::fields::power_on::name`
- Engelska: Power on
- Befintlig svenska: Slå på
- Granskad svenska: Slå på
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12386. `component::lifx::services::effect_pulse::fields::rgb_color::description`
- Engelska: The temporary color in RGB-format.
- Befintlig svenska: Den tillfälliga färgen i RGB-format.
- Granskad svenska: Den tillfälliga färgen i RGB-format.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12387. `component::lifx::services::effect_pulse::fields::rgb_color::name`
- Engelska: RGB color
- Befintlig svenska: RGB-färg
- Granskad svenska: RGB-färg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12388. `component::lifx::services::effect_pulse::name`
- Engelska: Pulse effect
- Befintlig svenska: Pulseringseffekt
- Granskad svenska: Pulseringseffekt
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Väljer den svenska termen pulsering för tjänstens effekt.

### 12389. `component::lifx::services::effect_stop::description`
- Engelska: Stops a running effect.
- Befintlig svenska: Stoppar en pågående effekt.
- Granskad svenska: Stoppar en pågående effekt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12390. `component::lifx::services::effect_stop::name`
- Engelska: Stop effect
- Befintlig svenska: Stoppa effekten
- Granskad svenska: Stoppa effekten
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till bestämd artikel i tjänsteetiketten.

### 12391. `component::lifx::services::set_hev_cycle_state::description`
- Engelska: Controls the HEV LEDs on a LIFX Clean bulb.
- Befintlig svenska: Styr HEV-dioderna på en LIFX Clean-lampa.
- Granskad svenska: Styr HEV-dioderna på en LIFX Clean-lampa.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12392. `component::lifx::services::set_hev_cycle_state::fields::duration::description`
- Engelska: How long the HEV LEDs will remain on. Uses the configured default duration if not specified.
- Befintlig svenska: Hur länge HEV-dioderna ska vara tända. Använder den konfigurerade standardvaraktigheten om inget annat anges.
- Granskad svenska: Hur länge HEV-dioderna ska vara tända. Använder den konfigurerade standardvaraktigheten om inget annat anges.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12393. `component::lifx::services::set_hev_cycle_state::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12394. `component::lifx::services::set_hev_cycle_state::fields::power::description`
- Engelska: Start or stop a Clean cycle.
- Befintlig svenska: Starta eller stoppa en rengöringscykel.
- Granskad svenska: Starta eller stoppa en rengöringscykel.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12395. `component::lifx::services::set_hev_cycle_state::fields::power::name`
- Engelska: Enable
- Befintlig svenska: Aktivera
- Granskad svenska: Aktivera
- Oförändrad efter granskning.
- Kommentar: Referensvärdet jämfördes mot sin liveägare.

### 12396. `component::lifx::services::set_hev_cycle_state::name`
- Engelska: Set HEV cycle state
- Befintlig svenska: Ställ in HEV-cykelns läge
- Granskad svenska: Ställ in HEV-cykelns läge
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör serviceetiketten idiomatisk för booleskt läge av/på.

### 12397. `component::lifx::services::set_state::description`
- Engelska: Sets a color/brightness and possibly turn the light on/off.
- Befintlig svenska: Ställer in färg/ljusstyrka och kan också tända/släcka lampan.
- Granskad svenska: Ställer in färg/ljusstyrka och kan också tända/släcka lampan.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 12282: `component::lcn::services::relays::fields::address::description` — `Module address.` → `Modulens adress.`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.
- Position 12283: `component::lcn::services::relays::fields::address::name` — `Address` → `Adress`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.
- Position 12288: `component::lcn::services::send_keys::fields::address::description` — `Module address.` → `Modulens adress.`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.
- Position 12289: `component::lcn::services::send_keys::fields::address::name` — `Address` → `Adress`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.
- Position 12300: `component::lcn::services::var_abs::fields::address::description` — `Module address.` → `Modulens adress.`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.
- Position 12301: `component::lcn::services::var_abs::fields::address::name` — `Address` → `Adress`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.
- Position 12310: `component::lcn::services::var_rel::fields::address::description` — `Module address.` → `Modulens adress.`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.
- Position 12311: `component::lcn::services::var_rel::fields::address::name` — `Address` → `Adress`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.
- Position 12322: `component::lcn::services::var_reset::fields::address::description` — `Module address.` → `Modulens adress.`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.
- Position 12323: `component::lcn::services::var_reset::fields::address::name` — `Address` → `Adress`. Tidigare upptagen i `2026-11-25-full-core-missing-audit.json`; ingen ny källsträng att översätta.

## Fortsatt status

Nästa position: **12398**. Core-granskningen fortsätter; omfattningen är inte färdig.
