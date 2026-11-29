# gnome-control-center — main — svensk granskning av gränssnittet

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gnome-control-center/main/po/sv/>
- Källa: aktuell GNOME main-POT hämtad 2026-11-29; SHA-256 `bc67e3677a3be684b9679f8808d34c703cfe1be1183377d6649ef201ceba5cbb`.
- Status före granskning: 2 140 översatta, 27 fuzzy och 5 oöversatta enligt aktuell Damned Lies-API. Aktivitetssidan och den hämtade PO-filen sparas separat.
- Slutlig lokal status mot POT: 2 172 översatta, 0 fuzzy, 0 oöversatta. `msgfmt --statistics` rapporterar 2 172 översatta meddelanden.
- Ändringar: 5 nya översättningar från tomma strängar, 27 fuzzy-strängar granskade och färdigställda, 10 andra befintliga strängar rättade; 42 ändrade poster totalt.
- Terminologi: `codec` → `kodek`, plural `codecs` → `kodekar`; bland annat `videokodek`, `ljudkodek` och `tilläggskodekar` följer GNOME-termlistan.
- Validering: `msgfmt --check --check-format`, `msgcmp --use-fuzzy` mot POT och `l10n-lint --language sv --reference` godkända utan fel. Lintervarningar kvarstår endast för svensk standardform `fm`/`em` (källan AM/PM) samt oförändrade svenska pluralformerna `jobb` och `försök`; se nedan. Ingen nordisk accelerator (`_ä`, `_å`, `_ö`) återstår. Platshållare, markup och acceleratorer kontrollerades.
- Hunspell (`sv_SE`): flaggade bara böjnings-/sammansättningsformerna `Pennspetstryckets`, `Raderarens`, `Wi-Fi`/`Wi-Fi-nätverk` samt delar av accelerator-markerade ord (`Öp_pna`, `Öv_riga`, `Å_terställ`). De är avsiktliga; acceleratorerna använder latinska tecken.
- Lintundantag: `fm` och `em` skrivs med gemener på svenska; `jobb` och `försök` har samma form i båda pluralformerna. Lintervarningarna är därför falsklarm, inte oåtgärdade översättningsfel.
- GNOME-inskick: inget. Filen är endast färdig lokalt enligt instruktionen att inte skicka in ännu.
- Artefakter: `gnome-control-center.main.sv.original.po`, `gnome-control-center.main.sv.reviewed.po`, `gnome-control-center.main.sv.review.diff`, `gnome-control-center.main.pot` och `activity-2026-11-29.html`.
