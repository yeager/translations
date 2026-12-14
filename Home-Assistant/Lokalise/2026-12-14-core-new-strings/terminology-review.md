# Terminologigranskning – Home Assistant Core, sv

Granskad mot FOSS-terminologifilen `/home/yeager/.config/l10n/sv-foss-term-correction-main/weblate-glossary.csv`, den granskade HA Core-omgången 2026-12-10, integrationsnyckel och källtext.

| Källterm | Svensk term/beslut | Kontext |
|---|---|---|
| Home consumption | hushållets energiförbrukning | Kostal energi-sensorer |
| Home power | effektförbrukning i hushållet | Kostal effektsensor |
| Grid | elnät | energiflöden |
| PV | solceller | energiflöden; PV-sträng återges som solcellssträng |
| battery SoC | batteriets laddningsnivå | sensorinställning |
| Battery min home consumption | minsta effektbehov i hushållet för batteriurladdning | Kostals inställning av tröskel för att använda batteriet till hushållet |
| energy yield | energi levererad av växelriktaren | Kostal definierar detta som energi som växelriktaren levererar till hushållet och elnätet |
| own consumption rate | egenanvändningsgrad | andel av solelen som används i hushållet |
| autarky | självförsörjningsgrad | Kostals dokumentation definierar det som andelen hushållsförbrukning som täcks av egen anläggning |
| infrared emitter | infrarödsändare | HA-entitet/integrering |
| tuner | radiomottagare | NAD-enhet |
| preset | förval | NAD-radio |
| rate limit | gräns för antal förfrågningar | Growatt-fel |
| keyterms | nyckeltermer | taligenkänning |
| binary sensor | binär sensor | HA-entitet |
| dashboard | översiktspanel | HA-gränssnitt |

Produktnamn, standarder, protokoll och identifierare som Airmageddon, BrilliantColor, CinemaMaster, LumiExpert, DAB, FM, HDR, MQTT, PCM, PV, SoC, top_p, BLE, DC1–DC3 och variabelplatshållare bevaras där de är namn eller tekniska värden.

Källkontroll för Kostal-definitioner: [Home Assistant – Kostal Plenticore](https://www.home-assistant.io/integrations/kostal_plenticore/) (Kostal terminology, energy yield, own consumption rate, and configuration entities).
