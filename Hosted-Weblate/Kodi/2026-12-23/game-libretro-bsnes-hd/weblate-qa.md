# Weblate QA-flaggor

Efter uppladdningen visar Kodi Weblate 9 strängar med fallerande automatiska kontroller (3,5 %). Samtliga öppnades i den inloggade Weblate-editorn och granskades:

- `#30048 enabled` → `Aktiverad` och `#30049 disabled` → `Inaktiverad`: korrekta etablerade UI-termer. Weblate flaggar återanvändning eftersom översättningarna förekommer även i andra källsträngar.
- `#30050`: flaggan ”Flera versaler” gäller `SDTV`, en teknisk akronym som ska bevaras. Samma godkända akronym används även i `#30053`.
- `#30150` och `#30151`: oförändrade namn på Super Game Boy BIOS-varianter samt de tekniska filnamnen `SGB1.sfc`/`SGB2.sfc`.
- `#30153`–`#30156`: `1`–`4 bildrutor`. Återanvändningsflaggan beror på samma korrekta term i olika plural-/antalsetiketter.

Dessa är falsklarm, inte oåtgärdade språkfel. De lämnas synliga i Weblate; inga kontroller har undertryckts.
