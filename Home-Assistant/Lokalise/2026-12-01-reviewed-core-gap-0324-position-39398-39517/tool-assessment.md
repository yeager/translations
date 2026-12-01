# Verktygsunderlag – batch 0324

- **svlang:** radvis skrivregelskoll: 0 träffar. `svengelska`: 0 träffar.
- **hunspell-sv:** flaggade `Nearcast` (WeatherFlow-funktionen/produktnamnet i aktuell källtext) och den korrekta böjda sammansättningen `stegstorleken`. Båda lades till i ordböcker och regressionstest; testsviten: 22/22. Kvarvarande träffar i tekniska meningar är kodvärden/identifierare (`on`, `off`, `True`, `yes`, `enable`, `percentage`, `preset`, `fan.increase_speed`, `fan.decrease_speed`), inte svenska stavfel.
- **swedish-foss-terminology:** kontrollerades för Home Assistant-termer; `hastighetssteg`, `dockningsstation` och etablerade UI-termer används konsekvent.
- **swedish-tm:** TM granskades mot tidigare versioner; korrigeringarna och alla 120 readback verifierades i den kanoniska HA-TMX.
- **Manuell QA:** 120/120 rader; 0 tomma, pluralposter, platshållaravvikelser eller `is_unverified=true`.
