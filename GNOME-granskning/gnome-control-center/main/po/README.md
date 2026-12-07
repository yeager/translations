# gnome-control-center — main — svensk granskning av gränssnittet

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gnome-control-center/main/po/sv/>
- Källa: senaste GNOME main-POT hämtad 2026-12-05; SHA-256 `3ae7a2fa72cd7c5e4a5e0d889a771a44a96271d42823f8668a91d5d357915953`.
- Status före granskning: 2 140 översatta, 27 fuzzy och 5 oöversatta enligt aktuell Damned Lies-API. Aktivitetssidan och den hämtade PO-filen sparas separat.
- Slutlig lokal status mot POT: 2 172 översatta, 0 fuzzy, 0 oöversatta. `msgfmt --statistics` rapporterar 2 172 översatta meddelanden.
- Ändringar: 5 nya översättningar från tomma strängar, 27 fuzzy-strängar granskade och färdigställda, 10 andra befintliga strängar rättade; 42 ändrade poster totalt.
- Terminologi: `codec` → `kodek`, plural `codecs` → `kodekar`; bland annat `videokodek`, `ljudkodek` och `tilläggskodekar` följer GNOME-termlistan.
- Validering: `msgfmt --check --check-format`, `msgcmp --use-fuzzy` mot POT och `l10n-lint --language sv --reference` godkända utan fel. Lintervarningar kvarstår endast för svensk standardform `fm`/`em` (källan AM/PM) samt oförändrade svenska pluralformerna `jobb` och `försök`; se nedan. Ingen nordisk accelerator (`_ä`, `_å`, `_ö`) återstår. Platshållare, markup och acceleratorer kontrollerades.
- Hunspell (`sv_SE`): flaggade bara böjnings-/sammansättningsformerna `Pennspetstryckets`, `Raderarens`, `Wi-Fi`/`Wi-Fi-nätverk` samt delar av accelerator-markerade ord (`Öp_pna`, `Öv_riga`, `Å_terställ`). De är avsiktliga; acceleratorerna använder latinska tecken.
- Lintundantag: `fm` och `em` skrivs med gemener på svenska; `jobb` och `försök` har samma form i båda pluralformerna. Lintervarningarna är därför falsklarm, inte oåtgärdade översättningsfel.
- GNOME-inskick: uppladdad 2026-12-07 med kommentaren ”Granskad och klar” (åtgärd 1584297). Sammanslagen fil `gnome-control-center.main.merged-1584297.po` visar 2 172/0/0 och matchar granskad PO. API-statistiken visar fortfarande föregående repository-version 2 140/27/5.
- Artefakter: `gnome-control-center.main.sv.original.po`, `gnome-control-center.main.sv.reviewed.po`, `gnome-control-center.main.sv.review.diff`, `gnome-control-center.main.pot` och `activity-2026-11-29.html`.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `gnome-control-center.main.live-2026-12-01.pot` (2172 poster; SHA-256 `bc67e3677a3be684b9679f8808d34c703cfe1be1183377d6649ef201ceba5cbb`). Den granskade filen matchar POT exakt.
- 41 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 5 varningar. l10n-lint flaggar versalerna `AM`/`PM` och identiska svenska pluralformer för ”jobb” och ”försök”. Det är etablerade förkortningar och giltiga identiska svenska pluralformer.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 304 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `dardprogram`, `Öp`, `pna`, `Skä`, `rmbilder`, `Lj`, `ud`, `latstjänster`, `ortkommandon`, `terställ`, `ngra`, `usik`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583103). [Aktivitetssida](https://l10n.gnome.org/vertimus/gnome-control-center/main/po/sv/). Den senaste sammanslagna filen `gnome-control-center.main.po.merged-1583103.po` visar **2172/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (2140/27/5); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.


## Eftergranskning av lokala rättelser — 2026-12-05

Den tidigare inskickningen (åtgärd 1583103) är verifierad på aktivitetssidan. Efter den uppladdningen hittades och rättades ytterligare 71 poster totalt i den lokala granskade filen, varav 30 ändringar efter den verifierade uppladdningen, inklusive felaktiga svenska sammansättningar, sökord och fullständig term för HDR. Den uppdaterade lokala filen matchar den sparade POT-filen: `msgcmp --use-fuzzy` och `msgfmt --check --check-format` godkända; `l10n-lint --language sv` utan `--gtk`: 0 fel och 5 varningar.

Senaste main-POT hämtad 2026-12-05: `gnome-control-center.main.latest-2026-12-05.pot`, 2 172 strängar, SHA-256 `3ae7a2fa72cd7c5e4a5e0d889a771a44a96271d42823f8668a91d5d357915953`. `msgcmp --use-fuzzy` verifierar att den granskade filen matchar den här POT-filen. Egen strukturkontroll av platshållare, markup, radbrytningar och acceleratorer: 2 172/2 172 nycklar, inga skillnader, 0 fel. Hunspell-SV kördes på hela filen: 134 unika flaggningar sparade i `hunspell-unknown-followup-2026-12-05.txt`; det är främst tekniska namn, protokoll, sammansättningar och acceleratorfragment.

Denna eftergranskning är **inte uppladdad**. Damned Lies saknar för närvarande `UploadTranslation` i åtgärdslistan och varnar för pågående aktivitet på gnome-51 för samma modul. Statusen i inventeringen är därför **Klar lokalt**, inte inskickad. Ladda endast upp efter att grenen blivit tillgänglig och kontrollera då aktuell POT samt inskickningsstatus på nytt.

## Eftergranskningen uppladdad — 2026-12-07

Eftergranskningen mot POT från 2026-12-05, med 71 ändrade poster, laddades upp via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1584297). Den sammanslagna filen `gnome-control-center.main.merged-1584297.po` har 2 172/0/0 och matchar granskningsfilen. API-statistiken ligger efter och visar fortfarande 2140/27/5. Ingen aktiv reservation finns. Verifieringsdata finns i `upload-verification-2026-12-07.json` och `api-after-upload-2026-12-07.json`.
