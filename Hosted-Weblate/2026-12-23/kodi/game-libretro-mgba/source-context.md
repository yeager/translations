# Kontext — game.libretro.mgba

mGBA är en emulator för Game Boy Advance. `resources/settings.xml` grupperar inställningar under system, video, ljud, inmatning och prestanda. Systemvalen omfattar Game Boy-modeller, BIOS och paletter; de numrerade procentposterna är filternivåer för ljud. Solsensorinställningen används av spel som Boktai. Bildrutehoppning och optimering av tomgångsslingor är prestandafunktioner.

Värden i XML utan lokaliserade label-ID:n, till exempel `Autodetect`, Game Boy-modellnamn, palettval, `ON`/`OFF`, sensorvärden och `Remove Known`, är lagrade programvärden och lämnades orörda. Sträng-ID:n med `Restart` har fått den synliga förklaringen `(kräver omstart)`.

Add-on-versionen i `addon.xml.in` är `0.11.0.63`. GitHub har ingen publicerad Release för repot; senaste commit är 2026-12-18 (`53d4d28be284a04914df53ae5e16ab4d67278fee`). Kodi-projektets översättningsgranskning är aktiverad.

`Addon Summary` har API-tillstånd `Read-only` (state 100). PO-importen hoppade över den och serverns måltext är fortsatt tomt; sammanfattningen kan därför inte kompletteras via den här Weblate-komponenten.
