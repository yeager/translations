# Svensk lokalisering – status 2026-12-29

Livekontroll av angivna projekt. Gameplane är uttryckligen undantaget. Antal avser översatta respektive totala meddelanden enligt Weblate. Full täckning bevisar inte språklig kvalitet.

| Projekt | Komponenter med svenska | Svenska saknas |
|---|---|---|
| omniget | frontend-json 12431/12438 (fuzzy 0, varningar 208) | – |
| helixscreen | – | helixscreen |
| darktable | – | darktable-ui |
| musacad | musacad 5867/5867 (fuzzy 0, varningar 88) | – |
| abstract-play | frontend 2443/2443 (fuzzy 0, varningar 12); gameslib 5695/5695 (fuzzy 0, varningar 387); backend 82/82 (fuzzy 0, varningar 0) | gameslib-results |
| libreget | – | frontend |
| scanopy | scanopy 4470/4470 (fuzzy 0, varningar 199) | – |
| nextcloud-budget | budget 4431/4431 (fuzzy 0, varningar 43) | – |
| ferret | app 4290/4290 (fuzzy 0, varningar 37) | – |
| yumaplayer | – | yumaplayer |
| openhangar | – | openhangar |
| openexpress | openexpress 2406/2406 (fuzzy 0, varningar 32) | – |
| neodb | neodb 2247/2247 (fuzzy 0, varningar 80) | – |
| meadowboard | server 278/278 (fuzzy 0, varningar 1); app-github 19/19 (fuzzy 0, varningar 0); app-forgejo 19/19 (fuzzy 0, varningar 0); app-triage 44/44 (fuzzy 0, varningar 2) | web |
| curvemole | interface-qt 2150/2150 (fuzzy 0, varningar 41); messages-gettext 2153/2153 (fuzzy 0, varningar 39); plugin-cosmic-ray-removal 80/80 (fuzzy 0, varningar 0); plugin-fityk-importer 42/42 (fuzzy 0, varningar 3); plugin-ruby-fluorescence-pressure-monitor 181/181 (fuzzy 0, varningar 4); plugin-x-axis-calibration 64/64 (fuzzy 0, varningar 1); plugin-spe-manager 106/106 (fuzzy 0, varningar 6); website 532/532 (fuzzy 0, varningar 2) | – |
| rotorflight | – | rotorflight-configurator |
| pokemon-studio | – | pokemon-studio |

## Kvarstående hinder

De nio saknade katalogerna svarade 404 vid senaste kontrollen. Tidigare försök att skapa dem svarade 403 med permission_denied. Projektens underhållare behöver aktivera svenska eller ge kontot rätt att skapa översättningar. Inga behörighetskontroller kringgicks.

Lokala utkast finns för blockerade komponenter. De är inte uppladdade eller fullt semantiskt verifierade. Meadowboard, OpenHangar och Rotorflight har särskilda formatrapporter. Övriga utkast och granskningar finns i respektive arkivmapp. Darktable har en tidigare granskad PO-fil, men aktiveringen blockerar uppladdning.

OmniGet har sju kvarvarande strängar. Sex har tom källtext och en avser en instruktion att kopiera en autentiseringshemlighet och lämnades därför orörd.

## Kontroller

Svlang, hunspell-sv, swedish-tm, l10n-lint och swedish-foss-terminology användes som stöd där tillämpligt. Formatkontroller omfattade bland annat platshållare, pluralformer och ICU. Varningar och automatisk terminologimatchning kräver kontextuell bedömning. Lokala maskinförslag ska inte behandlas som godkända översättningar.

Weblates rapporterade status och lokala formatresultat är separata från underhållarnas godkännande.
