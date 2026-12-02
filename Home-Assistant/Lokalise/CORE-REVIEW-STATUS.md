# Home Assistant Core – aktuell granskningsstatus

Uppdaterad 2026-12-02 mot Core `dev` `868dc22499588e431ccde2abd2a56cd4ae1086f8`: **68 771/68 771 nycklar spårade; 0 saknade granskningsspår**. Senaste audit finns i [2026-12-02-review-coverage-latest-dev.json](2026-12-02-review-coverage-latest-dev.json).

Senaste komplettering: 18 aktiva tomma svenska mål sparade och API-lästa tillbaka; full nyckelrapport [2026-12-02-untranslated-missing-swedish-42/report.md](2026-12-02-untranslated-missing-swedish-42/report.md). Efter retroaktiv statusavstämning har inga aktiva Core-nycklar `is_unverified=true`. Kvarvarande 16 sådana poster saknar aktiv Core-källa (13 key-ID:n utan key-detaljer, 3 arkiverade Tesla-rader). Alla 33 liveposter i `filter_untranslated=1` saknas också i aktuell Core-källa.

TMX i `yeager/swedish-tm`-roten och `yeager/translations/Home-Assistant/` är identiska, validerade med 67 595 enheter och SHA-256 `505172c27de4615cad32220739057262d9f43f452bf92908006a1f030e80483a`. En lokal osparad LaMetric-proposition är fortsatt tydligt skild från Lokalise-sparade värden.

Öppna semantiska uppföljningar: tre ViCare-kategorier kräver fortfarande leverantörens exakta felkodsmappning. Hue `unload_failed` och iCloud `last_wiped` har återkontrollerats och behålls; Huawei LTE är API-avstämd och synkad; Russound RIO `loudness` rättades till `Loudness` och lästes tillbaka. Äldre UniFi Protect-källvägar saknas i aktuell Core. Alexa Devices saknar fem strängkällor för koddeklarerade sensorer och Z-Wave JS saknar `signal_strength` i Core-strängkällan. MQTT har ett engelskt källgrammatikfel; Miele har `Tart flambè` och två interna `hazlenut`-stavningar. Detta är uppströms källuppföljningar, inte saknade svenska Lokalise-texter. Se [uppföljningsrapport](2026-12-02-watchlist-follow-up.md). Äldre Lokalise-reviewhindret är inte längre aktuellt för flaggan `is_unverified`: den retroaktiva flaggändringen fungerade.

---

## 2026-12-01 – batch 0299 (position 36 398–36 517)

120/120 poster granskade mot live-Lokalise, tidigare rapporter och Core `45570187c1096169efe67aad1dcf0890aef6f935`: 83 direkta källmatchningar, 24 referenser (24/24 live-matchade), 11 äldre nyckelvägar mappade till aktuella identiska Core-källor/ägare och 2 Matter-PIN-källor utan motsvarighet i den pinnade Core-källan. 22 korrigeringar sparades och API-lästes tillbaka. Alla 120 har `is_unverified=false`; tomma mål, pluralproblem och platshållarmissar: 0. `svlang` skrivregler och svengelska utan fynd. Hunspell-SV kompletterades med `säkerhetskopieringsfas` och böjningar; båda ordböckerna accepterar formerna och testsviten passerade 22/22. Lokalise `is_reviewed`-flagga returnerade HTTP 403 (ingen behörighet att ändra status). Root-TMX validerar med 64 432 poster; alla 23 HA/MA-TMX ligger direkt i reporoten och inga i undermappar; SHA-256 `8bd3478c2cc0465dfd5494340ef388a7cc18f9827313a0fd66fc55e1dac5d4af`. Nästa position: **36 518**; Core-granskningen fortsätter. [Full rapport](2026-12-01-reviewed-core-gap-0299-position-36398-36517/report.md).

## 2026-12-01 – batch 0298 (position 36 278–36 397)

120/120 poster radgranskade mot live-Lokalise och Core `45570187c1096169efe67aad1dcf0890aef6f935`: 88 direkta källmatchningar, 28 referenser (28/28 live-matchade), 2 äldre Bosch Alarm-fel mappade till exakta aktuella Blink-källor och 2 historiska Rehlko-nycklar normaliserade från felstavningen `maintainance` till aktuella `maintenance`-nycklar. Nio rättelser sparades och API-lästes tillbaka: Wallbox-läge, API-böjning, Supervisor-versaler, säkerhetskopieringstitlar och Rehlko-generatorns provkörningar. Tomma mål, pluraler, platshållaravvikelser och obekräftade värden: 0. `svlang` skrivregler och svengelska utan fynd. Root-TMX validerar med 64,419 TU; nio värden uppdaterade, SHA-256 `70899df3ffe1a78bc8d5d963009b87badc0b3a914f2893d91869860d9a0483e5`. Nästa position: **36 398**. [Full rapport](2026-12-01-reviewed-core-gap-0298-position-36278-36397/report.md).

## 2026-12-01 – batch 0297 (position 36 158–36 277)

120/120 poster radgranskade mot live-Lokalise och Core `45570187c1096169efe67aad1dcf0890aef6f935`: 76 direkta källmatchningar, 30 referenser (30/30 live-matchade), 3 exakta historiska selector-alias till aktuell `reactive_energy`-etikett, 3 SmartThings-driftlägen spårade via aktuell `OPERATION_MAP_TO_HA`-kod till canonical vattenberedarlägen och 8 utfasade/historiska SmartThings-varningsnycklar utan aktuell Core-källa. Åtta fel/otydliga värden korrigerades och API-lästes tillbaka. Tomma mål, pluraler, platshållaravvikelser och obekräftade värden: 0. `svlang` skrivregler utan fynd; de två svengelska-markeringarna var `{items}`-platshållare. Root-TMX validerar med 64,419 TU; åtta värden uppdaterade/tillagda, SHA-256 `bc25a15012251ffd88028536e40b6df0fd7dedb65d05744c222ba9da5848aeed`. Nästa position: **36 278**. [Full rapport](2026-12-01-reviewed-core-gap-0297-position-36158-36277/report.md).

## 2026-12-01 – batch 0296 (position 36 038–36 157)

120/120 poster radgranskade mot live-Lokalise och Core `45570187c1096169efe67aad1dcf0890aef6f935`: 78 direkta källmatchningar, 16 referensanvändningar och 26 äldre källvägar. De 24 Miele-koderna mappades via aktuell `PlatePowerStep`-enum; 2 Fronius-etiketter är uppdelade i aktuell Core-källa. Tre Miele-värden rättades och API-lästes tillbaka. Tomma mål, pluralproblem, platshållaravvikelser och obekräftade mål: 0. `svlang` utan skrivregel- eller anglicismfynd. Hunspell-böjningsflaggor för `bortaläge` korrigerade och fyra former verifierade i båda ordböckerna. Root-TMX uppdaterad med tre spårbara Miele-poster. Nästa position: **36 158**. [Full rapport](2026-12-01-reviewed-core-gap-0296-position-36038-36157/report.md).

## 2026-12-01 – batch 0295 (position 35 918–36 037)

120/120 poster radgranskade mot live-Lokalise och Core `45570187c1096169efe67aad1dcf0890aef6f935`: 89 direkta källmatchningar, 16 referenser och 15 äldre källsökvägar. Åtta mappades till exakta aktuella källsträngar, en Teslemetry-term till en semantiskt närliggande aktuell sträng och sex saknar motsvarighet i källrevisionen. Fyra Bluesound-varningar korrigerades och lästes tillbaka. Referenser 16/16 matchar; tomma mål, pluralproblem, platshållaravvikelser och obekräftade mål: 0. Root-TMX validerar med 64 413 TU, fyra tillagda enheter, SHA-256 `b68f516335ae1987769cff04a6ecb32b6f2ea9693205011f0741b9e5379a42ea`. Hunspell-sv fick två ord och regressionstäckning; ingen release. Nästa position: **36 038**. [Full rapport](2026-12-01-reviewed-core-gap-0295-position-35918-36037/report.md).

## 2026-12-01 – batch 0294 (position 35 798–35 917)

120/120 poster radgranskade mot live-Lokalise och Core `45570187c1096169efe67aad1dcf0890aef6f935`: 45 direkta källmatchningar, 38 referensanvändningar och 37 äldre sökvägar mappade till aktuella identiska Core-källor. Alla 38 referenser verifierade mot live-ägare; alla 37 alias matchar både aktuell engelsk text och svensk live-översättning. 13 ändringar i intervallet och en retroaktiv gemensam feltext sparades och lästes tillbaka. Tomma mål, pluralproblem, platshållaravvikelser och obekräftade mål: 0. Root-TMX validerar med 64 409 enheter; 14 berörda poster spårade, SHA-256 `d8e3d8f5bbf1d9fa724aedab5be91b2a67399575c2054ec6986aef9de8faeaff`. En gammal TMX-dublett med URL i källnyckelfältet rensades. Nästa position: **35 918**. [Full rapport](2026-12-01-reviewed-core-gap-0294-position-35798-35917/report.md).

## 2026-12-01 – batch 0293 (position 35 678–35 797)

120/120 poster radgranskade mot live-Lokalise och Core `45570187c1096169efe67aad1dcf0890aef6f935`: 108 direkta källmatchningar och 12 referensanvändningar, samtliga live-matchade mot 8 ägare. Alla hade tidigare rapportspår; snapshotjämförelsen gav 0 värdeskillnader och en nyckel som saknades i snapshoten. 19 korrigeringar sparades och API-lästes tillbaka. Tomma mål, pluralproblem, platshållaravvikelser och obekräftade mål: 0. Root-TMX validerar med 64 402 TU och 19 ändrade/tillagda värden, SHA-256 `05d5d5779d5f231804a58aa054ff2bf5383d5a54833e79e2feb629c4c206b980`; HA/MA TMX ligger direkt i swedish-tm-roten. API-indexet har 77 969 nycklar (77 949 aktiva); 42 nya nycklar ligger sist i kön. Nästa position: **35 798**. [Full rapport](2026-12-01-reviewed-core-gap-0293-position-35678-35797/report.md).

## 2026-12-01 – batch 0292 (position 35 558–35 677)

120/120 poster radgranskades: 81 aktuella källmatchningar, 35 live-verifierade referenser och 4 äldre Teslemetry-sökvägar mappade till verifierad aktiv källa. 25 ändringar inom intervallet och en retroaktiv gemensam referensägare sparades/lästes tillbaka. Alla 35 referenser matchar efter ändringen; tomma mål, pluralproblem, platshållaravvikelser och obekräftade översättningar: 0. Jämförelse mot 2026-11-26-snapshot gav 0 värdeskillnader bland arkiverade nycklar; 5 saknades i snapshoten. TMX `sv-home-assistant-core-lokalise-verified-canonical-2026-12-01.tmx` validerar med 64 401 TU; 26 ändrade/tillagda segment; SHA-256 `7697e56700b206657a29c0a41b8457e8c196b7a00ba3582567de8c6105b9aa9c`. Hunspell-sv kompletterades med `kylflänstemperatur`; ingen verktygsrelease skapades. Nästa position: **35 678**; Core-granskningen fortsätter. [Full rapport](2026-12-01-reviewed-core-gap-0292-position-35558-35677/report.md).

## 2026-12-01 – batch 0291 (position 35 438–35 557)

120/120 granskade: 106 källmatchningar, 2 referenser och 12 omlokaliserade historiska MQTT-sökvägar. Fyra ändringar i intervallet och två retroaktiva ägarrättelser sparades och lästes tillbaka. 44 äldre snapshotsskillnader upptäcktes och dokumenterades; inga duplicerade skrivningar gjordes. TMX: sex uppdaterade segment, 64 400 TU, SHA-256 `5781357d22ee51b1fc5fc7d6195b70671e65d59b81702f46e2857068c53810d7`. Nästa position: **35 558**. Full rapport: `2026-12-01-reviewed-core-gap-0291-position-35438-35557/report.md`.

## 2026-12-01 – batch 0290 (position 35 318–35 437)

120/120 poster granskades mot live-Lokalise, historiska rapporter och Core `45570187c1096169efe67aad1dcf0890aef6f935`: 91 direkta källmatchningar, 21 live-verifierade delade referenser och 8 historiska Stiebel Eltron-sökvägar utan aktiv exakt nod. En ändring — `component::miele::entity::sensor::program_phase::state::starch_stop` — sparades och lästes tillbaka: “Stärkelsestopp” → “Stärkningsstopp”, belagt i Mieles svenska manualer. Alla 120 har `is_unverified=false`; tomma mål, pluralproblem och platshållaravvikelser: 0. `svlang` passerade; facktermen “Termocentrifugering” bekräftas av Mieles svenska material. Root-TMX validerar med 64 400 TU, SHA-256 `b5b7fabd555d4fb9f93a0250ddf028631be2e40d4153c7bc0549da3e4ab08c12`. Full radrapport: `2026-12-01-reviewed-core-gap-0290-position-35318-35437/report.md`. Nästa position: **35 438**; granskningen fortsätter.

## 2026-12-01 – batch 0289 (position 35 198–35 317)

120/120 poster granskades rad för rad mot live-Lokalise, historik och Core `45570187c1096169efe67aad1dcf0890aef6f935`: 120 direkta källträffar, inga referenser eller saknade källvägar. Alla hade tidigare rapportspår; historiska värdesskillnader är redan API-verifierade och skrevs inte om. Tio måltexter korrigerades och API-lästes tillbaka. Samtliga 120 har `is_unverified=false`; tomma mål, pluralproblem och platshållaravvikelser: 0. `svlang` utan anglicismer eller skrivregelproblem; Hunspellflaggor var belagda fack-/produkttermer eller egennamn. Rot-TMX uppdaterad och validerad med 64 400 poster, SHA-256 `36703655cee7bf1cae8c11dcb31a25c5ffb2d7cc4f7d1c7f7c5419f6ede02a6d`. Full radrapport: `{folder}`. Nästa position: **35 318**; granskningen fortsätter.

## 2026-12-01 – batch 0288 (position 35 078–35 197)

120/120 strängar radgranskade mot live-Lokalise, historiska rapporter och Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`. Indexet omfattar 77 927 nycklar; nästa position är 35 198 och 42 730 indexpositioner återstår. Alla 120 är direkta källträffar och hade tidigare rapportspår. Alla API-lästes tillbaka med `is_unverified=false`; 11 korrigeringar sparades och lästes tillbaka, 109 direkta värden verifierades oförändrade. Tomma mål, pluralproblem och platshållarmissar: 0. Jämförelse med 2026-11-26-snapshots: 45 äldre sparade värden hade ändrats sedan dess; samtliga granskades på nytt. `svlang` passerade. Hunspell-SV uppdaterades med 15 verifierade Miele-/matord och produktnamn; 13 testfall och 14 stavningssubtester passerade, ingen paketrelease gjordes. HA-TMX i `yeager/swedish-tm`-roten: 64 400 poster, validering godkänd, SHA-256 `955f61e03f749f33e815a871e7a733eee42a763435dd32d64f0c9166dcb52f0c`. Fullständig radrapport: `Lokalise/2026-12-01-reviewed-core-gap-0288-position-35078-35197/report.md`. Granskningen fortsätter.

## 2026-12-01 – batch 0287 (position 34 958–35 077)

120/120 strängar radgranskade mot live-Lokalise, historiska rapporter och Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`. Indexet uppdaterades 2026-12-01: 77 927 nycklar; nästa position 35 078 och 42 849 indexpositioner återstår. 119 strängar matchar aktuell källtext direkt och en referensägare verifierades live. Alla 120 har `is_unverified=false` verifierat genom API-läsning; 26 korrigeringar sparades och lästes tillbaka, 93 direkta värden lämnades oförändrade och en referens verifierades utan ändring. Tomma mål, pluralproblem och platshållaravvikelser: 0. `svlang` hittade inga anglicismer eller skrivregelproblem. Hunspell-SV uppdaterades med `parisermorötter`; 13 testfall och 14 stavningssubtester passerade, ingen paketrelease gjordes. TMX i `yeager/swedish-tm`-roten: 64 400 poster, validering godkänd, SHA-256 `d1d69ab946a3f91ba6baa093712cbef4b7b8d808dcb8af0cc4d95deb813cdd5c`. Kvarstående uppföljning: osäker svensk motsvarighet till Mieles "top rib" i `meat_for_soup_back_or_top_rib`; befintlig text behölls. Fullständig radrapport: `Lokalise/2026-12-01-reviewed-core-gap-0287-position-34958-35077/report.md`. Granskningen fortsätter.

## 2026-12-01 – batch 0282 (position 34 358–34 477)

120/120 rader radgranskade mot live-Lokalise, tidigare snapshots och Core `45570187c1096169efe67aad1dcf0890aef6f935`. Alla 120 hade tidigare granskningsspår. 102 direkta/exakta källmatchningar (15 äldre sökvägar mappade till identisk engelsk text i aktuell Core), 15 referenser (15/15 liveägarmatchade) och 3 källvägar utan exakt aktuell nod. Åtta översättningsrader korrigerades; ytterligare en referens fick uppdaterad text via sin ändrade ESPHome-ägare. Alla 120 har `is_unverified=false` verifierat via API-readback; platshållarmissar/pluralproblem: 0. Två äldre målskillnader jämfördes med tidigare snapshot och behölls efter ny källgranskning. `svlang` rent; Hunspell flaggade fyra legitima produkter/termer, som lades till och därefter gav 0 träffar efter kontroll utan platshållare. HA-TMX i `swedish-tm`-roten: 64 369 enheter, 16 tillagda, 7 befintliga EN/SV-par korrigerade, inga orelaterade ändringar; SHA-256 `d44e6fd94a78d2cbf97d39f9e82af2e12a338a501df3bc7348ff3f8773c14e00`. TMX-statusvalideraren rättades för historiskt API-lästlästa rader; ingen ny verktygspaketrelease. Nästa råindexposition: **34 478**; granskningen fortsätter.

## 2026-12-01 – batch 0281 (position 34 238–34 357)

120/120 rader radgranskade: 80 direkta Core-källmatchningar, 27 referenser (27/27 live-matchade) och 13 äldre nycklar utan exakt aktuell Core-nod. Alla 120 hade tidigare rapporter/snapshots och samtliga jämfördes igen; 29 äldre målsvikelser kontrollerades. Sju ändringar sparades och API-lästes tillbaka; alla 120 markerades verifierade (`is_unverified=false`) och lästes tillbaka via API. Tomma mål, pluralproblem och platshållaravvikelser: 0. `svlang`: inga skrivregel- eller anglicismfynd. Hunspell-SV uppdaterades med legitima svenska sammansättningar/böjningsformer; ytterligare efterkontroll av Hunspell-flaggan `kodförrådet` noterad. Imeon: nio äldre noder saknas i aktuell Core och nyare `monitoring_minute_*` är inte exakta motsvarigheter. Z-Wave-tilläggsnyckeln skiljer sig från aktuell apptext; tre Home Connect-noder saknas. Dessa följs upp utan automatisk ommappning. HA-TMX i `swedish-tm`-roten: 64 353 enheter, 2 tillagda och 8 befintliga EN/SV-par korrigerade; 0 orelaterade par ändrade. SHA-256 `4715096cbea1fa235d3ab07a4319a2980855f0760f4b1fb0367f3debeb4fbbf3`. Nästa råindexposition: **34 358**. Granskningen fortsätter.

## 2026-12-01 – batch 0280 (position 34 118–34 237)

120/120 poster radgranskade mot live-Lokalise, tidigare rapporter och aktuell Core `45570187c1096169efe67aad1dcf0890aef6f935`: 73 direkta källträffar, 36 referenser (36/36 matchar 33 liveägare) och 11 nycklar utan exakt aktuell Core-nod. Fem historiska SmartThings-texter rättades; alla fem ändringar API-lästes tillbaka. Alla 120 poster har verifierats med `is_unverified=false` och API-readback. 25 äldre målskillnader återgranskades; tomma mål/pluralposter/platshållarmismatchar: 0. Sex källuppföljningar dokumenteras. svlang: inga skrivregelfel; anglicismträffar endast `{items}`-platshållare. Hunspell-SV kompletterades med `broadcast` och `ostabiliserad`; verktygstester 22/22 (327 deltester), push `768a2de`, ingen ytterligare release idag. HA-TMX i repo-roten: 64 351 enheter, 8 tillagda, 1 EN/SV-par uppdaterat, 0 orelaterade par ändrade; SHA-256 `2ff1204b8ed2846a6bdfb82fb7cfc443f1f92c6f280cdbc0c170dd52ce728123`. Alla HA/MA-TMX ligger nu i `swedish-tm/`-roten (`swedish-tm/main` `29caad9a`); rapporter enbart i `yeager/translations`. Nästa råindexposition: **34 238**; nyckelindex innehåller 77927 poster och granskningen fortsätter.

## 2026-12-01 – batch 0250 (position 30 518–30 637)

120 poster granskade: 75 direkta strängar, 34 referenser live-verifierade mot 28 ägare och 11 äldre nycklar utan aktuell källväg. 15 direkta korrigeringar sparades och API-lästes tillbaka. Alla referensmål matchade; tomma mål och placeholder-avvikelser: 0. TMX validerar med 64 074 enheter; SHA-256 `b79cb9c2a51db60d93621acd84ecb95fdfba732123db2fbb436b65333874ad71`. `svlang` naturlighet 10/10; Hunspell-fynd var produktnamn/platshållare. Nästa råindexposition: 30 638; ingen kvar-räkning anges.

## 2026-12-01 – batch 0249 (position 30 398–30 517)

120 poster granskade: 60 direkta strängar, 51 referenser live-verifierade mot 34 ägare och 9 äldre nycklar utan aktuell källväg. 23 ändringar (13 direkta och 10 Sensibo-referenser) sparades i Lokalise och API-lästes tillbaka. Alla referensmål matchar nu; tomma mål och placeholder-avvikelser: 0. TMX validerar med 63 969 enheter; SHA-256 `4f78388b4199fec8d24721206ef2e6a1a7bc9616d37f408c2602c2e109cceae0`. `svlang` naturlighet 10/10; Hunspell-fynd var endast placeholderfragment. Nästa råindexposition: 30 518; ingen kvar-räkning anges.

## 2026-12-01 – batch 0248 (position 30 278–30 397)

120 poster granskade: 33 direkta strängar, 86 referenser live-verifierade mot 36 ägare och 1 äldre MCP-beskrivning utan aktuell källväg. Sex korrigeringar sparades och API-lästes tillbaka. Källsökaren rättades för HA:s äldre `state_attributes::options::state`-form; 17 GIOS-alias verifierades (6 direkta, 11 referenser), plus ett äldre MCP-fältnamn mot dess nuvarande gemensamma ägare. Alla referensmål matchade. TMX validerar med 63 858 enheter; SHA-256 `76359e3f6d64fbdf384d1378f39fdc2bd6f678342960380d6c73b7fbd3cdccb7`. `svlang` naturlighet 10/10; Hunspell-fynd var akronym/platshållare; FOSS-termbasen bekräftade API-nyckel. Nästa råindexposition: 30 398; ingen kvar-räkning anges.

## 2026-12-01 – batch 0248 (position 30 278–30 397)

120 poster granskade: 33 direkta källsträngar, 85 referenser live-verifierade mot 35 ägare och 2 äldre MCP-nycklar utan aktuell källväg. Sex korrigeringar sparades och API-lästes tillbaka. Den automatiska källgranskaren utökades för att känna igen HA:s äldre `state_attributes::options::state`-form mot aktuell `state::`-sökväg; 17 GIOS-alias verifierades därigenom (6 direkta, 11 referenser). Alla referensmål matchade. TMX validerar med 63 858 enheter; SHA-256 `76359e3f6d64fbdf384d1378f39fdc2bd6f678342960380d6c73b7fbd3cdccb7`. `svlang` 10/10 naturlighet; Hunspell-fynd var akronym/platshållare; termen `API-nyckel` bekräftad i FOSS-termbasen. Nästa råindexposition: 30 398; ingen kvar-räkning anges.

## 2026-12-01 – batch 0247 (position 30 158–30 277)

120 poster granskade: 69 aktuella direkta strängar, 22 referenser live-verifierade mot 22 ägare och 29 nycklar vars gamla sökväg inte är en textnod i aktuell Core. Tio direkta korrigeringar sparades och API-lästes tillbaka. Två gamla Roborock-beskrivningar är tomma i både EN och SV; Swiss Public Transport/KNX har omstrukturerade källvägar som kräver aliasavstämning. Placeholder-avvikelser och olösta referenser: 0. TMX validerar med 63 740 enheter; SHA-256 `214d7b0354dfab0d48886a322367dcadbfeed1ac105f9089968de57eb96446e0`. Nästa råindexposition: 30 278; ingen kvar-räkning anges. Se batchens rapport och JSON-underlag.

## 2026-12-01 – batch 0246 (position 30 038–30 157)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 111 direkta strängar, 7 referenser live-verifierade mot 7 ägare och 2 äldre nycklar utan aktuell källväg. 25 rättelser sparades och API-lästes tillbaka, flera i Music Assistant och Fronius. Alla referensmål matchade; tomma mål, pluralformer och placeholder-avvikelser: 0. Två Fronius-termer är fortsatt osäkra. TMX validerar med 63 662 enheter; SHA-256 `7d81682585536850af91f2cb493ea958448e253d7e279118967367ed65608677`. Nästa råindexposition: 30 158; ingen kvar-räkning anges. Se batchens rapport och JSON-underlag.

## 2026-12-01 – batch 0245 (position 29 918–30 037)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 111 direkta strängar, 6 referenser live-verifierade mot 5 ägare och 3 äldre nycklar utan aktuell källväg. 29 rättelser sparades och API-lästes tillbaka. Alla referensmål matchade; tomma mål, pluralformer och placeholder-avvikelser: 0. En Fronius-term står som osäker uppföljning. TMX validerar med 63 549 enheter; SHA-256 `c817900f4284577851f26ffeadd0ec20900c53acca926837788bf8aa31b92bb2`. Nästa råindexposition: 30 038; ingen kvar-räkning anges. Se batchens rapport och JSON-underlag.

## 2026-12-01 – batch 0244 (position 29 798–29 917)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 92 direkta strängar, 20 referenser live-verifierade mot 17 ägare och 8 äldre nycklar utan aktuell källväg. 17 korrigeringar sparades i Lokalise och API-lästes tillbaka. Alla referensmål matchade; tomma mål, pluralformer och placeholder-avvikelser: 0. TMX validerar med 63 440 enheter; SHA-256 `bed210888f0cb00bd69d6f3b88fdb7b52ef072279559ddab204375fa7b74ed3c`. Nästa råindexposition: 29 918; ingen kvar-räkning anges. Se batchens rapport och JSON-underlag.

## 2026-12-01 – batch 0243 (position 29 678–29 797)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 88 direkta strängar, 21 referenser live-verifierade mot 14 ägare och 11 äldre nycklar utan aktuell källväg. 16 fel eller källversionsavvikelser korrigerades i Lokalise och API-lästes tillbaka. Alla referensmål matchade; tomma mål, pluralformer och placeholder-avvikelser: 0. `SI corrosive` står som produktterm att kontrollera. TMX validerar med 63 338 enheter; SHA-256 `ab34e1fbb38a2d68d6c42f5854230e677635c68c4bea9ef9321e068f6ef20141`. Nästa råindexposition: 29 798; ingen kvar-räkning anges. Se batchens rapport och JSON-underlag.

## 2026-12-01 – batch 0242 (position 29 558–29 677)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 56 direkta källsträngar, 45 referenser live-verifierade mot 21 unika ägare och 19 historiska poster utan aktuell källväg. Två Russound-referensvärden korrigerades i Lokalise och API-lästes tillbaka. Alla 45 referensmål matchar nu; tomma mål, pluralformer och placeholder-avvikelser: 0. TMX validerar med 63 269 enheter, SHA-256 `3700626d05c5f7ba9b9ca8cbe86c3075d366535c3421679ed432109e08ac0f16`. Nästa råindexposition: 29 678; detta är inte en kvar-räkning. Se rapporten och JSON-underlagen för batch 0242.

## 2026-12-01 – batch 0218, aktiv nyckelkö

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 76 direkta källsträngar, 39 referenser (39/39 live-matchade mot 28 ägare) och fem tidigare dokumenterade nycklar utan aktuell källväg. 33 rättelser sparades och API-lästes tillbaka. Tre aktiva poster återkontrollerades från äldre rapporter. Inga tomma mål, pluralrader eller platshållarmissar. `svlang` rent; Hunspell flaggade endast `size` i platshållaren `{size}`. TMX validerar med 60 860 enheter; SHA-256 `808653abc71fb729234b561a564c051c688124e144d29535385adeb3a1b9f97e`. Nästa råindexposition: 26 798. Kvar-räkningen är fortsatt indragen tills fullständig nyckelavstämning är klar. Se `2026-12-01-reviewed-core-gap-0218-position-26678-26797-report.md` och JSON-underlagen.

## 2026-12-01 – batch 0217, aktiv nyckelkö

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 73 direkta källsträngar, 32 referenser (32/32 live-matchade mot 23 ägare) och 15 tidigare dokumenterade nycklar utan aktuell källväg. 20 direkta rättelser sparades och API-lästes tillbaka. Fyra aktiva nycklar fanns i äldre rapporter och återkontrollerades. Tomma mål, pluralrader och platshållarmissar: 0. `svlang` rent. TMX validerar med 60 745 enheter; SHA-256 `16c42305e7fdd9dacbd4d1593de9338fc611c2c75613f50b59c9155c45fb1332`. Nästa råindexposition: 26 678. Råpositioner räknas inte som ogranskade poster; kvar-räkningen är indragen tills fullständig nyckelavstämning är klar. Se `2026-12-01-reviewed-core-gap-0217-position-26558-26677-report.md` och JSON-underlagen.

## 2026-12-01 – indexomräkning korrigerad och batch 0216

En kontroll upptäckte att den tidigare kvar-siffran 51 443 inte var verifierad: den bygger på råpositioner utan full deduplicering mot äldre granskningsrapporter och blandar indexmetoder. Den ska inte användas som aktuell täckningsgrad. Färsk Lokalise-lista: 77 880 nycklar totalt, 77 860 synliga/aktiva; totalen redan granskad är ännu inte tillförlitligt omräknad. Från och med denna rapport betyder positionsintervall råindexpositioner, inte antal återstående strängar. Nästa råindexposition efter denna batch: 26 558.

120 nycklar granskades mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 55 direkta källsträngar, 63 referenser verifierade mot 32 unika live-ägare och två tidigare dokumenterade nycklar utan aktuell källväg. 11 direkta värden korrigerades; en tolfte Lokalise-översättning ändrades automatiskt när den delade referensägaren uppdaterades. Alla 12 ändringar API-lästes tillbaka. Tomma mål, pluraler och platshållarmissar: 0. `svlang` rent. Hunspell-ordet `avlarmning` verifierades mot svensk alarmterminologi, lades till i båda ordböckerna och regressionerna; sv_SE-sviten passerade 22 tester. Kanonisk TMX validerar med 60 651 enheter; SHA-256 `51ad4dfa6dc1b0370723bbcf5734873f93a3c7d3f4f9105d2a3e0130dbc31cee`. Detaljer: `2026-12-01-reviewed-core-gap-0216-position-26438-26557-report.md` och JSON-underlagen.

## 2026-12-01 – indexuppdatering

En ny Lokalise API-hämtning hittade 26 nycklar efter tidigare indexposition 77 854. De har lagts till sist i indexet på position 77 855–77 880; äldre positioner är oförändrade. Uppdaterat totalt index: 77 880. Batch 215 avslutades på 26 437; nästa position är 26 438 och **51 443 återstår**. Se `2026-12-01-lokalise-key-index-refresh-77880.md`.

## 2026-12-01 – batch 215 (position 26 318–26 437)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 89 direkta källmatchningar (84 utan tidigare granskningsspår), 20 referensanvändningar (20/20 live-matchade mot 14 ägare) och 11 tidigare dokumenterade historiska nyckelvägar utan aktuell källtext. 47 rättelser sparades och API-återlästes; 37 nya direkta poster verifierades utan ändring. Åtta historiska rader har 29 live-verifierade exakta motsvarighetspar; tre saknar aktuell motsvarighet och kräver uppföljning. Tomma mål, pluralposter, platshållaravvikelser och källmismatchar: 0. `svlang` skrivregler och svengelska: inga fynd; Hunspell flaggade endast produktnamn och kod-/URL-delar. HA-TMX validerar med 64 597 enheter. Nästa position **26 438**; **51 443 återstår**. Se `2026-12-01-reviewed-core-gap-0215-position-26318-26437-report.md` och underlagen.

## 2026-12-01 – batch 214 (position 26 198–26 317)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 89 direkta källmatchningar (87 utan tidigare granskningsspår), 15 referenser (15/15 live-matchade mot 14 ägare) och 16 tidigare dokumenterade historiska nyckelvägar utan aktuell källtext. 36 rättelser sparades och API-återlästes; 51 nya direkta poster verifierades utan ändring. De 16 historiska posterna har 12 exakta, live-verifierade EN/SV-motsvarighetspar i tre grupper; 13 poster saknar verifierad aktuell motsvarighet och står kvar för uppföljning. Tomma mål, pluralposter, platshållaravvikelser och källmismatchar: 0. `svlang` skrivregler och svengelska: inga fynd; Hunspell flaggade endast `name` och `phase` ur platshållaren `{phase_name}`. HA-TMX validerar med 64 550 enheter efter 34 tillägg och två uppdateringar. Nästa position **26 318**; **51 537 återstår**. Se `2026-12-01-reviewed-core-gap-0214-position-26198-26317-report.md` och underlagen.

## 2026-12-01 – batch 213 (position 26 078–26 197)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 88 direkta källmatchningar, varav 84 tidigare orapporterade; 21 referenser (21/21 live-matchade mot 15 ägare); 11 historiska källvägar, varav tio har verifierad aktiv motsvarighet och en WeHeat-post saknar exakt mål. 36 rättelser sparades och API-återlästes. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` utan skrivregel- eller anglicismfynd. Hunspell-SV kompletterades med `Varmvattenhysteres`, `frånslag`, `Zigbee-flashläge` och `17TRACK`-former; testsviten 22/22 godkänd. Den samlade kanoniska TMX-filen validerar med 64 516 enheter efter live-avstämning mellan de två tidigare TMX-kopiorna. Nästa position 26 198; 51 657 återstår. Se `2026-12-01-reviewed-core-gap-0213-position-26078-26197.md` och JSON-underlagen.

## 2026-12-01 – batch 212 (position 25 958–26 077)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 100 direkta källmatchningar, varav 83 tidigare orapporterade; 14 referenser (14/14 live-matchade mot 13 ägare); 6 historiska källvägar utan aktiv källa, varav två har verifierad aktuell motsvarighet. 29 rättelser sparades och API-återlästes. Fyra äldre emonCMS-poster behöver fortsatt källuppföljning. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` utan skrivregel- eller anglicismfynd. Hunspell-SV kompletterades med `rumsbörvärde` och `röstkön`; testsviten 22/22 godkänd. TMX formatvaliderad: 60 539 enheter. Nästa position 26 078; 51 777 återstår. Se `2026-12-01-reviewed-core-gap-0212-position-25958-26077.md` och JSON-underlagen.

## 2026-12-01 – batch 211 (position 25 838–25 957)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 91 direkta källmatchningar, varav 87 tidigare orapporterade; 23 referenser (23/23 live-matchade mot 6 ägare); 6 historiska källvägar, med 3 exakta aktuella källkandidater och 2 verifierade live-motsvarigheter. 28 rättelser i blocket sparades och API-återlästes, inklusive två retroaktiva LG ThinQ-rättelser. Under TMX-avstämningen upptäcktes och rättades även en äldre IronOS-sträng med felaktiga Markdown-mellanslag; den sparades och återlästes. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` utan skrivregel- eller anglicismfynd; Hunspell markerade endast egennamn, kod och platshållare. Review-flaggor lämnades orörda. TMX: 64 467 enheter, SHA-256 `53160f3b3fddbb1589550bf48e98638b59a5d78f41f1c3cb0874ac02fdb4b48a`. Nästa position 25 958; 51 897 återstår. Se `2026-12-01-reviewed-core-gap-0211-position-25838-25957.md` och JSON-underlagen.

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 91 direkta källmatchningar, varav 87 tidigare orapporterade; 23 referenser (23/23 live-matchade mot 6 ägare); 6 historiska källvägar, med 3 exakta aktuella källkandidater och 2 verifierade live-motsvarigheter. 28 rättelser sparades och API-återlästes, inklusive två retroaktiva LG ThinQ-rättelser. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` utan skrivregel- eller anglicismfynd; Hunspell markerade endast egennamn, kod och platshållare. Review-flaggor lämnades orörda. TMX: 64 467 enheter, SHA-256 `ece2064f0651956569f65962a94cb0068185d9ed1eafdc4b4eeb6c9bed997247`. Nästa position 25 958; 51 897 återstår. Se `2026-12-01-reviewed-core-gap-0211-position-25838-25957.md` och JSON-underlagen.

## 2026-12-01 – batch 196 (position 24 038–24 157)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 77 källmatchningar, 34 referenser och 9 saknade källvägar (8 tidigare rapporterade). 28 ändringar sparades/återlästes; 52 direktmatchade värden verifierades oförändrade. Alla referenser matchade live; tomma mål: 0, pluralobjekt: 1 (one/other bevarade), platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,852 enheter, SHA-256 `5708f5bbbb28120f8f9bcc905fb0b66b6cad4d90645051084e5b892497926f71`. Validatorn korrigerades för plural-JSON. Nästa position 24,158; 53,697 återstår. Se `2026-12-01-reviewed-core-gap-0196-position-24038-24157-report.md`.

## 2026-12-01 – batch 195 (position 23 918–24 037)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 60 källmatchningar, 46 referenser och 14 tidigare rapporterade saknade källvägar. 33 ändringar sparades/återlästes; 30 direktmatchade värden verifierades oförändrade. Alla referenser matchade live; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,745 enheter, SHA-256 `a0300fc407235f6522aab2c1c7d93b01cd80fe4da622a40df689855b79af3f27`. Nästa position 24,038; 53,817 återstår. Se `2026-12-01-reviewed-core-gap-0195-position-23918-24037-report.md`.

## 2026-12-01 – batch 194 (position 23 798–23 917)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 69 källmatchningar, 42 referenser och 9 tidigare rapporterade saknade källvägar. 25 ändringar sparades/återlästes; 49 direktmatchade värden verifierades oförändrade. Alla referenser matchade live; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,627 enheter, SHA-256 `f06a7cbdbd82d80f9bfbb296bac4b5cfcb8d270d11599f32917eb0ddaf4a31ee`. Nästa position 23,918; 53,937 återstår. Se `2026-12-01-reviewed-core-gap-0194-position-23798-23917-report.md`.

## 2026-12-01 – batch 193 (position 23 678–23 797)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 89 källmatchningar, 26 referenser och 5 tidigare rapporterade saknade källvägar. 14 ändringar sparades/återlästes; 76 direktmatchade värden verifierades oförändrade. Alla 26 referenser matchade live efter en korrigering av Mealie-fältet; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,511 enheter, SHA-256 `51607b9a2720a3c67991c1e65940b689b52f2e68fa8325cc7b720aae6b12425d`. Nästa position 23,798; 54,057 återstår. Se `2026-12-01-reviewed-core-gap-0193-position-23678-23797-report.md`.

## 2026-12-01 – batch 192 (position 23 558–23 677)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 92 källmatchningar, 26 referenser och 2 tidigare rapporterade saknade källvägar. 35 ändringar sparades/återlästes; 57 direktmatchade värden verifierades oförändrade. Alla 26 referenser matchade live; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,412 enheter, SHA-256 `076bee3adfd6b2e3e74f4fcdc76dc770e45674aafa5b1006db563dffe8a4d92e`. Nästa position 23,678; 54,177 återstår. Se `2026-12-01-reviewed-core-gap-0192-position-23558-23677-report.md`.

## 2026-12-01 – batch 191 (position 23 438–23 557)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 74 källmatchningar, 23 referenser och 23 tidigare rapporterade saknade källvägar. 16 ändringar sparades/återlästes; 58 direkta värden verifierades oförändrade. Alla 23 referenser matchade live; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan är blockerad av kontots behörighet (`review: 0`), bekräftad av användaren. TMX: 62,294 enheter, SHA-256 `1e27ee2dc007580226295954afb9d6fd65a7135acc630ff55d494dfbd6640116`. Nästa position 23,558; 54,297 återstår. Se `2026-12-01-reviewed-core-gap-0191-position-23438-23557.md`.

## 2026-12-01 – batch 190 (position 23 318–23 437)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 73 källmatchningar, 32 referenser och 15 tidigare rapporterade saknade källvägar. 38 textändringar sparades/återlästes; 35 direkta värden verifierades oförändrade. Alla referenser matchar live; tomma mål, pluralposter och platshållaravvikelser: 0. **Lokalise Reviewed-flagga kunde inte ändras**: API 403, kontobehörighet `review: 0`. TMX: 62,183 enheter, SHA-256 `b9e743ff997e90789e9f9d25f255ea8f3253b4cb460a4f10c580d24abd905839`. Nästa position 23,438; 54,417 återstår. Se `2026-12-01-reviewed-core-gap-0190-position-23318-23437.md` och `2026-12-01-reviewed-core-gap-0190-position-23318-23437-review-flag-blocked.json`.

## 2026-12-01 – batch 189 (position 23 198–23 317)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 61 källmatchningar, 24 referenser och 35 tidigare rapporterade saknade källvägar. 25 ändringar sparades/återlästes; 36 direkta värden verifierades oförändrade. De 35 källvägarna finns som `source-path-follow-up` i TMX. Nya nycklar och retroaktiv MQTT-källsynk finns i `2026-12-01-lokalise-index-refresh-and-source-sync.md`. Tomma mål, pluralposter och platshållaravvikelser: 0. TMX: 62 081 enheter; SHA-256 `2010ad44a0595cda67ae4b93c5e1efc2279425aaa6a86fbfc86c4069832c3251`. Nästa position 23 318; 54 537 återstår. Se `2026-12-01-reviewed-core-gap-0189-position-23198-23317.md`.

## 2026-12-01 – batch 188 (position 23 078–23 197)

120 positioner granskade: 85 källmatchningar, 23 live-verifierade referenser och 12 tidigare rapporterade saknade källvägar. 30 ändringar sparades/återlästes; 55 direkta värden verifierades oförändrade. Inga tomma mål, pluralposter eller platshållaravvikelser. Fyra sent tillkomna Lokalise-nycklar verifierades och lades till i indexet. TMX efter batch 188: 61 958 enheter. Uppdaterad indexomfattning: 77 854 nycklar, 54 657 kvar efter batch 188. Se `2026-12-01-reviewed-core-gap-0188-position-23078-23197.md` och `2026-12-01-lokalise-index-refresh-and-source-sync.md`.

## 2026-12-01 – batch 188 (position 23 078–23 197)

120 positioner granskade: 85 källmatchningar, 23 live-verifierade referenser och 12 tidigare rapporterade saknade källvägar. 30 ändringar sparades/återlästes; 55 direkta värden verifierades oförändrade. Två Ecovacs-termer står som osäkra uppföljningar. Tomma mål, pluralposter och platshållaravvikelser: 0. TMX: 61 958 enheter; SHA-256 `9f9a47217159215f51dc99e0b4b2e92ea17a8e7b74323ffa797c96c4430ab49f`. Nästa position 23 198; 54 653 återstår. Se `2026-12-01-reviewed-core-gap-0188-position-23078-23197.md`.

## 2026-12-01 – batch 187 (position 22 958–23 077)

120 positioner granskade: 78 källmatchningar, 32 live-verifierade referenser och 10 historiskt rapporterade saknade källvägar. 31 ändringar sparades/återlästes, 47 direkta strängar verifierades oförändrade. Tomma mål, pluraler och platshållaravvikelser: 0. Hunspell-sv uppdaterades med *inod* och böjningar. TMX: 61 853 enheter; SHA-256 `417760431f7d886530d1cb2bfb4b8decaae234610b018ea19cd6ee5a596e9e5f`. Nästa position 23 078; 54 773 återstår. Se `2026-12-01-reviewed-core-gap-0187-position-22958-23077.md`.

## 2026-12-01 – batch 186 (position 22 838–22 957)

120 positioner granskade: 35 källmatchningar, 11 live-verifierade referenser och 74 historiskt rapporterade saknade källvägar. 12 ändringar sparades/återlästes; 23 direkta strängar verifierades oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 756 enheter; SHA-256 `300ce59d803ee8d49cd1f6b4398013f852e792455a24612ebff6b67e49f0c405`. Nästa position 22 958; 54 893 återstår. Se `2026-12-01-reviewed-core-gap-0186-position-22838-22957.md`.

## 2026-12-01 – batch 185 (position 22 718–22 837)

120 rader granskade: 66 källmatchningar, 34 live-verifierade referenser och 20 tidigare dokumenterade saknade källvägar. 19 ändringar i intervallet plus en retroaktiv Waze-korrigering sparades/återlästes; 47 direkta strängar oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 716 enheter; SHA-256 `51742fdea8a817ed617ed942053ec44c46e03c4d3fcf80bc5158fa4b5b196390`. Nästa position 22 838; 55 013 återstår. Se `2026-12-01-reviewed-core-gap-0185-position-22718-22837.md`.

## 2026-12-01 – batch 184 (position 22 598–22 717)

120 rader granskade: 51 källmatchningar, 40 live-verifierade referenser och 29 tidigare dokumenterade saknade källvägar. 14 rättelser sparade/återlästa; 37 direkta strängar oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 622 enheter; SHA-256 `9ebe12ea20f6b5da24ba4be54ce12fc8dfb065a2bb45a30fbee7105c82b4bc95`. Nästa position 22 718; 55 133 återstår. Se `2026-12-01-reviewed-core-gap-0184-position-22598-22717.md`.

## 2026-12-01 – batch 183 (position 22 478–22 597)

120 rader granskade: 78 källmatchningar, 34 live-verifierade referenser och åtta tidigare dokumenterade saknade källvägar. 34 rättelser sparade/återlästa; 44 direkta strängar oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 540 enheter; SHA-256 `1dbcdb819ec25d5e792f573b186b8add8673df75ca04fe386165e39ef817ec50`. Nästa position 22 598; 55 253 återstår. Se `2026-12-01-reviewed-core-gap-0183-position-22478-22597.md`.

## 2026-12-01 – batch 182 (position 22 358–22 477)

120 rader granskade: 81 källmatchningar, 30 live-verifierade referenser och nio tidigare rapporterade saknade källvägar. 21 ändringar sparade/återlästa; 60 direkta strängar oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 428 enheter; SHA-256 `6c6c78647474b576195c8f780c45c12d55198f7964a6689ccc822274fedcf773`. `is_reviewed`-flaggan gav HTTP 403. Nästa position 22 478; 55 373 återstår. Se `2026-12-01-reviewed-core-gap-0182-position-22358-22477.md`.

## 2026-12-01 – batch 181 (position 22 238–22 357)

120 rows reviewed: 91 source matches, 23 live-validated references and six previously reported missing source paths. 22 changes saved/read back; no empty targets, plurals or placeholder mismatches. Canonical TMX: 61,329 unique units. SHA-256 `9271c750b10ecdf1d87e37e3a6bb20d03933f38f2140152f3655fa179b547979`. Next position 22,358; 55,493 positions remain. See `2026-12-01-reviewed-core-gap-0181-position-22238-22357.md`.

## 2026-12-01 – batch 180 (position 22 118–22 237)

120 rows reviewed: 115 direct source matches, four live-validated references, one previously reported missing source path. Four changes saved/read back. No empty targets, plurals or placeholder mismatches. Canonical HA TMX: 61,216 unique units; validation passed. Next position 22,238; 55,613 index positions remain. Open follow-ups: Husqvarna `park_override` semantics and error suffixes `curr`/`dir`/`drive`. See `2026-12-01-reviewed-core-gap-0180-position-22118-22237.md`.

# Home Assistant Core – granskningsstatus

Senast uppdaterad: 2026-12-01. Senaste radgranskning: batch 179 (Lokalise-positioner 21 998–22 117); nästa position 22 118. Aktuell batchrapport: [`2026-12-01-reviewed-core-gap-0179-position-21998-22117.md`](2026-12-01-reviewed-core-gap-0179-position-21998-22117.md).

## Senaste batch 179

120 positioner granskades mot Core `e43044911650f7fb5e25d9b1a54a701264b8f14f`: 85 direkta källmatchningar, 16 referenser (16/16 verifierade efter ändringar) och 19 tidigare rapporterade nycklar utan aktuell källväg. 18 värden uppdaterades: 16 i batchen sparades och API-lästes tillbaka; två Husqvarna-eventalias utanför intervallet synkades automatiskt och verifierades live. 85 aktuella mål behölls. Aktiva tomma mål 0, platshållarmismatchar 0, pluralposter 0. `svlang skrivregler` utan fynd; inga Hunspell-ord lades till. Kanonisk TMX validerar med 61 129 enheter (59 946 Lokalise-ID:n, 1 183 äldre). Nästa position: 22 118. Alla 19 saknade källvägar är tidigare rapporterade och ingår inte i aktiv TMX. Husqvarna `curr`/`dir`/`drive` är kvar som termuppföljning.


Senast uppdaterad: 2026-12-01. Senaste radgranskning: batch 178 (Lokalise-positioner 21 878–21 997); nästa position 21 998. Aktuell batchrapport: [`2026-12-01-reviewed-core-gap-0178-position-21878-21997.md`](2026-12-01-reviewed-core-gap-0178-position-21878-21997.md).

## Senaste batch 178

120 positioner granskades mot Core `e43044911650f7fb5e25d9b1a54a701264b8f14f`: 77 direkta källmatchningar, 13 referenser (13/13 verifierade efter ändringar) och 30 tidigare rapporterade nycklar utan aktuell källväg. 31 svenska värden sparades och API-lästes tillbaka: 27 huvudnycklar och fyra generic camera options-referenser som inte synkades automatiskt. 59 övriga aktuella mål behölls. Aktiva tomma mål 0, platshållarmismatchar 0, pluralposter 0. `svlang skrivregler` utan fynd; inga Hunspell-ord lades till. Kanonisk TMX validerar med 61 044 enheter (59 861 Lokalise-ID:n, 1 183 äldre). Nästa position: 21 998. Alla 30 saknade källvägar är tidigare rapporterade och ingår inte i aktiv TMX.


Senast uppdaterad: 2026-12-01. För aktuell verifierad täckning, behörighetshinder och granskningsstatus, se [`Lokalise/CORE-REVIEW-STATUS.md`](Lokalise/CORE-REVIEW-STATUS.md).

# Home Assistant Core – aktuell granskningsstatus

## Pågående radgranskning i Lokalise

### Batch 177: 21758–21877

120 rader granskades mot Home Assistant Core `e43044911650f7fb5e25d9b1a54a701264b8f14f`: 77 direkta källmatchningar, 35 referenser (35/35 verifierade efter ändringar) och 8 tidigare rapporterade nycklar utan källväg. 35 mål korrigerades i slutläget: 34 API-sparningar/återläsningar och en automatisk referenssynkning. En kandidat för FYTA-fältet E-postadress återställdes till gemensamt referensvärde E-post. 77 mål behölls. Tomma mål 0, platshållarmismatchar 0, pluralposter 0. `svlang skrivregler` utan fynd; inga ordboksändringar. Kanonisk TMX validerar med 60 958 enheter (59 775 Lokalise-ID:n). Åtta källfrånvarande äldre nycklar dokumenteras separat och ingår inte i TMX. Nästa position: 21878. Rapport och JSON-underlag: `2026-12-01-reviewed-core-gap-0177-position-21758-21877.*`.

### Batch 176: 21638–21757

120 rader granskades mot Home Assistant Core `e43044911650f7fb5e25d9b1a54a701264b8f14f`: 99 direkta källmatchningar och 21 referenser (21/21 liveägare verifierade före och efter sparning). Inga källfrånvarande, tomma eller plurala mål och inga platshållarmismatchar. 43 korrigerings-/aliasposter verifierades: 39 texter skrevs och API-lästes tillbaka; fyra Xiaomi-alias synkades automatiskt när ägarna uppdaterades. 77 mål behölls. `svlang skrivregler` och Hunspell hittade inga fel. APCUPSD-mätvärden kontrollerades mot apcaccess-dokumentationen. Kanonisk TMX validerar med 60 851 enheter (59 668 Lokalise-ID:n). Xiaomi `antilock` och en felaktig engelsk Xiaomi-händelsetext är markerade som osäkra. Nästa position: 21758. Se `2026-12-01-reviewed-core-gap-0176-position-21638-21757.*`.
### Batch 175: 21518–21637

120 rader granskades mot Home Assistant Core `e43044911650f7fb5e25d9b1a54a701264b8f14f`: 87 direkta källmatchningar, 26 referenser (26/26 ägarmål verifierade) och 7 tidigare rapporterade nycklar utan aktuell källväg. 36 förbättringar sparades i Lokalise och API-lästes tillbaka. 77 aktuella mål behölls. Aktiva tomma mål 0, platshållarmismatchar 0, pluraler 0. `svlang skrivregler` utan fynd; inga ordlisteändringar behövdes. Kanonisk TMX validerar med 60 737 enheter (59 554 Lokalise-ID:n). Xiaomi BLE “Release antilock” kvarstår som termuppföljning. `is_reviewed`-flaggan kan inte sättas med API-rollen (HTTP 403 tidigare verifierat). Nästa position: 21638. Rapport och JSON-underlag finns i `2026-12-01-reviewed-core-gap-0175-position-21518-21637.*`.
### Batch 174: 21398–21517

120 rader granskades mot Home Assistant Core `e43044911650f7fb5e25d9b1a54a701264b8f14f`: 108 direkta källmatchningar, 8 referenser (8/8 ägarmål verifierade) och 4 tidigare rapporterade nycklar utan aktiv källväg. 30 rättelser sparades och API-återlästes; 78 direkta mål behölls. Aktiva tomma mål 0, platshållarmismatchar 0, pluraler 0 och källdrifter 0. `svlang` utan skrivregelfynd; Hunspell kompletterades med `Elmax` och `KD101`, 21/21 tester passerade. Kanonisk TMX validerar med 60 627 enheter (59 444 Lokalise-ID:n). `is_reviewed` nekas fortsatt av API (HTTP 403). Nästa position: 21518. Rapport och JSON-underlag finns i `2026-12-01-reviewed-core-gap-0174-position-21398-21517.*`.
### Batch 173: 21278–21397

120 Lokalise-rader granskades mot HA Core 7c74666feee00510df9b690fd6bcbdc5cc40e700: 77 aktuella källmatchningar, 32 referensanvändningar (alla 32 mål verifierade) och 11 tidigare rapporterade nycklar utan aktuell källväg. 34 ändringar sparades och API-lästes tillbaka. Aktiva tomma mål 0, platshållarmismatchar 0 och pluralposter 0. `svlang` utan skrivregelfynd; Hunspell-sv uppdaterades med verifierade Ambi/Ambiclimate-, Logi Circle-, Logitech- och Safe Protect-namn, testsviten passerade 20/20. TMX validerad: 60 518 poster (59 335 Lokalise-ID). Osäkert: historisk pluralmetadata vid position 21358 saknar källväg; Ecovacs `border_switch` saknar dokumentation. is_reviewed-flaggan nekas via API (HTTP 403). Nästa position: 21398. Se `2026-12-01-reviewed-core-gap-0173-position-21278-21397.md` och underlagen.

## Aktuell käll- och Lokalise-avstämning · 2026-11-29

## Aktuellt verifierat läge · 2026-11-29

- Aktuell Core-källa har **68 569** strängnycklar. Färskt Lokalise-index: **77 746** poster, varav **77 726 aktiva**.
- **68 366** har exakt nyckelnamn och både engelsk och svensk text. Ytterligare **198** har redan sparade EN/SV-par men nyckelnamnet har ett extra kolon (`:::`) före enumvärdet. De är alltså inte saknade översättningar; Lokalise-nycklarna behöver namnändras för att matcha källan.
- **1** aktuell källnyckel saknas faktiskt i Lokalise (LaMetric `Win 2`). Fyra källblad täcks via befintliga parent-/pluralnycklar eller referenser. Fullständig uppdelning och nyckellista finns i `2026-11-29-current-core-source-key-coverage.md` och `2026-11-29-current-core-key-reconciliation.json`.
- Utöver 198 felaktigt namngivna poster täcks fyra blad via befintliga referens-/pluralnycklar. Effektiv täckning är **68 568/68 569**; en LaMetric-nyckel saknas. Nyckelhantering blockerad: API-användaren är `Member` utan `Manage keys`; Lokalise kräver den adminrätten för både namnändring och skapande. Se [Update a key](https://developers.lokalise.com/reference/update-a-key) och [Create keys](https://developers.lokalise.com/reference/create-keys).
- Tre engelska Lokalise-källposter såg olika ut i rå serialisering (Lyric och två Telegram-beskrivningar), men alla blir exakt lika efter normalisering av escaped newline; semantisk källdrift är 0. De 32 ofullständiga posterna är metadataåtgärder: 18 nycklar pekar på containerobjekt och 14 källvägar saknas; 24 mål är tomma och åtta har gamla Tom/Tomma-testvärden. Ingen är en aktuell strängbladnyckel. Radlistan finns i 2026-11-29-nonleaf-and-orphan-metadata-review.md. **9 360** aktiva nycklar saknar exakt aktuell motsvarighet: 198 har felaktig kolonform, två är plural/options-ägarnycklar, 8 646 har historisk källträff i 2024+-historik eller ögonblicksbilder. Ytterligare 57 äldre källblad hittades i release-taggar och två mellan taggarna. Av de återstående nycklarna mappar 339 äldre plattformnamn entydigt till aktiva aktuella Core-nycklar; deras svenska mål har jämförts (276 identiska, 63 olika), och de 63 källreferenserna har jämförts med ägarna: 62 matchade och Wolflink `start` avvek (`Start`/`Starta`). 116 saknade källhistorikträff i första inventeringen; 89 har nu semantiska motsvarigheter till aktuella källnycklar, 24 är tomma pluralbehållare utan textblad och tre historiska strängar har specifika uppföljningar. Detta är inte slutlig arkivbedömning. Se 2026-11-29-extra-active-key-source-history.md, 2026-11-29-extra-key-git-history-hits-2024plus.json och 2026-11-29-extra-key-release-tag-hits-pre2024.json samt 2026-11-29-extra-key-git-commits-pre2024.json; detta är inte slutlig arkivbedömning.
- De 75 tomma svenska mål som kunde mappas till aktuella källsträngar har radgranskats, sparats och lästs tillbaka via API. De 16 delade källreferenserna använder befintliga sparade svenska mål. Se `2026-11-28-empty-targets-75-reviewed.md` och `2026-11-28-empty-targets-75-api-readback.json`.
- Snapshot efter dessa skrivningar: **77 694** kompletta engelska/svenska par och 32 källtomma poster. Alla 68 366 aktuella Core-nycklar med exakt Lokalise-nyckelnamn har svensk måltext; därutöver täcks 202 blad via befintliga felstavade, parent-, plural- eller referensnycklar.
- Kanonisk Home Assistant-TMX validerar med **47 485 poster** (47 252 Lokalise-ID:n, 233 äldre källnycklar). Den innehåller nu även de två HDFury-rättelserna nedan, sparade och API-återlästa 2026-11-29.
- De två HDFury-måltexterna uppdaterades i Lokalise och lästes tillbaka: `Mode 1 - Splitter TX0/TX1 UPSCALE FRL5` → `Läge 1 – Splitter med uppskalning på TX0/TX1 (FRL5)` samt `Mode 4 - Matrix DOWNSCALE` → `Läge 4 – Matris med nedskalning`. Deras översättning-ID:n är `7455635678` och `7455635870`.
- HTML-terminologirapporten innehåller **216 termposter**, samtliga med kommentar. Senast verifierade tillägg omfattar Mieles Varmhållning, Plugwise-termerna Lufta kylkretsen och Lufta värmekretsen, E3/DC-termerna Förbikoppling av regleringen, Extern effektmätare för energipark och Energipark, Yamaha-namnet DTS Neo:6 Cinema samt arton kontextgranskade HA-etiketter. Rapporten: `../../TERMINOLOGY-REPORT-HA-MA-2026-11-29.html`.
- E3/DC `Control bypass`, `External farm` och `Farm` rättades och API-återlästes 2026-11-29 som `Förbikoppling av regleringen`, `Extern effektmätare för energipark` och `Energipark`. Registertypologi, E3/DC-manual och produktmaterial stöder kontexten. Kanonisk TMX och termbanken uppdaterades; TMX validerar. Beslutsjämförelsen finns i `2026-11-29-e3dc-term-review-resolution.tmx` och `2026-11-29-E3DC-Lunatone-terminology-followup.md`.
- Alla 198 felaktigt namngivna poster har färsk API-återläsning; engelsk källa matchar aktuell upstream, svensk text är ifylld. De 48 utan historisk språkgranskning har radgranskats; HDFury-felen ovan korrigerades. `svlang` och platshållarkontroller gav inga blockerande problem i granskade förslag. AUX-relä har lagts till i hunspell-sv arbetskopia och godkänns av båda ordböckerna.
- De 339 äldre plattformsnycklarna med entydig aktuell motsvarighet jämfördes ursprungligen: 276 mål var identiska och 63 skilde sig. Efter kontextgranskning har **26** rättelser i dessa aktuella mål sparats och API-återlästs. En färsk API-avstämning av alla 63 visar att **samtliga rekommendationer är live**; 50 mål skiljer sig fortfarande från den äldre texten. Yamaha `DTS Neo:6 Bio` fick först HTTP 403, men en ny GET följd av nytt PUT lyckades och återläsningen bekräftade `DTS Neo:6 Cinema`. ÖverKiz Sensor room behålls som `Rent` tills tillverkarens exakta semantik har bekräftats. WOLF:s officiella driftmanual bekräftar temperaturskillnaden för `Spreizung hoch`. Aktuella siffror finns i `2026-11-29-legacy-platform-current-api-recheck.json`; radkommentarerna och sparstatusen i `2026-11-29-legacy-platform-swedish-target-review.md`. Samtliga 63 aktuella engelska referenskällor har verifierats mot sina 33 ägare: 62 svenska mål matchade vid kontrollen och Wolflink `start` har en dokumenterad avvikelse (`Start`/`Starta`).
- Av de 116 historiskt omappade nycklarna har 89 semantiska mappningar (99 par på 97 aktuella nycklar: 75 identiska mål, 24 olika), 24 är tomma pluralbehållare, två PrusaLink-statusar är utgångna och en Powersensor-rad pekar på Frontend-lokalisering. Alla avvikelser har radkommentarer i `2026-11-29-unmapped-legacy-semantic-review.md`. En frontend-locale-uppföljning återstår för Powersensors tidigare `unknown`-mål; aktuell Core skickar `None` och Frontend äger visningen `state.default.unknown`. PrusaLink `cancelling`/`pausing` saknas i den Core-pinnade pyprusalink 3.0.0-enumen och är historiska arkivkandidater, inte aktiva Core-strängar. Se även `2026-11-29-unmapped-legacy-nonleaf-metadata-review.md` och `2026-11-29-unmapped-legacy-live-api-recheck.json`.
- Hunspell-SV felmarkerade den etablerade sammansättningen `värmekretspumpen`, belagd i svenska värmesystemmanualer. Termen och böjningarna lades till i den lokala ordlistearbetskopian; 19 tester passerar. Fyra föråldrade positiva testord som redan tagits bort ur ordlistan städades ur testkorpusen. Verktygsfixen publicerades på `yeager/hunspell-sv` i commit `cfa0fe9`; 19 tester passerade och ingen ny release gjordes.
- En separat live-delta på 3 310 ändringar är avstämd: 2 797 exakta tidigare granskningar, 512 följdgranskningar, 0 aktiva delta. Det är separat från de 203 källbladsavvikelserna: 198 felaktigt formaterade nycklar, fyra redan täckta blad och en saknad nyckel.

### Historiskt rapportglapp avstämt · 2026-11-29

- **71 897–72 016:** 120/120 aktiva poster kontrollerade på nytt. 95 direkta källtexter matchar; 24 referenser matchar alla liveägare. 119 mål återverifierades mot tidigare TM utan ändring. Powersensors `unknown` är spårat till Frontends gemensamma `state::default::unknown` (`Unknown` → `Okänd`) och kvarstår i TMX som `source-path-follow-up`, eftersom Core-källan returnerar `None`. Se `2026-11-29-reviewed-core-71897-72016.md` och QA/manifest.
- **72 017–72 136:** 120/120 kontrollerade; 99 direkta källor och 21 referenser till sju mål. Två iZone-etiketter ändrades från `Spjällets maxvärde/minvärde` till `Maximalt/Minimalt luftflöde`, enligt entiteternas procentbaserade `airflow_max`/`airflow_min`; båda API-återlästes. Övriga 118 mål matchar tidigare granskad TM. Se `2026-11-29-reviewed-core-72017-72136.md` och QA/manifest.
- **72 377–72 496:** 120/120 återverifierade; 90 direkta källor och 29 referenser till 20 ägare, alla ägartexter matchade live. 119 tidigare TM-par återbekräftades. Den äldre Music Assistant-vägen `entity::time::sleep_timer::name` har spårats till nuvarande `entity::select::sleep::name` med samma EN/SV-par och dokumenterats som `source-path-follow-up`. Hunspell-SV fick etablerade `parkopplingskod`-böjningar (19/19 tester). Inga andra Lokalise-mål ändrades. Se `2026-11-29-reviewed-core-72377-72496.md` och QA/manifest. Andra äldre intervall ska fortfarande inventeras; granskningen är inte klar.

- **72 137–72 256:** 120/120 revaliderade; 57 direkta källmatchningar och 63 referenser till 50 ägare, samtliga matchade live. Alla 120 käll-/målpar matchar tidigare granskad TM; inga Lokalise-mål ändrades. `okompenserade`-familjen kompletterades i Hunspell-SV med regressioner (19/19 tester). Se `2026-11-29-reviewed-core-72137-72256.md` och QA/manifest.

- **72 257–72 376:** 120/120 återverifierade; 66 direkta källmatchningar och 54 referenser till 34 mål. Samtliga referensägare matchar live, och tidigare granskade käll-/målpar är oförändrade. Inga Lokalise-mål ändrades. Se `2026-11-29-reviewed-core-72257-72376.md` och QA/manifest.

### Senaste batch · 2026-11-29

Block **77 657–77 746**: 90/90 poster granskade mot Core-revision `d196f8e1c81f381e13aff5c16173a065e4d63d8a` (76 direkta strängar, 14 referenser). Alla källor stämmer, referensmål verifierades hos ägarna och platshållare matchar 90/90. Sju ändringar sparades i Lokalise och API-återlästes. TMX:en uppdaterades till 42 468 poster (42 236 Lokalise-ID:n och 232 äldre nycklar). Se `2026-11-29-reviewed-core-77657-77746.md`, QA-JSON och TMX-manifest.

## Kvarstående arbete

1. Be en Lokalise-administratör rätta de 198 terminala extra kolon-nyckelnamnen och skapa den enda faktiskt saknade nyckeln component::lametric::selector::sound::options::win2 med förslaget Vinst 2. Nuvarande API-roll saknar `Manage keys`.
2. En administratör behöver arkivera eller rätta 32 källtomma metadata-poster (18 container-path, 14 saknade paths); åtta innehåller inaktuella Tom/Tomma-testvärden.
3. Kontrollera de 9 360 aktiva nycklarna utan motsvarighet i aktuell Core-källa mot äldre källarkiv och fastställ vilka som ska arkiveras.


Färsk nyckeltäckning och fullständig lista över saknade poster: `2026-11-29-current-core-source-key-coverage.md` och `.json`. Den tidigare Lokalise-indexgenomgången till position 77 656 och de daterade radbatcherna nedan är historik, inte bevis för att den nya upstream-revisionens saknade nycklar har importerats.

Batch 167: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 94 aktuella källmatchningar, 24 referenser (alla matchar) och 2 tidigare rapporterade poster utan direkt källväg. 33 ändringar sparade i Lokalise och API-lästa tillbaka. Platshållarmismatchar 0, tomma mål 0 och pluralformer 0. `svlang` utan fynd; Hunspell kompletterad med `Avluftstemperatur`, `TP-Link-uppgifter` och `UTC`, 20/20 tester passerade. TMX validerad: 59 910 poster (58 727 Lokalise-ID). Nästa position 20678. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0167-position-20558-20677.md`.


Batch 166: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 80 aktuella källmatchningar, 23 referenser (alla matchar) och 17 tidigare rapporterade poster utan direkt källväg. 27 ändringar sparade i Lokalise och API-lästa tillbaka. Platshållarmismatchar 0, tomma mål 0 och pluralformer 0. `svlang` utan fynd; Hunspell kompletterad med La Marzocco- och TechnoVE-former, 20/20 tester passerade. TMX validerad: 59 792 poster (58 609 Lokalise-ID). Nästa position 20558. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0166-position-20438-20557.md`.


Batch 165: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 87 aktuella källmatchningar, 17 referenser (alla matchar) och 16 tidigare rapporterade poster utan direkt källväg. 16 ändringar sparade i Lokalise och API-lästa tillbaka. Platshållarmismatchar 0, tomma mål 0 och pluralformer 0. `svlang` utan fynd; Hunspell kompletterad med containrar, Lutron-repeater, Life360, SpeakerHub, YoLink och Roborock-termer, 20/20 tester passerade. TMX validerad: 59 694 poster (58 511 Lokalise-ID). Nästa position 20438. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0165-position-20318-20437.md`.


Batch 164: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 86 aktuella källmatchningar, 22 referenser (alla matchar) och 12 tidigare rapporterade poster utan direkt källväg. 33 ändringar sparade i Lokalise och API-lästa tillbaka. Aktiva platshållarmismatchar 0, tomma mål 0 och pluralformer 0. `svlang` utan skrivregelfynd; Hunspell kompletterad med Withings- och Tedee-termer, 20/20 tester passerade. TMX validerad: 59 595 poster (58 412 Lokalise-ID). Nästa position 20318. En Netgear-term kräver källkontext; se rapporten. `is_reviewed` är fortsatt blockerat av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0164-position-20198-20317.md`.


Batch 163: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 82 aktuella källmatchningar, 33 referenser (samtliga 33 kanter matchar) och 5 tidigare rapporterade nycklar utan direkt källväg. 43 ändringar sparade i Lokalise och API-lästa tillbaka. Aktiva platshållarmismatchar 0, tomma mål 0 och pluralformer 0. `svlang` utan skrivregelfynd; Hunspell uppdaterad med `EVSE` och `Laddpunktstimer`, 20/20 tester passerade. TMX validerad: 59 502 poster (58 319 Lokalise-ID). Nästa position 20198. `is_reviewed` kvarstår som API-behörighetshinder (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0163-position-20078-20197.md`. Alla fem källvägsärenden fanns redan rapporterade.


Batch 162: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 83 aktuella källmatchningar, 30 referenser (alla matchar) och 7 poster utan aktiv källtext. 34 ändringar sparade och API-lästa tillbaka. Bland aktiva strängar: platshållarmismatch 0, tomma mål 0, pluralformer 0. `svlang` utan skrivregelfynd; Hunspell kompletterad med API-token och produkt-/paketnamn, 20/20 tester passerade. TMX validerad: 59 397 poster (58 214 Lokalise-ID). Tre Swiss Public Transport-nycklar mappade till nya Core-nycklar vid positionerna 77290, 77293 och 77302. Nästa position 20078. Rapport: `2026-12-01-reviewed-core-gap-0162-position-19958-20077.md`. En känd icke-leaf pluralmetadata-post lämnades orörd; se batchrapporten. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403).

Batch 161: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 68 aktuella källmatchningar, 50 referenser (alla matchar) och 2 tidigare rapporterade nycklar utan aktuell källväg. 34 ändringar sparade och API-lästa tillbaka. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan skrivregelfynd; Hunspell kompletterad med elpris-, nätverks-, Tailwind/PrusaLink- och 3D-printingtermer, 20/20 tester passerade. TMX validerad: 59 299 poster (58 116 Lokalise-ID). Nästa position 19958. Rapport: `2026-12-01-reviewed-core-gap-0161-position-19838-19957.md`. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403).

Batch 160: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 87 aktuella källmatchningar, 6 referenser (alla matchar) och 27 tidigare rapporterade nycklar utan aktuell källväg. 51 ändringar sparade och API-lästa tillbaka. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan skrivregelfynd; Hunspell kompletterad med MQTT-/Tessie-termer, 20/20 tester passerade. TMX validerad: 59 183 poster (58 000 Lokalise-ID). Nästa position 19838. Osäker Tessie-term: `trip_charging` behöver mer källkontext. Rapport: `2026-12-01-reviewed-core-gap-0160-position-19718-19837.md`. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403).

Batch 159: 120 poster i Lokalise granskas mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 102 aktuella källmatchningar, 37 referenser (alla matchar) och 18 tidigare rapporterade nycklar utan aktuell källväg. 15 ändringar sparade och återlästa. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan skrivregelfynd; Hunspell uppdaterad med Mätar-ID, Reolink-molnkontot och Xtra-former, 20/20 tester passerade. TMX validerad: 59 111 poster (57 928 Lokalise-ID). Nästa position 19718. Rapport: `2026-12-01-reviewed-core-gap-0159-position-19598-19717.md`. `is_reviewed`-flaggan har API-behörighetshinder (HTTP 403).

Batch 158: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 85 aktiva källmatchningar, 26 referenser (alla matchar) och 9 tidigare rapporterade nycklar utan aktuell källväg. 6 ändringar sparade/API-lästa tillbaka. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan fynd; Hunspell kompletterad med SFR-former, 19/19 tester passerade. TMX validerad: 59 013 poster (57 830 Lokalise-ID). Nästa position 19598. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0158-position-19478-19597.md`.

Batch 157: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 100 aktiva källmatchningar, 16 referenser (alla matchar) och 4 tidigare rapporterade nycklar utan aktuell källväg. 12 rättelser sparade/API-lästa tillbaka. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan fynd; Hunspell kompletterad med PECO-termer, 19/19 tester passerade. TMX validerad: 58 912 poster (57 729 Lokalise-ID). Nästa position 19478. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0157-position-19358-19477.md`.

Batch 156: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 100 aktiva källmatchningar, 17 referenser (alla matchar) och 3 tidigare rapporterade nycklar utan aktuell källväg. 41 rättelser sparade/API-lästa tillbaka, främst ViCare-energi och Fronius-platser. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` och Hunspell utan fynd; 19/19 tester passerade. TMX validerad: 58 805 poster (57 622 Lokalise-ID). Nästa position 19358. `is_reviewed` blockeras av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0156-position-19238-19357.md`.

Retroaktiv TMX-avstämning 2026-12-01: 70 sparade ändringshistoriker från batch 151–155 hade felaktigt kvar gammalt sv-segment. Alla 70 mål har nu synkats från återlästa förslag och verifierats (0 avvikelser); manifests och TMX-verktyg korrigerade. Se `2026-12-01-home-assistant-tmx-retroactive-reconciliation.md`.

Batch 155: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 65 aktiva källmatchningar, 23 referenser (alla matchar) och 32 tidigare rapporterade nycklar utan aktuell källväg. 20 rättelser sparade/API-lästa tillbaka. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan fynd; Hunspell kompletterad med Somfy/TaHoma och 19/19 tester passerade. TMX validerad: 58 686 poster (57 503 Lokalise-ID). Nästa position 19238. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0155-position-19118-19237.md`.

Batch 154: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 87 aktiva källmatchningar, 12 referenser (alla mål matchar) och 21 tidigare rapporterade nycklar utan aktuell källväg; 30 poster jämfördes med tidigare rapporter. 37 rättelser sparade/API-lästa tillbaka, bland annat Z-Wave-lås, Todo och Reolink-strömkvalitet. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan fynd; Hunspell kompletterad med tre HA-termer och 19/19 tester passerade. TMX validerad: 58 573 poster (57 390 Lokalise-ID). Uppföljning: verifiera Trafikverkets ”Road water equivalent depth”. Nästa position 19118. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0154-position-18998-19117.md`.

Batch 153: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 21 aktiva källmatchningar, 4 referenser (samtliga matchar) och 95 tidigare rapporterade nycklar utan aktuell källväg. 6 ändringar sparade/API-lästa tillbaka. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` och Hunspell utan fynd. TMX validerad: 58 465 poster (57 282 Lokalise-ID). Nästa position 18998. `is_reviewed` blockeras fortsatt av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0153-position-18878-18997.md`.

Batch 152: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 59 aktiva källmatchningar, 56 referenser (alla mål matchar) och 5 tidigare rapporterade nycklar utan aktuell källväg. 8 ändringar sparade/API-lästa tillbaka. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan fynd. Hunspell fångade etablerade förkortningen `UID`; tillagd i båda ordböckerna och regressionstest, 19/19 tester passerade. TMX validerad: 58 347 poster (57 164 Lokalise-ID). Nästa position 18878. `is_reviewed`-flaggan blockeras fortsatt av API-behörighet (HTTP 403). Rapport: `2026-12-01-reviewed-core-gap-0152-position-18758-18877.md`.

Batch 151: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 61 aktiva källmatchningar, 51 referenser (alla matchar sina ägare) och 8 tidigare rapporterade nycklar utan aktuell källväg. 22 ändringar sparade och API-lästa tillbaka. Tomma 0, pluraler 0, platshållarmismatch 0. `svlang` skrivregler utan fynd; anglicismverktyget flaggade endast produktnamnet Google Tasks. Hunspell 20/20 tester; ordlistan kompletterad med verifierade Tomorrow.io-/Flume-termer och böjningar. HA-terminologiglossariets CSV/TBX och metadata validerade efter regenerering. TMX- och rapportunderlag sparas för batchen; nästa position 18758. `is_reviewed` kan inte aktiveras med denna API-roll (tidigare HTTP 403).


Senast uppdaterad: 2026-12-01. Granskningen är fortfarande aktiv och inte färdig. Senast kontrollerade intervallet är **19478–19597** (batch 158). Nästa position i Lokalise-sekvensen: **19598**.

Batch 150: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 107 aktiva källmatchningar, 10 referenser (alla matchar sina ägare) och 3 tidigare rapporterade UniFi-nycklar utan aktuell källväg. 30 ändringar sparade/API-lästa tillbaka. Tomma 0, pluraler 0, platshållarmismatch 0. `svlang` utan skrivregel- eller anglicismfynd; Hunspell utan okända ord i ändringarna och inga ordboksändringar behövdes. TMX validerad: 58 116 poster (56 933 Lokalise-ID; 120 hanterade). `is_reviewed`-flaggan är fortsatt falsk eftersom API-rollen tidigare nekats HTTP 403. Nästa position 18638. Rapport: `2026-12-01-reviewed-core-gap-0150-position-18518-18637.md`.

Batch 149: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 86 aktiva källmatchningar, 14 referenser (alla 14 matchar sina 8 ägare) samt 20 tidigare rapporterade KNX-nycklar utan aktuell källväg. 38 ändringar sparades/API-lästes tillbaka. Tomma 0, pluraler 0, platshållarmismatch 0. `svlang` utan skrivregel- eller anglicismfynd. Hunspell 20/20 tester, inga okända svenska ord; `.knxkeys` undantagen som filändelse. Ordboken fick granskade ZHA/DSMR-termer. TMX validerad: 58 004 poster (56 821 Lokalise-ID; 120 hanterade). Uppföljning: verifiera rökkoncentrationens enhetskontext och KNX gamla inaktiva nycklar när aktiv källa hittas. Nästa position 18518. Rapport: `2026-12-01-reviewed-core-gap-0149-position-18398-18517.md`.

Batch 148: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 103 källmatchningar och 17 referenser (16 ägare), alla referenser verifierat matchande. Inga nycklar saknar källväg i denna batch. 28 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang` skrivregler/anglicismer utan fynd. Hunspell standard/utökad utan okända ord; 20/20 tester passerar. Hunspell fick granskade teknikord och HA-termer med böjningar. TMX validerad: 57 885 poster (56 702 Lokalise-ID; 120 enheter batchhanterade). Uppföljning: verifiera ”Brittiska måttenheter” mot Googles Imperial-omvandling och bedöm om HA:s generiska ”Jalusi” är tillräckligt brett för cover-domänen. Nästa position 18398. Rapport: `2026-12-01-reviewed-core-gap-0148-position-18278-18397.md`.

Batch 147: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 115 direkta källmatchningar, 2 referenser och 3 poster utan aktiv källväg (alla tidigare rapporterade). Båda referenserna matchar sina ägare. 32 rättelser sparades/lästes tillbaka, bland annat Goal Zero-laddningsgrad, Huawei LTE-datamängder och nätverkstermer, SMS-status och Wi-Fi-skrivning. Platshållare 120/120, tomma 0, pluraler 0. `svlang` och Hunspell utan fynd; inga ord behövde läggas till. Kanonisk TMX validerad: 57 775 poster (+120 hanterade enheter; 56 592 Lokalise-ID). Rapport och fullständigt manifest: `2026-12-01-reviewed-core-gap-0147-position-18158-18277.md` och JSON-underlagen.

Batch 146: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 74 direkta källmatchningar, 22 referenser och 24 poster utan aktiv källväg (samtliga tidigare rapporterade). Alla 22 referenser matchar sina 19 ägare. 15 rättelser sparades/lästes tillbaka, bland annat Wallbox laddningsnivå, Hydrawise schemalagd bevattning, Medcom pulser per minut, Yardian bevattningstjänst, WeatherFlow-vädertermer och Home Assistant Green-lysdioder. Platshållare 120/120, tomma 0, pluraler 0. `svlang` och Hunspell utan fynd; inga ord behövde läggas till i Hunspell. Kanonisk TMX validerad: 57 658 poster (+120 hanterade enheter; 56 475 Lokalise-ID). Uppföljning: Wallbox ”Max available power” har ampere som måttenhet i Core; källans storhet/etikett behöver rättas eller förtydligas. Rapport och fullständigt manifest: `2026-12-01-reviewed-core-gap-0146-position-18038-18157.md` och JSON-underlagen.

Batch 145: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 81 direkta källmatchningar, 36 referenser och 3 poster utan aktiv källväg (samtliga tidigare rapporterade). Alla 36 referenser matchar sina 28 ägare. 31 rättelser sparades/lästes tillbaka, bland annat Vodafone internetnyckel/WAN, Hue Zigbee-status, NextBus, Shelly-knapphändelser, Ecoforest trycklarm, Workday-texter och Wallbox-räckvidd. Platshållare 120/120, tomma 0, pluraler 0. `svlang` och Hunspell utan fynd; inga nya ord behövdes. Kanonisk TMX validerad: 57 544 poster (+120 hanterade enheter; 56 361 Lokalise-ID). Tre tidigare rapporterade saknade källor kvarstår; Wallbox ”Current mode” är markerad för kontroll mot enum-värden. Rapport och fullständigt manifest: `2026-12-01-reviewed-core-gap-0145-position-17918-18037.md` och JSON-underlagen.

Batch 144: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 97 direkta källmatchningar, 20 referenser och 3 poster utan aktiv källväg (samtliga tre tidigare rapporterade Ruckus Unleashed-nycklar). Alla 20 referenser matchar sina 16 ägare. 55 rättelser sparades/lästes tillbaka, bland annat Withings- och Roborock-mått, WLED-strömstyrka, Netgear QoS och datahastigheter samt svenska enhetsnamn. Platshållare 120/120, tomma 0, pluraler 0. `svlang` och Hunspell utan fynd; inga nya Hunspell-ord behövdes. Kanonisk TMX validerad: 57 427 poster (+120 hanterade enheter; 56 244 Lokalise-ID). Rapport och fullständigt manifest: `2026-12-01-reviewed-core-gap-0144-position-17798-17917.md` och JSON-underlagen.

Batch 143: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 109 direkta källmatchningar och 11 referenser, utan poster som saknar källväg. Fyra nycklar förekom i tidigare rapporter och verifierades på nytt. Alla 11 referenser matchar sina åtta ägare. 46 rättelser sparades och API-lästes tillbaka, bland annat NUT-etiketter för ström, spänning, nätfrekvens och aktiv effekt, tre effektuttagsprocent, två Motionblinds-batterier, bönetidsmetodnamn och Withings kroppsvatten. Platshållare 120/120, tomma 0, pluraler 0. `svlang` och Hunspell utan fynd; inga nya Hunspell-ord behövdes. Kanonisk TMX validerad: 57 319 poster (+120 hanterade enheter; 56 136 Lokalise-ID). Ingen ny Hunspell-release motiveras av denna batch. Rapport och fullständigt manifest: `2026-12-01-reviewed-core-gap-0143-position-17678-17797.md` och JSON-underlagen.

Batch 142: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 22 direkta källmatchningar, 16 referenser och 82 poster utan aktiv källväg (samtliga 82 tidigare rapporterade). 21 direkta poster granskades för första gången och 1 tidigare granskad post verifierades på nytt. Alla 16 referenser matchar sina 11 ägare. Sju rättelser sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang` och Hunspell utan fynd i ändrade texter. Kanonisk TMX validerad: 57 202 poster (+120). Rapport och fullständigt manifest: `2026-12-01-reviewed-core-gap-0142-position-17558-17677.md` och JSON-underlagen.


## Pågående radgranskning i Lokalise

Batch 159: 120 poster i Lokalise granskas mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 102 aktuella källmatchningar, 37 referenser (alla matchar) och 18 tidigare rapporterade nycklar utan aktuell källväg. 15 ändringar sparade och återlästa. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan skrivregelfynd; Hunspell uppdaterad med Mätar-ID, Reolink-molnkontot och Xtra-former, 20/20 tester passerade. TMX validerad: 59 111 poster (57 928 Lokalise-ID). Nästa position 19718. Rapport: `2026-12-01-reviewed-core-gap-0159-position-19598-19717.md`. `is_reviewed`-flaggan har API-behörighetshinder (HTTP 403).

Senast uppdaterad: 2026-12-01. Granskningen är fortfarande aktiv och inte färdig. Senast kontrollerade intervallet är **17438–17557** (batch 141). Nästa position i Lokalise-sekvensen: **17558**.

Batch 141: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 81 direkta källmatchningar, 20 referenser och 19 poster utan aktiv källväg (alla 19 tidigare rapporterade). 70 direkta poster granskades för första gången och 11 tidigare granskade verifierades på nytt. Två inaktuella SkyConnect/Yellow-referenser synkroniserades till ägartexten; därefter matchar alla 20 referenser. 34 rättelser sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan skrivregelfynd/anglicismer; Hunspell 20 tester passerade och inga ord saknas i de ändrade texterna. Kanonisk TMX validerad: 57 082 poster (+120 poster ändrade eller tillagda). Hunspell fick `brisdrift`, `brisdriften` och `radion`; commit `66fba3c`. SMA-förkortningen är markerad för källkontroll. Rapport och fullständigt manifest: `2026-12-01-reviewed-core-gap-0141-position-17438-17557.md` och JSON-underlagen.


## Pågående radgranskning i Lokalise

Batch 159: 120 poster i Lokalise granskas mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 102 aktuella källmatchningar, 37 referenser (alla matchar) och 18 tidigare rapporterade nycklar utan aktuell källväg. 15 ändringar sparade och återlästa. Platshållarmismatch 0, tomma mål 0, pluraler 0. `svlang` utan skrivregelfynd; Hunspell uppdaterad med Mätar-ID, Reolink-molnkontot och Xtra-former, 20/20 tester passerade. TMX validerad: 59 111 poster (57 928 Lokalise-ID). Nästa position 19718. Rapport: `2026-12-01-reviewed-core-gap-0159-position-19598-19717.md`. `is_reviewed`-flaggan har API-behörighetshinder (HTTP 403).

Senast uppdaterad: 2026-12-01. Granskningen är fortfarande aktiv och inte färdig. Senast kontrollerade intervallet är **17318–17437** (batch 140). Nästa position i Lokalise-sekvensen: **17438**.

Batch 140: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; 99 direkta källmatchningar, 18 referenser och 3 poster utan aktiv källväg (alla tre redan rapporterade). En tidigare direktgranskad post verifierades igen. Alla 18 referensvärden matchar sina 14 ägare. 47 rättelser sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan skrivregelfynd eller anglicismträffar; Hunspell 20 tester passerade och ändrade texter hade inga stavningsträffar. Kanonisk TMX validerad: 56 978 poster (+120). Hunspell fick `JIT`, `OPcache`, `TTL` och `spärrlistad`-former; commit `915f29b`. En semantisk kontrollpunkt kvarstår för PHP OPcache blacklist-statistik. Rapport och fullständigt manifest: `2026-12-01-reviewed-core-gap-0140-position-17318-17437.md` och JSON-underlagen.


Senast uppdaterad: 2026-11-29

## Aktuellt läge

Senaste verifiering mot upstream d196f8e1c81f381e13aff5c16173a065e4d63d8a: effektiv täckning **68 568/68 569**. Kanonisk HA Core-TMX validerar med **47 485 poster** (47 252 Lokalise-ID:n, 233 historiska poster). 68 366 nycklar matchar exakt; 198 sparade par har extra terminalt kolon i Lokalise; fyra källblad täcks via options-, plural- eller referensnycklar; en LaMetric-nyckel saknas. Tre råa källdrifter är endast newline-serialisering (normaliserat 0 semantiska drift); 32 tomma/inaktuella poster är container-/arkivmetadata. Rollen saknar Manage keys. Full avstämning: Home-Assistant/Lokalise/2026-11-29-current-core-source-key-coverage.md.

Nya radgranskningar 71 897–72 136 den 2026-11-29 finns i `Lokalise/2026-11-29-reviewed-core-71897-72016.md` och `Lokalise/2026-11-29-reviewed-core-72017-72136.md`; två iZone-mål korrigerades och API-återlästes.

Terminologiarbetet 2026-11-29 finns i [HTML-rapporten](../TERMINOLOGY-REPORT-HA-MA-2026-11-29.html): 216 termposter, alla kommenterade. Äldre/aktuella plattformsjämförelsen omfattar 339 entydiga par: 26 korrigeringar har sparats och API-återlästs; färsk kontroll av alla 63 visar att samtliga rekommendationer nu är live. Se `Lokalise/2026-11-29-legacy-platform-swedish-target-review.md` och dess API-avstämning.

Tidigare batchhistorik följer nedan; den ska läsas som historik, inte som aktuell täckningsstatus.

---


Aktuell Home Assistant Core-källrevision: d196f8e1c81f381e13aff5c16173a065e4d63d8a

Lokalise-projekt: 130246255a974bd3b5e8a1.51616605

## Aktuellt läge

- Batch 63 737–63 856: 120 positioner granskades (96 direkta, 20 referenser, 4 källfrånvarande äldre nycklar); 31 tidigare rapporterade kontrollerades om. Elva ändringar sparades/lästes tillbaka. Referenser 20/20, platshållare 116/116, pluralnycklar 0; `svlang` utan skrivregelfel. Tre semantiska uppföljningar är markerade för Lyric, SOFAR Time of Use och Lunatone DALI-status. TMX validerar med 35 757 enheter (35 526 Lokalise-ID, 231 historiska). Nästa position 63 857; 13 800 positioner återstår. Se `2026-11-27-reviewed-core-63737-63856.md` och JSON-underlagen.
- Batch 63 617–63 736: samtliga 120 positioner granskades (95 direkta, 16 referenser, 9 äldre källfrånvarande poster); 34 hade tidigare rapporter. 37 nettorättelser inom intervallet sparades/lästes tillbaka; två förslag var redan identiska. Fyra ytterligare delade SolarEdge-poster synkroniserades retroaktivt. Referenser 17/17, platshållare 111/111, pluralnycklar 0; `svlang` utan skrivregelfel. TMX validerar med 35 757 enheter (35 526 Lokalise-ID, 231 historiska). Nästa position 63 737; 13 920 positioner återstår. Se `2026-11-27-reviewed-core-63617-63736.md` och JSON-underlagen.
- Batch 63 497–63 616: samtliga 120 positioner granskades (83 direkta, 33 referenser, 4 källfrånvarande äldre nycklar); 31 hade tidigare rapporter. 26 nettorättelser sparades/lästes tillbaka; en föreslagen värdetext var redan aktuell och lämnades oförändrad. En tillfällig skrivning på en källfrånvarande rad återställdes direkt till föregående text och verifierades. Referenser 33/33, platshållare 116/116, pluralnycklar 0; `svlang` utan skrivregelfel. TMX validerar med 35 757 enheter (35 526 Lokalise-ID, 231 historiska). Nästa position 63 617; 14 040 positioner återstår. Se `2026-11-27-reviewed-core-63497-63616.md` och JSON-underlagen.
- Batch 63 377–63 496: 120 positioner granskades (64 direkta, 55 referenser, 1 källfrånvarande äldre nyckel). Fjorton ändringar sparades/lästes tillbaka. Referenser 55/55, platshållare 119/119, pluralnycklar 0; `svlang` utan skrivregelfel. En VistaPool-etikett behöver bekräftas mot faktisk enhet och en SOFAR-nyckel mot upstream. TMX validerar med 35 757 enheter (35 526 Lokalise-ID, 231 historiska). Nästa position 63 497; 14 160 positioner återstår. Se `2026-11-27-reviewed-core-63377-63496.md` och JSON-underlagen.
- Batch 63 257–63 376: 120 positioner granskades (87 direkta, 32 referenser, 1 äldre nyckel utan källväg). Två pool/hydrolys-översättningar rättades och sparades/lästes tillbaka. Referenser 32/32, platshållare 119/119, pluralnycklar 0; `svlang` utan skrivregelfel och Hunspell-flaggor manuellt bedömda. TMX validerar med 35 757 enheter (35 526 Lokalise-ID, 231 historiska). Nästa position 63 377; 14 280 positioner återstår. En källfrånvarande Remember The Milk-nyckel kräver upstream-kontroll. Se `2026-11-27-reviewed-core-63257-63376.md` och JSON-underlagen.
- Batch 52 337–52 456: 118 aktuella nycklar (87 direkta och 31 alias) granskades; två källfrånvarande nycklar var tidigare dokumenterade. 13 Chess.com-etiketter rättades; Telegrams parse-mode-mål synkades till samtliga sju alias. Totalt 21 Lokalise-poster lästes tillbaka, inklusive sju retroaktiva. Alla alias, platshållare 118/118 och manifestidentiteter verifierades live. TMX validerar med 35 748 enheter (35 517 Lokalise-ID, 231 historiska). Hunspell-sv kompletterades med `Chess960`; 20/20 tester passerade. Nästa position 52 457; 25 200 positioner återstår. Se `2026-11-27-reviewed-core-52337-52456.md` och JSON-underlagen.
- Batch 52 217–52 336: 73 aktuella nycklar (64 direkta och 9 alias) granskades; 47 källfrånvarande poster var tidigare dokumenterade. Sex rättelser sparades/lästes tillbaka. Alla alias, platshållare 73/73 och manifestidentiteter verifierades live. TMX validerar med 35 703 enheter (35 472 Lokalise-ID, 231 historiska). Hunspell-sv kompletterades med `dimning` och `dimningen`; 20/20 tester passerade. Nästa position 52 337; 25 320 positioner återstår. Se `2026-11-27-reviewed-core-52217-52336.md` och JSON-underlagen.
- Batch 52 097–52 216: 45 aktuella nycklar (30 direkta och 15 alias) granskades; 75 källfrånvarande poster var tidigare dokumenterade. Tre rättelser om gasdetektering och VOC-kvot sparades/lästes tillbaka. Alla alias, platshållare 45/45 och manifestidentiteter verifierades live. TMX validerar med 35 647 enheter (35 416 Lokalise-ID, 231 historiska). Nästa position 52 217; 25 440 positioner återstår. Se `2026-11-27-reviewed-core-52097-52216.md` och JSON-underlagen.
- Batch 51 977–52 096: 103 aktuella nycklar (65 direkta och 38 alias) granskades; 17 källfrånvarande poster var dokumenterade sedan tidigare. Fyra ZHA-etiketter, Power on shared string, LG alias och event-sträng sparades och återlästes; två retroaktiva nycklar är med i TM. Alla alias, platshållare 103/103 och manifestidentiteter verifierades live. TMX validerar med 35 611 enheter (35 380 Lokalise-ID, 231 historiska). `TVOC-sensor` lades till i Hunspell; 20/20 tester passerade. Två ZHA-etiketter behöver mer enhetskontext. Nästa position 52 097; 25 560 positioner återstår. Se `2026-11-27-reviewed-core-51977-52096.md` och JSON-underlagen.
- Batch 51 857–51 976: 86 aktuella nycklar (54 direkta och 32 alias) granskades; 34 källfrånvarande poster var alla tidigare dokumenterade. Sex direkta översättningar (inklusive två delade Proxmox-mål) och två referensalias rättades och lästes tillbaka. Alla alias, platshållare 86/86 och manifestidentiteter verifierades live; TMX validerar med 35 519 enheter (35 288 Lokalise-ID, 231 historiska). Två riktade energinamn är markerade för semantisk uppföljning. Nästa position 51 977; 25 680 positioner återstår. Se `2026-11-27-reviewed-core-51857-51976.md` och JSON-underlagen.
- Batch 51 737–51 856: 70 aktuella nycklar (57 direkta och 13 alias) granskades; 50 källfrånvarande poster var alla dokumenterade sedan tidigare. 13 rättelser sparades/lästes tillbaka, inklusive åtta retroaktiva Solarman-rättelser från ”faktisk” till ”aktiv”. Alla alias, platshållare 70/70 och manifestidentiteter verifierades live; TMX validerar med 35 439 enheter (35 208 Lokalise-ID, 231 historiska). Två riktade energinamn är markerade för semantisk uppföljning. Nästa position 51 857; 25 800 positioner återstår. Se `2026-11-27-reviewed-core-51737-51856.md` och JSON-underlagen.
- Batch 51 617–51 736: 38 aktuella nycklar (30 direkta och 8 alias) granskades; 82 källfrånvarande poster var alla dokumenterade sedan tidigare. Fyra Proxmox-etiketter rättades/lästes tillbaka. Alla alias, platshållare 38/38 och manifestidentiteter verifierades live; TMX validerar med 35 388 enheter (35 157 Lokalise-ID, 231 historiska). Nästa position 51 737; 25 920 positioner återstår. Se `2026-11-27-reviewed-core-51617-51736.md` och JSON-underlagen.
- Batch 51 497–51 616: 47 aktuella nycklar (36 direkta och 11 alias) granskades; 73 källfrånvarande poster var alla dokumenterade sedan tidigare. Alla alias, platshållare 47/47 och manifestidentiteter verifierades live; inga ändringar eller pluralnycklar. TMX validerar med 35 353 enheter (35 122 Lokalise-ID, 231 historiska). Nästa position 51 617; 26 040 positioner återstår. Se `2026-11-27-reviewed-core-51497-51616.md` och JSON-underlagen.
- Batch 51 377–51 496: 36 aktuella nycklar (28 direkta och 8 alias) granskades; 84 källfrånvarande poster var alla tidigare dokumenterade. En terminologisk rättelse sparades/lästes tillbaka. Alla alias, platshållare 36/36 och manifestidentiteter verifierades live; TMX validerar med 35 315 enheter (35 084 Lokalise-ID, 231 historiska). Hunspell-sv fick kompletta former för `kvävemonoxidnivå`; 20/20 tester passerade, ingen ny release. Nästa position 51 497; 26 160 positioner återstår. Se `2026-11-27-reviewed-core-51377-51496.md` och JSON-underlagen.
- Batch 51 257–51 376: 37 aktuella nycklar (25 direkta och 12 alias) granskades; 83 källfrånvarande poster var alla dokumenterade tidigare. Två rättelser sparades/lästes tillbaka. Alla alias, platshållare 37/37 och manifestidentiteter verifierades live; TMX validerar med 35 285 enheter (35 054 Lokalise-ID, 231 historiska). Nästa position 51 377; 26 280 positioner återstår. Se `2026-11-27-reviewed-core-51257-51376.md` och JSON-underlagen.
- Batch 51 137–51 256: 105 aktuella nycklar (54 direkta och 51 alias) samt 15 tidigare dokumenterade källfrånvarande poster granskades. 16 ändringar sparades/lästes tillbaka. Alla 51 alias, platshållare 105/105 och manifestidentiteter verifierades live; inga pluraler. TMX validerar med 35 253 enheter (35 022 Lokalise-ID, 231 historiska). Hunspell-sv kompletterades med verifierade HA-termer och 20/20 tester passerade; ingen ny paketrelease idag. Nästa position 51 257; 26 400 indexpositioner återstår. Se `2026-11-27-reviewed-core-51137-51256.md` och JSON-underlagen.
- Batch 51 017–51 136: 85 aktuella nycklar (68 direkta och 17 alias) samt 35 tidigare dokumenterade källfrånvarande poster granskades. 12 ändringar sparades/lästes tillbaka. Alla 17 alias, platshållare 85/85 och manifestidentiteter verifierades live; inga pluraler. TMX validerar med 35 159 enheter (34 928 Lokalise-ID, 231 historiska). Nästa position 51 137; 26 520 indexpositioner återstår. Se `2026-11-27-reviewed-core-51017-51136.md` och JSON-underlagen.
- Batch 50 897–51 016: 92 aktuella nycklar (74 direkta och 18 alias) samt 28 tidigare dokumenterade källfrånvarande poster granskades. 13 ändringar sparades/lästes tillbaka. Alla 18 alias, platshållare 92/92 och manifestidentiteter verifierades live; inga pluraler. TMX validerar med 35 080 enheter (34 849 Lokalise-ID, 231 historiska). Nästa position 51 017; 26 640 indexpositioner återstår. Se `2026-11-27-reviewed-core-50897-51016.md` och JSON-underlagen.
- Batch 50 777–50 896: 118 aktuella nycklar (77 direkta och 41 alias) samt två tidigare dokumenterade källfrånvarande poster granskades. Fyra direkta ändringar och tre aliasuppdateringar sparades/lästes tillbaka. Alla 41 alias, platshållare 118/118 och manifestidentiteter verifierades live; inga pluraler. TMX validerar med 35 005 enheter (34 774 Lokalise-ID, 231 historiska). Hunspell-sv utökades med verifierade HA-termer och regressioner; 20/20 tester passerade utan en ny paketrelease. Nästa position 50 897; 26 760 indexpositioner återstår. Se `2026-11-27-reviewed-core-50777-50896.md` och JSON-underlagen.
- Batch 50 657–50 776: 113 aktuella nycklar (80 direkta och 33 alias) samt sju tidigare dokumenterade källfrånvarande poster granskades. 16 rättelser sparades och lästes tillbaka via API. Alla 33 alias och platshållare för samtliga aktiva poster matchar; inga pluraler. TMX validerar med 34 908 enheter, varav 34 677 Lokalise-ID och 231 historiska; live-manifest verifierades för samtliga 113 poster via API. Nästa position 50 777; 26 880 indexpositioner återstår. Se `2026-11-27-reviewed-core-50657-50776.md` och JSON-underlagen.
- Batch 50 537–50 656: 115 aktuella nycklar (85 direkta och 30 alias) samt fem tidigare dokumenterade historiska poster granskades. 31 direkta rättelser och två Victron BLE-aliasrättelser sparades/lästes tillbaka. Alla alias och platshållare matchar; inga pluraler. TMX validerar med 34 803 enheter, varav 34 572 Lokalise-ID och 231 historiska; manifest verifieras via API. Hunspell-sv fick `Dubbelmono`, `surroundkanal` och `surroundkanaler`; 20/20 tester passerade, utan ny release idag. Nästa position 50 657; 27 000 positioner återstår. Se `2026-11-27-reviewed-core-50537-50656.md` och JSON-underlagen.
- Föregående batch 50 417–50 536: 95 aktuella nycklar (59 direkta och 36 alias) samt 25 tidigare dokumenterade historiska poster granskades; 14 rättelser sparades/lästes tillbaka. TMX validerar med 34 701 enheter.
- Föregående batch 50 297–50 416: 78 aktuella nycklar (45 direkta och 33 alias) samt 42 tidigare dokumenterade historiska poster granskades; nio rättelser sparades/lästes tillbaka. TMX validerar med 34 618 enheter.
- Föregående batch 50 177–50 296: 101 aktuella nycklar (75 direkta och 26 alias) samt 19 tidigare dokumenterade historiska poster granskades; 17 direkta rättelser och ett automatiskt synkat Spotify-alias uppdaterades. TMX validerar med 34 552 enheter.
- Föregående batch 50 057–50 176: 78 aktuella strängar (59 direkta och 19 alias) samt 42 tidigare dokumenterade historiska poster granskades; 19 rättelser sparades/lästes tillbaka. TMX validerar med 34 460 enheter.
- Föregående batch 49 817–49 936: 95 källaktuella strängar, 16 referensalias och 9 historiska poster granskades. 60 direkta textändringar och 4 aliasändringar sparades/återlästes. Alla referenser matchade efteråt; platshållare 120/120. TMX validerade med 34 285 enheter. Se `2026-11-26-reviewed-core-49817-49936.md`.

- Batch 49 817–49 936: 95 aktuella Core-strängar och 16 referensalias granskades; 9 redan dokumenterade historiska nycklar saknar aktuell källväg. 60 direkta textändringar och 4 aliasändringar sparades och återlästes från Lokalise. Alla 16 referenser matchar efteråt, platshållare 120/120 och inga pluralformer. Hunspell-sv fick rättelser för `kodtolkning` och `mätstatus`; 19 tester passerar. TMX validerar med 34 285 enheter. Nästa position: 49 937. Se `2026-11-26-reviewed-core-49817-49936.md` med JSON-underlag.

- Senast behandlade Lokalise-position: **52 456** av 77 656 indexpositioner (cirka 67,7 %); 77 636 poster är aktiva. Nästa position: **52 457**; efter markören återstår **25 200** positioner. Källrevision: `1d07105b760c73093145526a51758938e87cc658`.
- De äldre totalsiffrorna har inte omräknats efter nyare batcher och ska inte användas som aktuell kumulativ summering. Den kanoniska HA Core-TMX innehåller nu **35 253** enheter (35 022 poster med Lokalise-ID och 231 historiska poster).
- Fullständiga rader, ändringsförslag, källvägar, referenser och live-ID:n finns i respektive daterade batchrapport; senaste rapport: `2026-11-27-reviewed-core-52337-52456.md` och fullständiga JSON-underlag.
- Batchen 29 131–29 250: 120/120 nycklar aktiva och källmatchande; **17** ändringar sparade och återlästa, **103** texter oförändrade. Nästa batch 29 251–29 370: 85 aktuella Core-nycklar granskade utan ändring och 35 källfrånvarande poster uteslutna. Batchen 29 371–29 490: 54 aktiva Core-nycklar, 2 ändringar, 52 oförändrade; 66 källfrånvarande. Batchen 29 491–29 610: 95 aktiva Core-nycklar, ett OpenAI-referensalias synkat, 94 oförändrade; 25 källfrånvarande. Batchen 30 617–30 736: 104 aktiva Core-nycklar, 31 ändringar och 73 oförändrade; 16 källfrånvarande. Batchen 30 737–30 856: 110 aktuella nycklar, varav två överlappande återverifierades; 33 nya ändringar och 75 oförändrade bland de 108 nya aktiva posterna; 10 källfrånvarande. 31/31 aliasmål matchar live efter synkning. Batchen 30 857–30 976: 115 aktuella nycklar, varav två tidigare granskade återverifierades; 6 ändringar och 107 oförändrade bland 113 nya aktiva poster; 5 källfrånvarande. 24/24 aliasmål matchar. Platshållare 115/115; inga pluraler. Batchen 30 977–31 096: 96 aktuella nycklar, varav 12 tidigare granskade återverifierades; 11 ändringar och 73 oförändrade bland de 84 nya aktiva posterna; 24 källfrånvarande. 23/23 aliasmål matchar. Platshållare 96/96; inga pluraler. Batchen 31 097–31 216: 120/120 aktuella nycklar, sju fanns i tidigare dokumentation; 35 förbättringar sparades och lästes tillbaka, 85 poster verifierades oförändrade. Sex tidigare TM-värden för ZHA-energifaser rättades. Inga alias, pluraler eller platshållaravvikelser. Batchen 31 217–31 336: 110 aktuella nycklar och 10 källfrånvarande; 14 förbättringar sparades och 96 mål verifierades oförändrade. 68/68 alias matchar live; platshållare 110/110; inga pluraler. Batchen 31 337–31 456: 110 aktuella nycklar, varav 14 återverifierade från tidigare rapporter; 41 korrigeringar och 65 oförändrade bland 106 nya aktiva. Tio redan kända historiska nycklar uteslöts. Alla 13 alias matchar live. Två Synology-referensmål korrigerades retroaktivt. Batchen 31 457–31 576: 108 aktuella nycklar, varav sju återverifierades från tidigare rapporter; 14 ändringar och 87 oförändrade bland 101 nya aktiva. Tolv tidigare rapporterade historiska nycklar uteslöts. Alla 17 alias matchar live; platshållare 108/108; inga pluraler.
- Liveverifiering för batchen bekräftade nyckelidentitet, engelsk källtext, svensk måltext och Lokalise-ID för 120/120 poster. Rapporten innehåller fullständiga nycklar och raderna med befintlig/föreslagen text.


### Senaste batch: 33 977–34 096

93 aktiva Core-nycklar och 27 historiska/källfrånvarande poster granskades. 25 mål sparades och lästes tillbaka, samt två NUT-temperaturalias uppdaterades efter ändring av delade mål. 68 aktiva texter verifierades utan ändring. Alla 45 referenser kontrollerades; 37 matchar direkt och åtta Whirlpool-alias följer dokumenterade TM-uppdateringar till framtida källpositioner. Platshållare 93/93, inga pluraler. 25 historiska poster var tidigare dokumenterade. Två exakta källvägar har flyttats och följs upp vid sina nya köpositioner. Rapport: `2026-11-26-reviewed-core-33977-34096.md` med JSON-underlag. Nästa position: **34 097**.

### Senaste batch: 34 097–34 216

102 aktuella Core-nycklar, 18 historiska poster. 29 måltexter sparades och lästes tillbaka; 73 aktiva texter behölls. Alla 27 aliasreferenser matchar, platshållare 102/102 och inga pluraler. 30 tidigare granskade rader återfanns. Åtta Whirlpool-mål plus matchande alias synkades retroaktivt i Lokalise och TMX. `sv-home-assistant-core-lokalise-verified-canonical-2026-11-26.tmx` validerar med 23 010 enheter. Matter EVSE-termer och NUT `Floating` är noterade för protokollkontroll. Se `2026-11-26-reviewed-core-34097-34216.md` och JSON-underlaget. Nästa position: **34 217**.

### Senaste batch: 34 217–34 336

110 aktuella Core-nycklar och 10 källfrånvarande poster radgranskades. 16 ändringar i intervallet sparades och lästes tillbaka, plus ett NUT-referenstarget utanför intervallet; 94 aktiva mål i intervallet verifierades oförändrade. Alla 36 referenser matchar live-mål. Platshållare 110/110; inga pluraler. 14 nycklar återfanns i tidigare rapporter. TMX validerar med 23 118 enheter och varje aktiv manifestpost matchar. Hunspell-sv fick tillägget `ineffekt` i båda ordböckerna och regressionerna; 20/20 tester passerade. Se `2026-11-26-reviewed-core-34217-34336.md` med JSON-underlag. Nästa position: **34 337**.

### Senaste genomförda batcher: 35 297–36 016

Batch 51 (35 297–35 416): se dess daterade rapport och tidigare commit. Batch 52 (35 417–35 536) korrigerades efter att en felaktig key-path-jämförelse använde fel snapshotfält: 108 aktuella nycklar verifierades; 50 översättningar ändrades och sparades, 58 behölls; 12 äldre `advanced_settings`-poster återställdes till sina ursprungliga texter och uteslöts. De aktuella `other_settings`-nycklarna vid positionerna 58 572–58 586 granskades separat (12/12). Korrigeringsrapporten och TM manifesten skiljer nu äldre nycklar från aktiva aktuella nycklar.

Batch 53 (35 537–35 656): 119 aktuella Core-nycklar identifierades; 118 granskades och sparades/lästes tillbaka, varav 56 texter ändrades och 62 behölls. En historisk nyckel (35 652) saknar aktuell källväg. Platshållare 118/118, inga pluraler, 26 referenser matchade live-mål. `svlang skrivregler` utan fel. `is_reviewed` kunde inte ändras: Lokalise gav HTTP 403 även om texten sparades; readback visar flaggan `false`. Osäker Teslemetry BMS-etikett `Weld` (35 620) lämnades oförändrad och kräver källkontroll. Se `2026-11-26-reviewed-core-35537-35656.md` och JSON-underlaget.

Batch 54 (35 657–35 776): 117 aktiva nycklar, 3 äldre inaktuella nycklar. 116 aktiva mål granskades och sparades/lästes tillbaka; 61 korrigeringar och 55 oförändrade. 18/18 referenser matchar live-mål; platshållare 117/117, inga pluraler. Lämnades uppföljning för `Tonneau`-terminologi och hard TPMS-varningar. Se `2026-11-26-reviewed-core-35657-35776.md` med JSON-underlag.

Batch 55 (35 777–35 896): 104 aktuella nycklar och 16 historiska. Alla 104 aktiva sparade/lästes tillbaka; 28 korrigeringar och 76 oförändrade. Alla 41 referenser matchar live-mål efter synkning av två delade Z-Wave S2-mål. Platshållare 104/104; inga pluraler. Se `2026-11-26-reviewed-core-35777-35896.md` och JSON-underlaget.

Batch 56 (35 897–36 016): 87 aktiva nycklar och 33 historiska. Alla 87 aktiva sparade/lästes tillbaka; 35 korrigeringar och 52 oförändrade. Alla 15 referenser matchar; fem delade mål (binärsensor, SmartThings och AWS S3) rättades retroaktivt. Platshållare 87/87; inga pluraler. Mieles torksteg kontrollerades mot svensk Miele-dokumentation. Se `2026-11-26-reviewed-core-35897-36016.md` och JSON-underlaget.

Batch 57 (36 017–36 136): 89 aktiva och 31 historiska; 30 korrigeringar sparade/lästa tillbaka och 59 oförändrade. 10/10 referenser, platshållare 89/89, inga pluraler. Recorder-gruppen återkontrollerades mot rapporten från 19 november. Se `2026-11-26-reviewed-core-36017-36136.md` och JSON-underlaget.

Batch 58 (36 137–36 256): 105 aktiva nycklar och 15 historiska. 63 aktiva strängar matchade tidigare fullnyckelgranskningar, 42 granskades som nya/ej tidigare rapporterade. Sex förbättringar sparades/lästes tillbaka, 99 mål behölls. 25/25 referenser och platshållare 105/105; inga pluraler. Se `2026-11-26-reviewed-core-36137-36256.md` och JSON-underlaget.

Batch 59 (36 257–36 376): 114 aktiva och 6 historiska poster; alla aktiva hade tidigare fullnyckeldokumentation. En tidigare osparad rättelse om HTML-radbrytningar och versaler sparades/lästes tillbaka; övriga 113 mål behölls. 34/34 referenser och platshållare 114/114. Se `2026-11-26-reviewed-core-36257-36376.md` och JSON-underlaget.

Batch 60 (36 377–36 496): 107 aktiva nycklar, alla tidigare rapporterade, samt 13 källfrånvarande historiska. Nio tidigare MQTT-förslag saknades i Lokalise och sparades/lästes tillbaka; 98 mål behölls. Alla 17 referenser matchar, platshållare 107/107, HTML-radbrytningar bevarade. Se `2026-11-26-reviewed-core-36377-36496.md` och JSON-underlaget.

Batch 61 (36 497–36 616): 115 aktiva nycklar, alla tidigare dokumenterade, samt 5 historiska. Ett osparat Android TV Remote-förslag sparades/lästes tillbaka; övriga 114 mål behölls. Alla 31 referenser och 115/115 platshållare matchar. Se `2026-11-26-reviewed-core-36497-36616.md` och JSON-underlaget.

Batch 62 (36 617–36 736): 100 tidigare granskade aktiva mål återverifierades, utan nya textändringar. 20 historiska nycklar uteslöts. 1/1 referens och platshållare 100/100 matchar. Samtliga 100 aktuella poster synkades till kanonisk TMX. Se `2026-11-26-reviewed-core-36617-36736.md` och JSON-underlaget.

Batch 52-rättelsen samt batcher 53–65 är införda i kanonisk TMX. Validering efter batch 65: **25 572** poster, 25 341 med Lokalise-ID och 231 historiska. Backupen i `translations` är byte-identisk med TM-repot. Nästa Lokalise-position: **37 097**.

### Senaste batch: 36 737–36 856

113 aktiva Core-nycklar granskades mot aktuell källrevision; sju källfrånvarande historiska nycklar uteslöts. 106 källor matchade direkt och sju referensmål löstes och verifierades. 24 översättningar i batchen korrigerades och sparades/lästes tillbaka; 89 aktiva mål behölls efter granskning. Ytterligare 15 UniFi Protect-switch-alias synkades retroaktivt med ändrade mål (totalt 39 Lokalise-ändringar). Alla referenser verifierades; platshållare 113/113, inga pluraler. Fullständigt underlag och ändringsmotiv finns i `2026-11-26-reviewed-core-36737-36856.md` och JSON. TM-manifestet innehåller 128 poster inklusive retroaktiva alias och liveverifieras före TMX-synk. Nästa position: **36 857**.

### Senaste batch: 36 857–36 976

114 aktiva Core-nycklar radgranskades: 57 direkta källmatchningar och 57 referensnycklar mot 44 unika mål. Samtliga alias källtexter och svenska mål matchade live; 6 källfrånvarande poster uteslöts. 14 översättningar i intervallet ändrades och lästes tillbaka; 100 aktiva mål behölls. En tidigare rapporterad systemarkitekturtext i position 37 090 korrigerades också retroaktivt. Totalt 15 strängar sparades. Platshållare 114/114, inga pluraler. Alla 115 manifestposter verifierades live. Kanonisk TMX validerar med 25 467 poster (25 236 Lokalise-ID, 231 historiska). Se `2026-11-26-reviewed-core-36857-36976.md` och JSON. Tre UniFi Protect-termer står kvar som markerad uppföljning. Nästa position: **36 977**.

### Senaste batch: 36 977–37 096

110 aktiva Core-nycklar radgranskades: 52 direkta källmatchningar och 58 referensnycklar mot 11 unika mål. Alla 58 referenser matchar live-källtext och svenska mål; 10 historiska poster uteslöts. Elva översättningar i intervallet korrigerades och lästes tillbaka; 99 mål behölls. En Squeezebox-sträng från föregående block rättades retroaktivt; position 37 090 återverifierades. Totalt 12 sparade ändringar. Alla 111 manifestposter liveverifierades. Platshållare 110/110, inga pluraler. Kanonisk TMX validerar med 25 572 poster (25 341 Lokalise-ID, 231 historiska). Se `2026-11-26-reviewed-core-36977-37096.md` och JSON. Nästa position: **37 097**.


### Senaste batch: 40 217–40 336

120 positioner granskades rad för rad: 112 aktiva Core-nycklar och 8 poster utan aktuell källsträng. De åtta äldre posterna matchar exakt den arkiverade Lokalise-snapshoten från 2026-11-24 och ingår inte i aktuell TM. 18 korrigeringar sparades i Lokalise och lästes tillbaka; 94 aktiva översättningar behölls. Nio referensnycklar löstes mot åtta mål, alla med matchande engelsk källtext och svenskt mål. Alla 112 aktiva poster verifierades via API och skrevs till TM; TMX validerar med 28 629 enheter och translations-spegeln är byteidentisk. `svlang skrivregler`: inga fel. Hunspell regressioner 19/19; ordlistan kompletterad med fem KNX/IMEON-ord. Swedish-foss-terminology har två nya spårbara kontexttermer och 22 Home Assistant-termer. Markerad uppföljning: kontrollera visningen av `Scheduled every` och `Expire after last value update` i KNX-panelen. Se `2026-11-26-reviewed-core-40217-40336.md`. Nästa position: **40 337**.


### Senaste batch: 40 337–40 456

120 positioner granskades rad för rad: 84 aktiva Core-nycklar och 36 poster utan aktuell källtext. De 36 äldre posterna matchar exakt Lokalise-snapshoten från 2026-11-24 och uteslöts ur aktuell TM. 22 ändringar sparades i Lokalise och lästes tillbaka; 62 aktiva texter behölls. Samtliga 25 referenser löstes mot 21 mål och matchar live. 48 nycklar fanns i tidigare dokumentation och återkontrollerades mot aktuell källtext och Lokalise. Alla 84 aktiva TM-poster verifierades via API; TMX validerar med 28 713 enheter och translations-spegeln är byteidentisk. Hunspell och termbank uppdaterades med verifierade KNX-termer; testsviterna passerade 19/19 respektive 20/20. `svlang skrivregler`: inga fel. Nästa position: **40 457**. Rapport: `2026-11-26-reviewed-core-40337-40456.md`.


### Senaste batch: 40 457–40 576

120 positioner granskades rad för rad: 108 aktiva Core-nycklar och 12 poster utan aktuell källtext. De 12 äldre posterna matchar exakt 2026-11-24-snapshoten och uteslöts ur aktuell TM. 19 aktiva strängar ändrades och lästes tillbaka; 89 aktiva mål verifierades oförändrade. Alla 58 referenser matchade live. En separat retroaktiv rättelse ändrade den gemensamma `Release URL`-översättningen till `Versions-URL`, uppdaterade dess TM-post och synkade de två nuvarande aliasen. Totalt 109 TM-manifestposter verifierades via API. TMX validerar med 28 815 enheter; translations-spegeln är byteidentisk. `svlang`: inga skrivfel. Hunspell 19/19; termbank 20/20. Verktygen fick Bayesiansk/KNX-termer. Nästa position: **40 577**. Se `2026-11-26-reviewed-core-40457-40576.md` och `2026-11-26-release-url-term-correction.md`.

### Senaste batch: 48 737–48 856

120 positioner granskades rad för rad: 116 aktuella Core-nycklar och fyra historiska nycklar utan aktuell källväg (samtliga redan dokumenterade). Sju ändringar sparades och lästes tillbaka från Lokalise; övriga 109 aktiva texter verifierades oförändrade. Alla 25 referenser och 120/120 platshållaruppsättningar matchar; inga pluralnycklar. `svlang skrivregler --enable-interpunktion` rapporterade inga fel. Hunspell flaggade endast `name` i platshållarkontext; alla svenska ordformer godkändes. TMX validerar med 33 401 enheter och spegeln är byteidentisk. Nästa position: **48 857**. Se `2026-11-26-reviewed-core-48737-48856.md`.

### Senaste batch: 48 857–48 976

120 positioner granskades: 111 aktuella Core-nycklar och nio historiska nycklar utan aktuell källväg (alla redan dokumenterade). Fyra textändringar sparades och återlästes från Lokalise. Alla 18 referenser matchar aktuell engelsk källa och svensk måltext; två delade Ness Alarm-alias hade redan synkats till det gemensamma anslutningsfelet vid livekontrollen. Platshållare 120/120, inga pluralnycklar. `svlang skrivregler` och anglicismkontrollen gav inga träffar; Hunspell-träffarna gällde kodidentifierare. TMX validerar med 33 497 enheter och backupen är byteidentisk. Nästa position: **48 977**. Se `2026-11-26-reviewed-core-48857-48976.md`.

### Senaste batch: 48 977–49 096

120 positioner granskades: 111 aktuella Core-nycklar, 31 referenser och nio historiska poster utan källväg (samtliga redan dokumenterade). Sex korrigeringar i intervallet återlästes via Lokalise; en av dem sparades under detta pass och fem fanns redan sparade före kontrollen. Referenserna matchar 31/31 och platshållare 120/120. `svlang` och anglicismkontrollen gav inga träffar; Hunspell inga träffar efter att källkodidentifierare i platshållare maskats. TMX validerar med 33 600 poster och backupen är byteidentisk. Nästa position: **49 097**. Rapport: `2026-11-26-reviewed-core-48977-49096.md`.

### Senaste batch: 49 097–49 216

120 positioner granskades: 106 aktuella Core-nycklar, 42 referenser och 14 historiska nycklar utan aktuell källväg (alla redan dokumenterade). Fyra korrigeringar sparades och återlästes från Lokalise: MyNeomitis komfortlägen och substantivformer för kylning/uppvärmning. Referenser 42/42, platshållare 120/120. `svlang`, anglicismkontroll och Hunspell gav inga träffar. TMX validerar med 33 696 poster och backupen uppdaterades. Nästa position: **49 217**. Rapport: `2026-11-26-reviewed-core-49097-49216.md`.

### Senaste batch: 49 217–49 336

120 positioner granskades: 119 aktuella Core-nycklar och en historisk nyckel utan källväg (redan dokumenterad). 46 referenser matchar källtext och live-mål; platshållare 120/120. Tre korrigeringar av fläktlägen sparades och återlästes. `svlang`, anglicismkontroll och Hunspell gav inga träffar. TMX validerar med 33 799 poster och speglades. Nästa position: **49 337**. Rapport: `2026-11-26-reviewed-core-49217-49336.md`.

### Senaste batch: 49 337–49 456

120 positioner granskades: 112 aktuella Core-nycklar, 26 referenser och åtta historiska poster utan aktuell källväg (alla redan dokumenterade). Nio korrigeringar sparades och återlästes från Lokalise, bland annat fönstersensorn Vädring, uppmätta Compit-temperaturer och konsekvent term för taligenkänning. Referenser 26/26 och platshållare 120/120 matchar. `svlang` och anglicismkontroll gav inga träffar; Hunspell flaggade bara placeholder-ordet `zone`. TMX validerar med 33 888 poster och spegeln uppdaterades. Nästa position: **49 457**. Rapport: `2026-11-26-reviewed-core-49337-49456.md`.

### Senaste batch: 49 457–49 576

120 positioner granskades: 115 aktuella Core-nycklar (101 direkta strängar och 14 referenser) samt fem historiska nycklar utan aktuell källväg, alla tidigare dokumenterade. Tio förbättringar sparades och återlästes via Lokalise API, inklusive Compit-sensorn Laddningsström; övriga aktuella strängar radgranskades. Alla 14 referenser matchar efter synkning. Platshållare 120/120; inga pluralnycklar. `svlang` skrivregler och anglicismkontroll gav inga träffar. Hunspell flaggade endast produkt- och teknikord och platshållare. En Roborock-torkningsetikett (`Quick`) är kontextuellt översatt till ”Snabbtorkning”, men enumdefinitionen saknas i källcheckouten. TMX validerar med 33 986 enheter och backupen speglades. Nästa position: **49 577**. Rapport: `2026-11-26-reviewed-core-49457-49576.md`.

### Senaste batch: 49 577–49 696

120 positioner granskades: 117 aktuella Core-nycklar (112 direkta och fem referenser) samt tre historiska/källfrånvarande poster, alla redan dokumenterade. En av de tre har tom engelsk och svensk text i Lokalise och saknar källtext i aktuell Core. 19 ändringar sparades och återlästes; övriga 98 aktuella strängar behölls. Alla fem alias matchar; platshållare 120/120, inga pluralnycklar. `svlang` utan skrivregel- eller anglicismträffar. Hunspell fick fyra verifierade termer; 19/19 regressionstester passerade. Två översättningar är markerade för kontextuppföljning. TMX validerar med 34 088 poster och backupen är byteidentisk. Nästa position: **49 697**. Rapport: `2026-11-26-reviewed-core-49577-49696.md`.

### Senaste batch: 49 697–49 816

120 positioner granskades: 104 aktuella Core-nycklar (81 direkta och 23 referenser) samt 16 historiska nycklar utan aktuell källväg, alla redan dokumenterade. 15 korrigeringar sparades och återlästes; övriga 89 aktiva texter behölls. Alias 23/23, platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelproblem; en falsk anglicismträff på `backups` var ett kodexempel. Fem verifierade ord-/namnformer lades till i Hunspell; tester 19/19. `Blowout Cycle` markeras för produktuppföljning. TMX validerar med 34 186 enheter och backupen är byteidentisk. Nästa position: **49 817**. Rapport: `2026-11-26-reviewed-core-49697-49816.md`.

## TM och verktyg

- Home Assistant Core kanonisk TMX validerar nu med **28 815** enheter: 28 584 med Lokalise-ID och 231 historiska poster utan Lokalise-ID. Batch 65:s 110 aktiva Core-mål och en retroaktiv Squeezebox-rättelse finns i minnet; korrigerade poster skrevs över efter live-readback. Backupen i translations-repot är byte-identisk. Kanonisk TMX och identisk backup finns i `translations/Home-Assistant/Lokalise/sv-home-assistant-core-lokalise-verified-canonical-2026-11-26.tmx` och `tools/swedish-tm/Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-11-26.tmx`.
- Rapporter och manifest: `2026-11-25-reviewed-core-29131-29250.md` och `2026-11-25-reviewed-core-29251-29370.md`, med respektive JSON-underlag. Den äldre rapportens missade KNX-förslag för `component::knx::config_panel::dpt::options::14_004` följdes upp via fullständig nyckel och sparades som `Substansmängd`; TM-posten uppdaterades retroaktivt.
- KNX-terminologi jämfördes mot KNX Associations System Specifications. Hunspell-sv:s båda ordböcker fick stöd för `ASCII`, `Deltatid`, `Kompressibilitet`, `Magnetomotorisk`, `deltavolym`, `usb-dongel` och `Turboläge`. Philips svensk dokumentation belägger `deltavolym` och `Turboläge`; `usb-dongel` är användargodkänd. Regressionstesterna passerade **19/19**; ingen extra release gjordes.
- `svlang skrivregler` fann inga skrivregelavvikelser i någon av de två senaste batcherna. I 29251–29370 rapporterade svlang en falskt positiv V2-varning för bisatsen “när ... passerar”. Hunspell flaggade bara fragmenten `daily`, `hourly` och `link` inuti dokumentationsplatshållare; de är inte svensk måltext.
- Termbanken swedish-foss-terminology användes som stöd: dess befintliga svenska TM innehåller bland annat “deltatider” och “rörelsemängdsmoment”.

## Senaste batch: 31 697–31 816

120/120 strängar matchade Home Assistant Core-källrevisionen och ingen fullständig nyckel förekom i tidigare rapporter. 56 ändringar sparades och lästes tillbaka; 64 översättningar verifierades oförändrade. Alla 120 manifestposter liveverifierades mot Lokalise. Platshållare 120/120; inga pluraler eller referenser. TMX validerar med 20 991 enheter. Home Connects officiella programdokumentation verifierade bland annat ugnsjäsning, luftfuktighet och diskmaskinsprogram. 16 enheter fick korrekt gradtecken. svlang-test 16/16, Hunspell-sv 19/19. Se `2026-11-25-reviewed-core-31697-31816.md` och JSON-underlagen.

## Senaste batch: 31 817–31 936

94/120 poster har aktiv Core-källtext; 26 källfrånvarande poster återfanns i tidigare dokumentation. 37 mål korrigerades och lästes tillbaka; 57 verifierades oförändrade, och ett tidigare aktivt granskat mål återverifierades. Nio aliasreferenser matchar sina live-mål. Platshållare 94/94, inga pluraler. Alla 94 manifestposter verifieras via Lokalise API. TMX validerar med 21 084 enheter. svlang har noll träffar; Hunspell-sv:s 19 tester passerar. Home Connects API-dokumentation kontrollerade bland annat relativa start-/sluttider, kaffebryggning, vatten/kaffekontakttid och diskprogram. Se `2026-11-25-reviewed-core-31817-31936.md` och JSON-underlagen.

### Senaste batch: 36 017–36 136

89 aktiva nycklar granskades, 30 korrigerades och lästes tillbaka från Lokalise, 59 behölls. 31 källfrånvarande historiska poster uteslöts från TM. Alla 10 aktiva referenser matchar sina live-mål; platshållare 89/89. svlang skrivregler passerade. Recorder-gruppen var tidigare granskad och återkontrollerades mot aktuell källa. Se `2026-11-26-reviewed-core-36017-36136.md` och JSON-underlaget. Nästa position: **36 737**.

- Källuppdatering: Core-checkouten flyttades till `c03d786a2335a70d01860cae56286798bb272871`. Aktiva källsträngar i positionerna 35 417–36 496 jämfördes igen; inga ändringar upptäcktes. Lokalise-kön uppdaterades från 77 528 till 77 540 nycklar. Tolv nytillagda nycklar (`geniushub` och två MQTT-klientcertifikatsträngar) ligger sist, vid positionerna 77 529–77 540, och återstår att granska när kön nås.

## Kvarstående hinder

- Lokalise API-tokenen saknar behörighet att sätta `is_reviewed` (tidigare HTTP 403). Textändringar kan sparas och verifieras. Ingen separat Reviewed-markering har därför kunnat sättas.
- Inventeringen 2026-11-25 fann **203 aktuella Core-källnycklar som saknas helt i Lokalise**. Skapande/import av nycklar avslogs tidigare med HTTP 403; se `2026-11-25-full-core-missing-audit.md`.
- Totalt **685** källfrånvarande/historiska nycklar är exkluderade från aktuell Core-täckning. Tio flyttade nycklar från det senaste blocket har aktuella mål senare i Lokalise-ordningen och är markerade för granskning vid respektive position.
- Granskningen är **inte klar**. Fortsätt från position **37 097**; kontrollera källvägar, nya strängar, tidigare rapporter, referenser och hela Core-inventeringen.

## Äldre batch: 31 457–31 576

108/108 aktuella poster matchar Core-källan. Bland 101 nya aktiva nycklar korrigerades 14 och 87 verifierades oförändrade; sju tidigare granskade aktiva nycklar återverifierades. Tolv tidigare rapporterade nycklar saknar aktiv källväg och uteslöts. Alla 17 alias matchar live. Kanonisk TMX validerar med 20 760 enheter. Se `2026-11-25-reviewed-core-31457-31576.md` och JSON-underlagen.

## Föregående batch: 30 977–31 096

104/120 nycklar matchar Core-källrevision `86a2eabe7e43f526db5821ef068087ce8404ae07`; 31 mål korrigerades, sparades och återlästes, 73 verifierades utan ändring. 16 källfrånvarande poster uteslöts ur Core-TM. 33 referensalias matchar live-målen efter synkning. Platshållare 104/104; inga pluralnycklar. Retroaktiv PoolDose-terminologi synkades på fem ytterligare nycklar. Kanonisk TMX validerar med 20 027 enheter. Se `2026-11-25-reviewed-core-30617-30736.md` och JSON-underlagen. Nästa position: **30 857**.

## Senaste batch: 30 737–30 856

110/120 poster matchade aktuell Core-källa; två hade redan granskats. Bland 108 nya aktiva strängar korrigerades 33 och 75 verifierades oförändrade; 10 källfrånvarande poster uteslöts. Alla 31 aliasreferenser matchar sina live-mål. Två KNX-referensmål synkades retroaktivt. Kanonisk TMX validerar med 20 132 enheter. Se `2026-11-25-reviewed-core-30737-30856.md` och JSON-underlagen.

## Senaste batch: 30 857–30 976

115/120 poster matchade aktuell Core-källa; två av de 115 hade redan granskats och återverifierades. Av 113 nya aktiva strängar korrigerades 6 och 107 verifierades oförändrade; 5 källfrånvarande poster uteslöts. Alla 24 aliasreferenser upplöstes mot aktuell Core-källa och liveöversättningar i Lokalise och matchade. Platshållare 115/115; inga pluralnycklar. Ohmes `Måltid` ändrades till `Önskad sluttid` efter kontroll av Ohmes eget uttryck ”ready by”. TM-manifestet lägger till 113 nya nycklar och återverifierar två befintliga; kanonisk TMX validerar med 20 245 enheter. `svlang skrivregler` fann inga fel. Nästa position: **30 977**. Se `2026-11-25-reviewed-core-30857-30976.md` och JSON-underlagen.

## Återverifierat överlapp: 29 611–30 616

Livekontroll av 1 006 tidigare dokumenterade fullständiga nycklar: 742 matchar aktuell Core-källrevision och deras aktuella Lokalise-texter stämmer med sparad TM; 264 är källfrånvarande. Ingen källdrift eller textskillnad hittades. Inget nytt översättningsarbete räknas. Se `2026-11-25-revalidated-overlap-core-29611-30616.md` och JSON-underlaget. Nästa nyckel utan tidigare fullnyckelrapport: **30 617**.

## Näst senaste batch: 29 251–29 370

85/120 poster matchar aktuell Core-källrevision `86a2eabe7e43f526db5821ef068087ce8404ae07`; samtliga 85 översättningar granskades, varav 31 alias jämfördes med 21 live-mål, 31/31 matchade. 35 Lokalise-poster saknar aktiv källa i den aktuella Core-checkouten och har inte räknats in i aktuell täckning eller TM. Live-manifest verifierat 85/85. Ingen översättning ändrades. Inga pluraler eller platshållaravvikelser. Fullständiga rader finns i `2026-11-25-reviewed-core-29251-29370.md` och JSON-underlag.

## Senaste batch: 29 131–29 250

120/120 aktuella Core-nycklar matchar revision `86a2eabe7e43f526db5821ef068087ce8404ae07`. 17 ändringar sparades och återlästes, 103 texter behölls. Referensalias: 0; pluralnycklar: 0; platshållaravvikelser: 0. Live-manifest verifierat 120/120. Kanonisk TMX validerar med 19 921 enheter. KNX-termerna inkluderar korrigeringar för deltatid, generiska signerade/osignerade heltal, värmeledningsförmåga, mekanisk spänning, rymdvinkel, rörelsemängd, massflöde, elektromotorisk spänning, elektrisk konduktivitet och rörelsemängdsmoment. Se `2026-11-25-reviewed-core-29131-29250.md` och dess JSON-underlag. Nästa position: **29 371**.

---

## Fortsatt radgranskning 2026-11-25 – position 27811–28020

Tre tidigare rapporter hade redan radgranskat intervallet och innehöll osparade förslag. Samtliga 210 positioner jämfördes mot aktuell Core-revision; 107 matchar aktuell källa och 103 är historiska källfrånvarande poster. Femton giltiga måltextförslag sparades och lästes tillbaka via Lokalise API; 92 befintliga aktuella mål verifierades utan språkändring. 29 referensalias jämfördes live med sina mål och samtliga matchar. Sex gamla `condition_behavior::options::any`-förslag saknar aktuell Core-nyckel och har hållits utanför TM. TMX-manifestets samtliga 107 nyckelidentiteter, engelska källor och svenska mål verifierades live med Lokalise API. Rapport och manifest: `2026-11-25-reviewed-core-27811-28020.md`, `2026-11-25-reviewed-core-27811-28020-changes.json`, `2026-11-25-reviewed-core-27811-28020-references.json` och `2026-11-25-reviewed-core-27811-28020-tm.json`.

## Fortsatt radgranskning 2026-11-25 – position 28021–28050

Den aktuella Lokalise-ordningen gav 30 nyckelposter efter position 28020. 29 matchar Core-källrevision `86a2eabe7e43f526db5821ef068087ce8404ae07`; 10 svenska mål ändrades och lästes tillbaka, 19 verifierades oförändrade. En äldre Ondilo-nyckel finns inte längre i Core-källan och uteslöts. Sexton referensalias matchar live-målen. Verktygsstödet kompletterades med `Inverter` → `växelriktare` i HA-terminologin samt `växelriktarström` och WaterFurnace-former i Hunspell-sv. TMX-manifestet för 29 aktuella poster verifierades live. Se `2026-11-25-reviewed-core-28021-28050.md` med JSON-underlag.


### Senaste batch: 33 977–34 096

93 aktiva Core-nycklar och 27 historiska/källfrånvarande poster granskades. 25 mål sparades och lästes tillbaka, samt två NUT-temperaturalias uppdaterades efter ändring av delade mål. 68 aktiva texter verifierades utan ändring. Alla 45 referenser kontrollerades; 37 matchar direkt och åtta Whirlpool-alias följer dokumenterade TM-uppdateringar till framtida källpositioner. Platshållare 93/93, inga pluraler. 25 historiska poster var tidigare dokumenterade. Två exakta källvägar har flyttats och följs upp vid sina nya köpositioner. Rapport: `2026-11-26-reviewed-core-33977-34096.md` med JSON-underlag. Nästa position: **34 097**.

### Senaste batch: 34 097–34 216

102 aktuella Core-nycklar, 18 historiska poster. 29 måltexter sparades och lästes tillbaka; 73 aktiva texter behölls. Alla 27 aliasreferenser matchar, platshållare 102/102 och inga pluraler. 30 tidigare granskade rader återfanns. Åtta Whirlpool-mål plus matchande alias synkades retroaktivt i Lokalise och TMX. `sv-home-assistant-core-lokalise-verified-canonical-2026-11-26.tmx` validerar med 23 010 enheter. Matter EVSE-termer och NUT `Floating` är noterade för protokollkontroll. Se `2026-11-26-reviewed-core-34097-34216.md` och JSON-underlaget. Nästa position: **34 217**.

### Senaste batch: 34 217–34 336

110 aktuella Core-nycklar och 10 källfrånvarande poster radgranskades. 16 ändringar i intervallet sparades och lästes tillbaka, plus ett NUT-referenstarget utanför intervallet; 94 aktiva mål i intervallet verifierades oförändrade. Alla 36 referenser matchar live-mål. Platshållare 110/110; inga pluraler. 14 nycklar återfanns i tidigare rapporter. TMX validerar med 23 118 enheter och varje aktiv manifestpost matchar. Hunspell-sv fick tillägget `ineffekt` i båda ordböckerna och regressionerna; 20/20 tester passerade. Se `2026-11-26-reviewed-core-34217-34336.md` med JSON-underlag. Nästa position: **34 337**.

### Senaste batch: 48 737–48 856

120 positioner granskades rad för rad: 116 aktuella Core-nycklar och fyra historiska nycklar utan aktuell källväg (samtliga redan dokumenterade). Sju ändringar sparades och lästes tillbaka från Lokalise; övriga 109 aktiva texter verifierades oförändrade. Alla 25 referenser och 120/120 platshållaruppsättningar matchar; inga pluralnycklar. `svlang skrivregler --enable-interpunktion` rapporterade inga fel. Hunspell flaggade endast `name` i platshållarkontext; alla svenska ordformer godkändes. TMX validerar med 33 401 enheter och spegeln är byteidentisk. Nästa position: **48 857**. Se `2026-11-26-reviewed-core-48737-48856.md`.

### Senaste batch: 48 857–48 976

120 positioner granskades: 111 aktuella Core-nycklar och nio historiska nycklar utan aktuell källväg (alla redan dokumenterade). Fyra textändringar sparades och återlästes från Lokalise. Alla 18 referenser matchar aktuell engelsk källa och svensk måltext; två delade Ness Alarm-alias hade redan synkats till det gemensamma anslutningsfelet vid livekontrollen. Platshållare 120/120, inga pluralnycklar. `svlang skrivregler` och anglicismkontrollen gav inga träffar; Hunspell-träffarna gällde kodidentifierare. TMX validerar med 33 497 enheter och backupen är byteidentisk. Nästa position: **48 977**. Se `2026-11-26-reviewed-core-48857-48976.md`.

### Senaste batch: 48 977–49 096

120 positioner granskades: 111 aktuella Core-nycklar, 31 referenser och nio historiska poster utan källväg (samtliga redan dokumenterade). Sex korrigeringar i intervallet återlästes via Lokalise; en av dem sparades under detta pass och fem fanns redan sparade före kontrollen. Referenserna matchar 31/31 och platshållare 120/120. `svlang` och anglicismkontrollen gav inga träffar; Hunspell inga träffar efter att källkodidentifierare i platshållare maskats. TMX validerar med 33 600 poster och backupen är byteidentisk. Nästa position: **49 097**. Rapport: `2026-11-26-reviewed-core-48977-49096.md`.

### Senaste batch: 49 097–49 216

120 positioner granskades: 106 aktuella Core-nycklar, 42 referenser och 14 historiska nycklar utan aktuell källväg (alla redan dokumenterade). Fyra korrigeringar sparades och återlästes från Lokalise: MyNeomitis komfortlägen och substantivformer för kylning/uppvärmning. Referenser 42/42, platshållare 120/120. `svlang`, anglicismkontroll och Hunspell gav inga träffar. TMX validerar med 33 696 poster och backupen uppdaterades. Nästa position: **49 217**. Rapport: `2026-11-26-reviewed-core-49097-49216.md`.

### Senaste batch: 49 217–49 336

120 positioner granskades: 119 aktuella Core-nycklar och en historisk nyckel utan källväg (redan dokumenterad). 46 referenser matchar källtext och live-mål; platshållare 120/120. Tre korrigeringar av fläktlägen sparades och återlästes. `svlang`, anglicismkontroll och Hunspell gav inga träffar. TMX validerar med 33 799 poster och speglades. Nästa position: **49 337**. Rapport: `2026-11-26-reviewed-core-49217-49336.md`.

### Senaste batch: 49 337–49 456

120 positioner granskades: 112 aktuella Core-nycklar, 26 referenser och åtta historiska poster utan aktuell källväg (alla redan dokumenterade). Nio korrigeringar sparades och återlästes från Lokalise, bland annat fönstersensorn Vädring, uppmätta Compit-temperaturer och konsekvent term för taligenkänning. Referenser 26/26 och platshållare 120/120 matchar. `svlang` och anglicismkontroll gav inga träffar; Hunspell flaggade bara placeholder-ordet `zone`. TMX validerar med 33 888 poster och spegeln uppdaterades. Nästa position: **49 457**. Rapport: `2026-11-26-reviewed-core-49337-49456.md`.



## TM och verktyg

- Home Assistant Core-kanonisk TMX är uppdaterad till position 49 816, inklusive de senaste tilläggen och retroaktiva alias. XML/proveniensvalideraren godkände **34 186** enheter; 33 955 har Lokalise-ID och 231 är historiska poster utan sådant ID. Varje batchpost anger nu också den exakta Core-källrevisionen i verifieringsproveniensen.
- swedish-foss-terminology innehåller åtta projektspecifika HA-termer för OpenEVSE, ViCare, USB-dongel, Tibbers hushållsnod, Matter-temperaturavvikelse, Yardians tryckslag, HDFurys hotplug-knapp och KNX-termen datapunkttyp. Exporterna CSV/TBX/JSONL validerades; termbankens 20 tester passerade. Tibber-tolkningen är markerad som källbaserad slutsats med uppföljning.
- Hunspell-sv innehåller HA-termerna och hårdvaruidentifierarna från granskningen, däribland Tibber, OpenAI, Proxmox, SMA, Namecheap, HDFury, `upptäckbar`, `inomhusluftkvalitet`, `skåptorrt`, `stryktorrt`, `XL-kaffe`, `nattdisk`, `försköljning`, `kaffemaskinprogram` och `spoltryck`. Ordboksräknarna och stavningskontrollen verifierades. Deklarerade poster kontrollerades. Hunspell-sv validerades och släpptes som `v2026.11.25`; PyPI-publiceringen lyckades. swedish-foss-terminology-exporter validerades och uppdaterades.
- svlang skrivregler fann inga skrivregelavvikelser i senaste batcherna; en regressionstestad regel flaggar felaktigt ordningstecken (º) i temperaturvärden. Platshållarkontrollen fann 0 avvikelser av 120 i senaste batchen.

- Källuppdatering: Core-checkouten flyttades till `c03d786a2335a70d01860cae56286798bb272871`. Aktiva källsträngar i positionerna 35 417–36 496 jämfördes igen; inga ändringar upptäcktes. Lokalise-kön uppdaterades från 77 528 till 77 540 nycklar. Tolv nytillagda nycklar (`geniushub` och två MQTT-klientcertifikatsträngar) ligger sist, vid positionerna 77 529–77 540, och återstår att granska när kön nås.

## Kvarstående hinder och uppföljning

- Lokalise API-tokenen får ändra översättningstexter men får HTTP 403 (No permission to update translation status) för att sätta is_reviewed. Ingen browser är tillgänglig i den här chatten. Därför har ändrade mål sparats, men Lokalises separata Reviewed-markering kunde inte sättas.
- Den fullständiga Core-inventeringen från 2026-11-25 fann **203 aktuella Core-källnycklar som saknas helt i Lokalise**. API-anropen för att skapa nycklar/importera fil avslogs med HTTP 403; den listan finns i 2026-11-25-full-core-missing-audit.md. Detta blockerar 100 % lokaliseringsomfattning oberoende av radgranskningen.
- Totalt 298 källfrånvarande positioner i de hittills granskade intervallen har inte räknats som aktuell Core-täckning. Tidigare rapporter identifierar äldre HDFury- och frontend-/historiknycklar som kräver eventuell separat korsmappning.
- Granskningen är **inte klar**. Nästa steg är fortsätta rad för rad från Lokalise-position 31 097, upptäcka nytillkomna strängar, matcha gamla rapporter via fullständig nyckel, spara ändringar direkt i Lokalise och synkronisera kanonisk TMX löpande.


## Fortsatt radgranskning 2026-11-25 – position 28051–28170

90/120 poster matchade Core-källrevisionen och granskades; 46 mål ändrades och lästes tillbaka, 44 behölls. 30 källfrånvarande poster hålls utanför TM. 20 referensalias verifierades, en avvikelse synkades. Platshållare 90/90; inga pluralformsposter. Se `2026-11-25-reviewed-core-28051-28170.md` och dess JSON-underlag. TM-manifestets 90 poster är liveverifierade; kanonisk TMX validerar med 18 971 enheter. Tibbers `load`-tolkning som hushållsnod är källbaserad men inväntar eventuell formell bekräftelse från Tibber.

## Senaste batch: 31 577–31 696

111/120 poster har aktuell Core-källtext. 45 aktiva mål korrigerades och lästes tillbaka; 66 verifierades oförändrade. Nio historiska poster saknar aktiv källväg. En äldre Home Connect-sträng korrigerades separat men uteslöts ur aktuell TM. Båda aliasreferenserna matchar live-målen; platshållare 111/111 och inga pluralnycklar. Kanonisk TMX validerar med 20 871 enheter. 27 temperatursträngar rättades från º till °; svlang fick motsvarande skrivregel. Hunspell-sv uppdaterades med `skåptorrt` och `stryktorrt`; dess 19 tester passerar. Se `2026-11-25-reviewed-core-31577-31696.md` och JSON-underlagen. Osäkra robotprogramsetiketter redovisas där.

## Fortsatta hinder

- Lokalise-API:t nekar fortfarande uppdatering av `is_reviewed` med HTTP 403; översättningstexterna kan sparas och återläsas.
- 203 Core-källnycklar saknas i Lokalise; key/import-skapande har tidigare nekats med HTTP 403.
- Granskningen är inte klar. Nästa liveposition är 28 651.


## Fortsatt radgranskning 2026-11-25 – position 28171–28290

88 av 120 rader matchar aktuell Core-källa och granskades rad för rad. 19 ändringar sparades och lästes tillbaka, 69 mål behölls. 32 historiska poster saknar aktiv Core-källsträng och hålls utanför TM. Alla 25 referensalias matchade sina Lokalise-mål. Platshållare: 88/88. TMX-manifestets 88 nyckelidentiteter, engelska källor och svenska mål verifierades live med Lokalise API; TMX validerar med 19 054 enheter. Se `2026-11-25-reviewed-core-28171-28290.md` och tillhörande JSON-underlag.


## Fortsatt radgranskning 2026-11-25 – position 28291–28410

112 av 120 poster matchar aktuell Core-källa och granskades rad för rad; 29 ändringar sparades och återlästes, 83 mål behölls. Åtta historiska poster saknar aktiv källsträng. Alla 24 aliasreferenser verifierades live; fyra LG ThinQ-mål korrigerades retroaktivt och därefter matchade 24/24. Platshållare kontrolleras i manifestet. Manifestets 112 batchposter verifierades via Lokalise API. TMX innehåller 19 255 giltiga enheter. Se `2026-11-25-reviewed-core-28291-28410.md` och tillhörande JSON.


## Fortsatt radgranskning 2026-11-25 – position 28411–28530

86 av 120 poster matchade aktuell Core-källa och granskades rad för rad. 20 ändringar sparades och lästes tillbaka; 66 aktuella mål verifierades oförändrade. 34 historiska poster uteslöts ur aktuell Core-TM. Platshållare matchar 86/86; inga pluralnycklar. TM-manifestets samtliga 86 nycklar och mål verifierades live. Se `2026-11-25-reviewed-core-28411-28530.md` och tillhörande JSON. USB-dongel är bekräftad i termbanken och godkänns av båda Hunspell-ordlistorna.

Referensalias i batchen 28411–28530: 18 av 18 verifierade mot live-målen utan avvikelse.


## Fortsatt radgranskning 2026-11-25 – position 28531–28650

101 av 120 poster matchade aktuell Core-källa och granskades rad för rad. 54 måländringar sparades och återlästes; 47 oförändrade mål verifierades. Nitton källfrånvarande poster uteslöts ur aktuell Core-TM. Alla 16 aliasreferenser matchade live; platshållarna matchar 101/101 och inga pluralnycklar fanns. Alla 101 manifestposter verifierades live. TMX innehåller 19 353 enheter. Hunspell hittade en korrekt teknisk KNX-term, `datapunkttyper`, som nu stöds i ordlistan och termbanken enligt officiell svensk KNX-terminologi. Se `2026-11-25-reviewed-core-28531-28650.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 28651–28770

109 av 120 rader matchar aktuell Core-källa; 26 svenska texter ändrades, sparades och återlästes via Lokalise API. 83 befintliga mål granskades utan ändring. Elva poster saknar aktuell Core-källtext och uteslöts ur aktuell TM. 32 alias verifierades mot referensmål; tre mål (Open Router samt två Fressnapf-poster) korrigerades retroaktivt så att alias och mål överensstämmer. Platshållare 109/109; inga pluralnycklar. Alla 111 manifestposter är liveverifierade. Kanonisk TMX validerar med 19 459 enheter. Se `2026-11-25-reviewed-core-28651-28770.md` och JSON-underlagen. Nästa position: 28 771.


## Fortsatt radgranskning 2026-11-25 – position 28771–28890

120/120 rader matchar aktuell Core-källa. 57 texter sparades och lästes tillbaka; 63 befintliga mål granskades utan ändring. Inga historiska poster eller alias i batchen, inga pluralnycklar, platshållare 120/120. Tidigare förslag om Fluss, Velbus, Telegram Bot, klimat- och luftfuktarutlösare synkades efter kontroll av aktuell källtext. TMX-manifestet liveverifierades och kanonisk TMX validerar med 19 571 enheter. Hunspell avslöjade falska flaggningar för `börvärdet`-former, `hysteresband` och KLF200-sammansättningar; verktygets dictionaries och regressioner uppdaterades, 20/20 tester passerade. Ingen ny Hunspell-release gjordes efter samma dags release `v2026.11.25`. Nästa position: 28 891. Se `2026-11-25-reviewed-core-28771-28890.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 28891–29010

120/120 poster matchar aktuell Core-källa. 40 översättningar ändrades, sparades och återlästes via Lokalise API; 80 lämnades oförändrade efter granskning. Inga alias, källfrånvarande poster eller pluralnycklar. Platshållare 120/120; svlang utan skrivregelfel. Liveverifierat manifest och TMX validerar med 19 688 enheter (19 457 Lokalise-ID, 231 äldre ID). Tidigare dokumenterade förslag för ljus-, lås-, VELUX-, väder- och sirensträngar hanterades efter ny källkontroll. Verktygsgranskningen lade till VELUX i Hunspell-sv; 20/20 tester passerade, ingen andra release samma dag. Nästa position: 29 011. Se `2026-11-25-reviewed-core-28891-29010.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 29011–29130

120/120 poster matchar aktuell Core-källa. 23 översättningar sparades och lästes tillbaka; 97 befintliga mål granskades och behölls. Inga alias, historiska poster eller pluralnycklar. Platshållare 120/120, svlang utan skrivregelfel och Hunspell utan kvarvarande stavningsvarningar. TMX-manifestet liveverifierades; kanonisk TMX validerar med 19 800 enheter. Tidigare förslag för temperaturtrösklar och KNX generisk flyttalstyp följdes upp. Rättade `datapunktstyp` till `datapunkttyp`. Hunspell-sv fick stöd och regressioner för DPT, PM1/PM2/PM4/PM10 och VOC, plus ord från föregående batcher; 20/20 tester passerade, ingen andra release samma dag. Nästa position: 29 131. Se `2026-11-25-reviewed-core-29011-29130.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 31937–32056

114 av 120 poster matchar aktiv Core-källa; 36 översättningar korrigerades, sparades och återlästes via Lokalise API. 70 andra aktiva mål verifierades oförändrade och åtta tidigare granskade aktiva mål återverifierades. Sex historiska källsaknade poster dokumenterades och uteslöts ur aktiv Core-TM. Alla nio referensalias matchar live-målen. Platshållare 114/114; inga pluralnycklar. `svlang skrivregler` gav inga träffar. Hunspell-signaler gäller märken, namn och kodtermer; ingen ny ordlisteterm behövdes. TMX validerar med 21 188 enheter efter 104 nettotillägg och tio uppdateringar. Se `2026-11-25-reviewed-core-31937-32056.md` och JSON-underlagen. Nästa position: 32 057.


## Fortsatt radgranskning 2026-11-25 – position 32057–32176

120/120 poster matchar aktuell Core-källa. 17 översättningar korrigerades, sparades och återlästes via Lokalise API; 100 andra mål verifierades oförändrade, varav tre tidigare rapporterade återverifierades. Alla 75 aliasreferenser matchar sina källmål och svenska live-mål. Platshållare 120/120; inga pluralnycklar. `svlang skrivregler` gav inga träffar. Hunspell flaggar kvar produktnamn och identifierare utan behov av ordlisteändring. TMX validerar med 21 307 enheter. Nästa position: 32 177. Se `2026-11-25-reviewed-core-32057-32176.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32177–32296

90 av 120 poster matchar aktuell Core-källa och granskades. 11 texter korrigerades, sparades och lästes tillbaka via Lokalise API; 79 aktiva mål verifierades oförändrade. De övriga 30 historiska nycklarna saknar aktuell källtext och är dokumenterade men exkluderade ur Core-TM. Alla 65 aktiva alias matchar sina engelska och svenska live-mål. Platshållare 90/90; inga pluralnycklar. `svlang skrivregler` gav inga träffar; Hunspell-flaggor är produktnamn, identifierare och platshållare. TMX validerar med 21 397 enheter. Nästa position: 32 297. Se `2026-11-25-reviewed-core-32177-32296.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32297–32416

104 av 120 rader matchar aktiv Core-källa; 16 källsaknade historiska poster var redan dokumenterade och uteslöts ur aktiv Core-TM. 32 aktiva mål korrigerades, sparades och lästes tillbaka; 72 verifierades oförändrade, varav sex tidigare granskade mål återverifierades. 40 aliasreferenser matchar källmål och svenska live-mål. Tre delade Habitica-texter och deras alias synkades. Platshållare 104/104; inga pluraler. `svlang skrivregler` gav inga träffar; Hunspell-flaggor gäller främst produktnamn, identifierare och platshållare. TMX validerar med 21 498 enheter. Nästa position: 32 417. Se `2026-11-25-reviewed-core-32297-32416.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32417–32536

116 av 120 rader matchar aktiv Core-källa; fyra historiska källsaknade poster var redan dokumenterade och lämnades utanför Core-TM. 33 aktiva måländringar sparades och lästes tillbaka; 83 verifierades oförändrade, varav en tidigare granskad. Alla 15 aliasreferenser matchar live. Platshållare 116/116; inga pluraler. `svlang skrivregler` gav inga träffar. Hunspell hade saknat korrekta ZHA-sammansättningar `eco-läge` och `hysteresläge`; båda ordböckerna och regressionstestet uppdaterades, 20/20 tester passerade. Ingen ny release gjordes samma dag. TMX validerar med 21 614 enheter. Två produktkontextfall (`Reverse` och Govee-effekten `Crossing`/scenetiketterna) är markerade för uppföljning i batchrapporten. Nästa position: 32 897. Se `2026-11-25-reviewed-core-32417-32536.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32537–32656

86 av 120 poster matchar aktiv Core-källa; 34 historiska poster utan aktuell källtext dokumenterades och uteslöts ur aktuell Core-TM. 23 aktiva mål ändrades, sparades och återlästes; 63 verifierades oförändrade. Två tidigare granskade aktiva mål återverifierades. Alla 15 referensalias matchar live. Platshållare 86/86; inga pluralnycklar. Korrigeringarna omfattar SmartThings-programfaser, maskinstatus och gasmätarens fält. SmartThings-dokumentationen verifierade gasmätarens värmevärde, mättidpunkt och normalstatus för kolmonoxiddetektorn ([Capabilities Reference](https://developer.smartthings.com/docs/devices/capabilities/capabilities-reference)). TMX validerar med 21 881 enheter (21 650 Lokalise-ID och 231 historiska). Nästa position: 32 897. Se `2026-11-25-reviewed-core-32537-32656.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32657–32776

113 av 120 poster matchar aktiv Core-källa; sju historiska poster saknar aktiv källtext och är uteslutna ur Core-TM. 39 tidigare rapporterade aktiva nycklar återverifierades; 17 mål ändrades, sparades och lästes tillbaka; 96 aktiva mål verifierades utan ändring. Av 31 referensalias matchar 28 delade live-mål. Tre kontextuella avvikelser granskades: rökdetektorns `clear` och `detected` behöver egna svenska uttryck trots delade CO-referenser, och lägesvärdet `stop` är substantivet ”Stopp” i stället för åtgärdsreferensens ”Stoppa”. Platshållare 113/113; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell-flaggor gäller främst produkt-/modellnamn. TMX validerar med 21 881 enheter (21 650 Lokalise-ID, 231 historiska). Validerarens tillåtna TM-statusar utökades med `revalidated-prior-review` och regressionstest lades till; 4/4 tester passerade. Robottillståndet `after`, robotläget `reserve` och torktumlarens `internal_care` behöver produktkontext för finöversättning. Nästa position: 32 897. Se `2026-11-25-reviewed-core-32657-32776.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32777–32896

109 av 120 poster matchar aktiv Core-källa; elva historiska poster saknar aktuell källtext och uteslöts ur Core-TM. Inga aktiva nycklar behövde granskas dubbelt. 32 översättningar ändrades, sparades och lästes tillbaka; 77 aktiva mål verifierades oförändrade. Alla 51 källreferenser matchar live efter att Habiticas frekvensfält och deras gemensamma mål uppdaterades synkroniserat. Platshållare 109/109; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell-verktyget flaggade det korrekta svenska `uppgiftsalias` och dess former; båda ordlistorna och regressionerna uppdaterades, 20/20 tester passerade. Balboa-terminologi kontrollerades mot tillverkarens dokumentation för pumpfyllning vid start och felkoden `Hot fault`. TMX validerar med 21 881 enheter (21 650 Lokalise-ID, 231 historiska). Nästa position: 32 897. Se `2026-11-25-reviewed-core-32777-32896.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32897–33016

118 av 120 poster matchar aktuell Core-källa; två historiska poster utan aktuell källväg uteslöts ur Core-TM. 15 aktiva nycklar återverifierades från äldre rapporter; 34 måländringar sparades och lästes tillbaka och 84 mål verifierades utan ändring. Två tidigare korrigerade IronOS-översättningar förbättrades ytterligare. Alla 54 källreferenser matchar live efter synkning av Habiticas checklist- och påminnelsemål med alias. Platshållare 118/118; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell saknade de korrekta svenska sammansättningarna `checklistpunkt` och `lödspets`; båda ordlistorna och regressionerna uppdaterades, 20/20 tester passerade. TMX validerar med 21 984 enheter (21 753 Lokalise-ID, 231 historiska). Nästa position: 33 017. Se `2026-11-25-reviewed-core-32897-33016.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 33017–33136

109 av 120 poster matchar aktiv Core-källa; elva historiska poster saknar aktiv källtext och uteslöts ur Core-TM. Två tidigare aktiva nycklar återverifierades. 30 ändringar i intervallet sparades och lästes tillbaka; två AccuWeather-mål ändrades retroaktivt och synkades med sina alternativalias. 79 aktiva mål verifierades utan ändring. Alla 34 källreferenser matchar live. Platshållare 109/109; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell fick stöd för `moppningsrutt`, `rumsnamn` och relevanta HA-produkt-/protokollnamn; regressionstesterna passerade 19/19. TMX validerar med 22 093 poster (21 862 Lokalise-ID, 231 historiska). Följdes av batcherna 33 137–33 256 och 33 257–33 376; nästa position: 33 377. Se `2026-11-25-reviewed-core-33017-33136.md` och JSON-underlagen.

## Fortsatt radgranskning 2026-11-25 – position 33137–33256

107 av 120 poster matchar aktiv Core-källa; 13 historiska poster var redan kända och uteslöts ur Core-TM. 18 måländringar sparades och lästes tillbaka; 89 aktiva mål verifierades oförändrade. Alla 77 referensalias matchar aktuella källmål och svenska live-mål. Sex delade Habitica-mål korrigerades retroaktivt och de sex aliasen i intervallet synkades. Ytterligare sex create_daily-alias på position 33 725–33 749 kontrollerades efter målsynken och matchade; de återkontrolleras i sin ordinarie omgång. Platshållare 107/107; inga pluralnycklar. `svlang skrivregler` fann inga fel. Hunspell-sv:s ordlistor fick `sviträknare` och vanliga böjningar; testerna passerade 19/19. Ingen ny release gjordes. Home Assistant-TM validerar med 22 212 poster. Se `2026-11-25-reviewed-core-33137-33256.md` och JSON-underlagen. Nästa position: **33 257**.

## Föregående radgranskning 2026-11-25 – position 33257–33376

117 av 120 poster matchar aktiv Core-källa; tre tidigare kända historiska poster utan aktiv källtext uteslöts ur Core-TM. Fyra aktiva poster fanns redan i äldre fullnyckelrapporter; två av deras översättningar förbättrades. Totalt 46 ändringar sparades och lästes tillbaka, 71 aktiva mål verifierades oförändrade. Av 35 referenser matchar 13 mål ordagrant; 22 Reolink-alias fick källtroget kontextuella händelsetexter i stället för gastillståndens generiska ”Klar” och ”Detekterad”. Platshållare 117/117; inga pluraler. `svlang skrivregler` utan träffar. Hunspell-sv uppdaterades med `nivålås` samt Ohme-, Reolink- och Snoo-former; regressionstesterna passerade 19/19. Ingen ny release gjordes. Home Assistant-TM validerar med 22 325 poster. Se `2026-11-25-reviewed-core-33257-33376.md` och JSON-underlagen. Nästa position: **33 377**.

## Fortsatt radgranskning 2026-11-26 – position 33377–33496

118 av 120 poster matchar aktiv Core-källa; två äldre nycklar saknar aktiv källtext och uteslöts. En tidigare rapporterad aktiv nyckel återgranskades. 64 texter ändrades, sparades och lästes tillbaka; 54 aktiva mål verifierades oförändrade. Alla 32 referensalias matchar live-mål efter synkning. Platshållare 118/118; inga pluralnycklar. `svlang skrivregler` fann inga avvikelser; dess naturlighetskontroll gav fem heuristiska V2-varningar som bedömdes manuellt. Hunspell-sv fick giltiga HA-produktnamn, tekniska förkortningar och orden `avlarmat`, `förbryggning` och `rpm`; testerna passerade 19/19. Home Assistant-TM validerar med 22 440 enheter (22 209 Lokalise-ID och 231 historiska). Se `2026-11-26-reviewed-core-33377-33496.md` och JSON-underlagen. Nästa position: **33 497**.


## Fortsatt radgranskning 2026-11-26 – position 33497–33616

113 av 120 nycklar matchar aktuell Core-källa, inklusive en nyckel med ändrad källväg; sju redan dokumenterade historiska nycklar uteslöts. 58 aktiva måltexter ändrades: 50 direkta Lokalise-ändringar sparades/lästes tillbaka och åtta Home Connect-alias följde det delade Present-målet. Ytterligare 39 sensoralias utanför ordinarie positioner uppdaterades retroaktivt via samma mål; Vodafone Stations delade värdmål korrigerades också. 55 aktiva mål verifierades oförändrade. Samtliga 40 referensalias i batchen matchar sina 19 live-mål efter ändringarna. Platshållare 113/113; inga pluralnycklar. `svlang skrivregler` fann inga fel; heuristiska träffar bedömdes manuellt. Hunspell-sv fick `skrynkelskydd` och HA-ord/varumärkesformer; tester 19/19. Ingen ny release gjordes; verktygsändringen pushades i `yeager/hunspell-sv` commit `5d9a0c5`. Home Assistant TMX validerar med 22 580 enheter. Se `2026-11-26-reviewed-core-33497-33616.md`, JSON-underlagen, `2026-11-26-home-connect-present-aliases.json`, `2026-11-26-reference-audit-33497-33616.json` och `2026-11-26-retroactive-reference-targets.json`. Nästa position: **33 737**.

## Fortsatt radgranskning 2026-11-26 – position 33617–33736

120/120 poster matchar aktuell Core-källa. 19 Home Connect-översättningar korrigerades, sparades via Lokalise API och lästes tillbaka; 70 aktiva texter verifierades oförändrade och 31 tidigare dokumenterade poster återverifierades. Alla 85 källreferenser matchar aktuell källa och svenska live-mål. Platshållare 120/120; inga pluralnycklar. Home Connect API-dokumentation bekräftar i-Dos låg nivå, instruktionen att ställa mjölkbehållaren svalt, fettfilterrengöring och robotdammsugarens åtgärd. `svlang skrivregler` gav inga fel; Hunspell flaggade enbart varumärkesdelarna i `Calc'N'Clean`, manuellt godkända. Termbankens generiska `Cleaning`-träffar var inte kontextuellt användbara. TMX validerar med 22 669 poster (22 438 Lokalise-ID, 231 historiska); 89 nya manifestposter lades till och 31 ersattes/återverifierades. Se `2026-11-26-reviewed-core-33617-33736.md` och JSON-underlagen. Nästa position: **33 737**.


## Fortsatt radgranskning 2026-11-26 – position 33737–33856

112 av 120 nycklar matchar aktuell Core-källa; åtta redan rapporterade historiska poster uteslöts. 31 direkta översättningar korrigerades och lästes tillbaka, och en Habitica-aliastext följde en korrigerad referens; dessutom uppdaterades Habiticas delade månadsbeskrivning och aliaset `update_daily` retroaktivt. Bland aktiva rader verifierades 75 utan ändring och fem tidigare granskade återverifierades. Alla 29 källreferenser och platshållare matchar; inga pluralnycklar. Home Assistant MQTT-, Reolink- och iometer-kontext kontrollerades mot officiell dokumentation/kod. `svlang skrivregler` utan fel; Hunspell-ordlistorna fick `linjekorsning`, `intrångsdetektering`, `uppspelningskö` med böjningar samt `Pterodactyl`, och regressionerna klarade båda diktionärerna. Ingen ny Hunspell-release gjordes denna dag. TMX validerar med 22 773 enheter (22 542 Lokalise-ID, 231 historiska). En ZHA-kalibreringstolkning är markerad för kontroll mot verklig enhet; inga referensmål återstår oklara. Se `2026-11-26-reviewed-core-33737-33856.md`, JSON-underlagen och `2026-11-26-retroactive-habitica-monthly-repeat.json`. Nästa position: **33 857**.

## Fortsatt radgranskning 2026-11-26 – position 33857–33976

46 aktiva nycklar och 74 källfrånvarande poster granskades. 15 ändringar sparades/lästes tillbaka, inklusive två tidigare rapporterade aktiva strängar; 31 nya aktiva mål lämnades oförändrade. Alla 15 referenser matchar live-målen. Se `2026-11-26-reviewed-core-33857-33976.md`. Nästa position: **33 977**.

## Fortsatt radgranskning 2026-11-26 – position 33977–34096

93 aktiva nycklar och 27 historiska poster granskades; 25 mål korrigerades och lästes tillbaka, 68 behölls. Alla 45 referenser granskades. Se `2026-11-26-reviewed-core-33977-34096.md`. Nästa position: **34 097**.

## Fortsatt radgranskning 2026-11-26 – position 34097–34216

102 aktiva nycklar och 18 historiska poster granskades; 29 mål ändrades och lästes tillbaka, 73 behölls. Alla 27 referenser matchar live-målen. Se `2026-11-26-reviewed-core-34097-34216.md`. Nästa position: **34 217**.

## Fortsatt radgranskning 2026-11-26 – position 34217–34336

110 aktiva nycklar och 10 historiska poster granskades; 22 aktiva mål ändrades. Ett delat NUT-mål och dess alias uppdaterades och lästes tillbaka. Alla 36 aliasreferenser matchar live-målen. Se `2026-11-26-reviewed-core-34217-34336.md`. Nästa position: **34 337**.

## Fortsatt radgranskning 2026-11-26 – position 34337–34456

96 aktiva nycklar och 24 historiska poster granskades; 19 slutliga ändringar sparades och lästes tillbaka, 77 nya aktiva mål verifierades oförändrade och en tidigare aktiv nyckel återgranskades. Alla 16 aliasreferenser matchar live-målen. Platshållare 96/96; inga pluraler. Miele-klassificeringarna Highlight-häll och vin/frys-kombination rättades med stöd i Mieles svenska produktterminologi. SyncThru-sensorernas kvarvarande procent kontrollerades i koden; befintliga nivånamn behölls. TMX validerar med 23 213 enheter. Se `2026-11-26-reviewed-core-34337-34456.md` och JSON-underlaget. Nästa position: **34 457**.

## Fortsatt radgranskning 2026-11-26 – position 34457–34576

98 aktiva nycklar och 22 historiska poster granskades; 41 slutliga ändringar sparades och lästes tillbaka. 57 aktiva texter verifierades oförändrade, varav fem tidigare aktiva rader återgranskades; en redan rapporterad sträng förbättrades. Alla 16 aliasreferenser kontrollerades: 14 följer live-målen och två Overkiz-väljare fick motiverade kontextuella overrides. Platshållare 98/98; inga pluralnycklar. `svlang` fann inga skrivregelfel. Hunspell-sv uppdaterades med `förinfusion` och böjningar; tester 19/19. Ingen ny release denna dag. TMX validerar med 23 307 enheter (23 076 Lokalise-ID, 231 äldre). Se `2026-11-26-reviewed-core-34457-34576.md` och JSON-underlaget. Nästa position: **34 577**.


## Fortsatt radgranskning 2026-11-26 – position 34577–34696

95 aktiva nycklar och 25 historiska poster granskades. 35 ändringar sparades i Lokalise och lästes tillbaka; 60 aktiva mål behölls efter radgranskning. 31 tidigare rapporterade nycklar återkontrollerades. Alla 38 aliasreferenser matchar live-målen. Platshållare 95/95; inga pluralnycklar. `svlang skrivregler` gav inga träffar; Hunspell flaggade `ntfy` och `pushaviseringar`, manuellt godkända i kontext. TMX valideras efter att samtliga 95 aktiva nycklar synkats med spårbara Lokalise-ID:n. Se `2026-11-26-reviewed-core-34577-34696.md` och JSON-underlagen. Nästa position: **34 697**.


## Fortsatt radgranskning 2026-11-26 – position 34697–34816

111 aktiva nycklar och 9 historiska poster granskades; 33 ändringar sparades och återlästes i Lokalise, 78 aktiva mål behölls. 12 rader hade tidigare rapporter. Alla åtta referensalias matchar; platshållare 111/111; inga pluralnycklar. `svlang skrivregler` utan fel. Tesla SentryMode `aware` är markerat som uppföljningsfall eftersom enumdokumentationen inte definierar den precisa etiketten. TMX validerar med 23508 enheter. Se batchrapporten och JSON-underlagen. Nästa position: **34 817**.


## Fortsatt radgranskning 2026-11-26 – position 34817–34936

119 aktiva nycklar och en historisk post granskades. 39 ändringar sparades och återlästes i Lokalise; 80 aktiva mål verifierades utan ändring, varav två hade tidigare rapporter. Alla platshållare stämmer; inga pluralnycklar. Miele-rättningar omfattar tydliga matnamns-/programfel, bland annat kålrabbi för German turnip, vitkål för green cabbage och hachee-köttgryta för Dutch hash. `svlang skrivregler` fann inga fel. TMX validerar med 23626 enheter. Se batchrapport och JSON-underlag. Nästa position: **34 937**.


## Fortsatt radgranskning 2026-11-26 – position 34937–35056

119 aktiva nycklar och en historisk källa-saknad post granskades; en aktiv sträng använder ett källalias. 27 ändringar sparades och återlästes; 92 aktiva mål verifierades utan ändring. Aliaset `normal` matchar sitt live-mål. Miele-etiketter för äggens storlek/kokgrad och några tidigare missvisande råvaru-/programnamn rättades. `svlang skrivregler` utan fel. TMX validerar med 23745 enheter. Se batchrapport/JSON. Nästa position: **35 057**.


## Retroaktiv korrigering 2026-11-26

Två tidigare Miele-nycklar med `Common sole` korrigerades från ”Rödtunga” till ”Sjötunga”. Båda ändringarna sparades/lästes tillbaka i Lokalise och uppdaterades i HA Core-TM, manifestet för 34817–34936 och dess rapport.


## Fortsatt radgranskning 2026-11-26 – position 35057–35176

Samtliga 120 rader matchar aktuell Core-källa. 44 ändringar sparades och återlästes; 76 mål behölls. Ingen tidigare rapporterad nyckel, ingen aliasreferens och inga pluralnycklar. Platshållare ej aktuellt i spannet. Potatisetiketter rättades från bokstavlig ”vaxartad” till fast sort, tillsammans med felaktiga fisknamn och böjningar. `svlang skrivregler` fann inga fel. TMX validerar med 23865 enheter. Se rapport och JSON-underlag. Nästa position: **35 177**.


## Fortsatt radgranskning 2026-11-26 – position 35177–35296

Alla 120 rader matchar aktiv Core-källa. 30 ändringar sparades och återlästes; 90 mål behölls. Rättningar omfattar nötköttets silverside/ytterlår, Mieles torknivå stryktorrt och robotdammsugarens målområde. `svlang skrivregler` utan fel. TMX validerar med 23985 enheter. Två specialprogram är markerade för kontroll mot exakt apparatpanel. Se rapport och JSON-underlag. Nästa position: **35 297**.


## Fortsatt radgranskning 2026-11-26 – position 35297–35416

110 aktiva Core-rader och 10 tidigare rapporterade historiska poster granskades. 18 ändringar sparades och återlästes i Lokalise; 92 aktiva mål behölls. Alla 21 referenser matchar live-målen; platshållare 110/110 och inga pluralformer. `svlang skrivregler` utan fel; Hunspell-flaggor och FOSS-termträffar bedömdes manuellt. TMX uppdaterades med alla 110 aktiva rader och valideras med 24095 segment. Se batchrapporten och JSON-underlaget. Nästa position: **35 417**.




## Fortsatt radgranskning 2026-11-26 – position 35417–35536

108 aktiva Core-nycklar granskades i spannet; 50 ändringar sparades/lästes tillbaka och 58 mål behölls. Tolv `advanced_settings`-poster är utgångna dubbletter; deras aktuella `other_settings`-motsvarigheter finns vid 58 572–58 586 och granskades separat (12 ändringar sparade/lästes tillbaka). De gamla posterna återställdes och togs bort ur aktiv TM. De två huvudspannsreferenserna och samtliga platshållare kontrollerades. TMX innehåller 24201 segment och backupen är identisk. Nästa position: **35 537**.

### Korrigering av tidigare rapport

Nyckelsnapshotten använder fältet `key`, inte `key_name`. Den tidigare statusen om saknade aktiva nycklar och blockerad nyckelnamnsändring var felaktig. De aktuella nycklarna finns och är nu granskade; endast de äldre, inaktuella Lokalise-posterna ligger kvar med sina ursprungliga värden.

## Fortsatt radgranskning 2026-11-26 – position 37097–37216

120 Lokalise-poster liveverifierades rad för rad; 19 textändringar sparades via API och lästes tillbaka, 90 aktiva nycklar behölls och 11 aktiva nycklar markerades med `source-path-follow-up`. Källkontrollen fann 73 direkta Core-källträffar och 28 aliasreferenser till 15 mål; samtliga engelska och svenska alias matchar sina live-mål. Elva poster saknar fortfarande motsvarande källnod i den valda Core-revisionens `strings.json` och är uttryckligen listade i rapporten för uppföljning. Platshållare matchar 120/120; inga pluralnycklar. `svlang skrivregler` utan fel. Hunspell-flaggor bedömdes manuellt; ingen ordboksändring. TMX-manifestet verifierades live mot 120 Lokalise-poster och TMX validerar med 25 690 enheter (25 459 Lokalise-ID, 231 legacy-source); backup byteidentisk. API:t avvisade endast ändring av granskningsflaggan (403); textändringarna sparades utan flagga. Se `2026-11-26-reviewed-core-37097-37216.md` och JSON-underlaget. Nästa position: **37 217**.

## Fortsatt radgranskning 2026-11-26 – position 37217–37336

120 poster granskades och liveverifierades; 8 rader i spannet rättades och 99 aktiva översättningar lämnades oförändrade. Ytterligare 10 aktuella OpenAI-strängar utanför spannet (5 målnycklar och 5 AI Task-alias) rättades retroaktivt; totalt 18 Lokalise-ändringar sparades/lästes tillbaka. Alla 71 referenser matchar sina mål efter att Alexa OTP-aliaset korrigerats. Platshållare 120/120 efter ändring; inga pluralnycklar. 13 nycklar saknar källa i aktuell Core-revision och finns listade som `source-path-follow-up`. Källkontrollen rättades för gemensamma strängar, flyttade OpenAI-nycklar och escapade radbrytningar i Lyric JSON. `svlang skrivregler` utan fel. TMX-manifestet verifierades live med 130 poster (120 i batchen samt 10 retroaktiva mål/alias); TMX validerar med 25 817 enheter (25 586 Lokalise-ID, 231 legacy-source), backup byteidentisk. Se `2026-11-26-reviewed-core-37217-37336.md`, batchens JSON och `2026-11-26-retroactive-openai-core-updates.json`. Nästa position: **37 337**.

## Fortsatt radgranskning 2026-11-26 – position 37337–37456

Alla 120 poster granskades och liveverifierades; 24 ändringar sparades/lästes tillbaka, 86 aktiva översättningar behölls och 10 aktiva rader markerades för källuppföljning. 75 direkta källtexter matchar och 32 källreferenser till 19 mål löstes; samtliga alias matchar efter ändring. Ytterligare två Assist Satellite-medie-ID-etiketter korrigerades retroaktivt; totalt 26 texter sparades. Platshållare 120/120; inga pluralnycklar. Hunspell-flaggor granskades manuellt; `svlang skrivregler` utan fel. TM-manifestet liveverifierades för 122 poster. TMX validerar med 25 926 enheter (25 695 Lokalise-ID, 231 legacy-source); backup byteidentisk. Se batchrapport, JSON och `2026-11-26-retroactive-assist-satellite-updates.json`. Nästa position: **37 457**.


## Batch 69: 37,457–37,576

120/120 granskade. 14 ändringar sparade och livekontrollerade. Källor: {'current-source-match': 72, 'source-absent': 23, 'reference-resolved': 25}; 25 referenser verifierade; platshållare 120/120; 23 äldre källsaknade nycklar att följa upp. Manifest/TMX tillagt.


## Batch 70: 37,577–37,696

120/120 granskade. 15 ändringar sparade och livekontrollerade. Källor: {'current-source-match': 76, 'reference-resolved': 23, 'source-absent': 21}; 23 referenser verifierade; platshållare 120/120; 21 äldre källsaknade nycklar att följa upp. Manifest/TMX tillagt.


## Batch 71: 37,697–37,816

120/120 granskade. 15 ändringar sparade och livekontrollerade. Källor: {'current-source-match': 77, 'reference-resolved': 30, 'source-absent': 13}; 30 referenser verifierade; platshållare 120/120; 13 äldre källsaknade nycklar att följa upp. Manifest/TMX tillagt.


## Batch 72: 37,817–37,936

120/120 granskade. 14 ändringar sparade och livekontrollerade. Källor: {'reference-resolved': 37, 'source-absent': 20, 'current-source-match': 63}; 37 referenser verifierade; platshållare 120/120; 20 äldre källsaknade nycklar att följa upp. Manifest/TMX tillagt.


## Batch 73: 37,937–38,056

120/120 granskade. 10 ändringar sparade och livekontrollerade. Källor: {'current-source-match': 67, 'source-absent': 16, 'reference-resolved': 37}; 37 referenser verifierade; platshållare 120/120; 16 äldre källsaknade nycklar att följa upp. Manifest/TMX tillagt.


## Batch 74: 38,057–38,176

120/120 granskade. 22 ändringar sparade och livekontrollerade. Källor: {'current-source-match': 80, 'source-absent': 9, 'reference-resolved': 31}; 31 referenser verifierade; platshållare 120/120; 9 äldre källsaknade nycklar att följa upp. Manifest/TMX tillagt.


## Batch 75: 38,177–38,296

120/120 rader granskade; 13 ändringar sparade och liveverifierade, 107 befintliga värden behållna. Källor: {'current-source-match': 72, 'source-absent': 15, 'reference-resolved': 33}; 33 referenser/29 mål verifierade; platshållare 120/120; 15 äldre/utgångna källnycklar markerade för uppföljning. TM-manifest sparat.


## Batch 76: 38,297–38,416

120/120 granskade; 27 rättade, sparade och återlästa; 93 värden behållna. Källstatus: {'current-source-match': 63, 'source-absent': 41, 'reference-resolved': 16}. Referenser: 16/16 alias till 14 mål. Platshållare 120/120. 41 källvägar behöver följas upp. TMX-manifest tillagt.


## Batch 77: 38,417–38,536

120/120 granskade; 26 ändringar sparade och liveåterlästa, 94 behållna. Källstatus: {'current-source-match': 65, 'source-absent': 15, 'reference-resolved': 40}. Referenser 40/40 till 32 mål verifierade efter synkronisering. Platshållare 120/120. 15 källvägar markeras för uppföljning. TMX-manifest tillagt.


## Batch 78: 38,537–38,656

120/120 granskade; 33 ändringar sparade/återlästa, 87 behållna. Källor: {'current-source-match': 89, 'reference-resolved': 22, 'source-absent': 9}; 22/22 alias till 16 mål matchar efter uppdatering. Platshållare 120/120. 9 utgångna källvägar att följa upp. TMX-manifest tillagt.


## Batch 79: 38,657–38,776

120/120 granskade; 74 rättade och sparade, 46 befintliga värden behållna. Källor: {'current-source-match': 18, 'reference-resolved': 25, 'source-absent': 77}. Referenser: 25/25 alias till 22 mål verifierade. Platshållare: 120/120. 77 källvägar följs upp, främst äldre Alexa-ljudnycklar som saknas i integrationens aktuella `strings.json`. TMX-manifest tillagt.


## Batch 80: 38,777–38,896

120/120 granskade; 93 ändringar sparade och återlästa, 27 verifierade och behållna. HA Core-snapshoten 2026-11-24 matchar alla 120 engelska texter och tidigare måltexter; aktuellt Core-träd saknar nycklarna. Referenser 0; platshållare 120/120; osäkra fall 6. Hunspell-ordlistorna och regressionstesterna uppdaterades för fem belagda ordformer; 19 tester och språkpolicykontroll passerade. TMX-manifest tillagt.

## Batch 81: 38,897–39,016

120/120 granskade; 71 ändringar sparade/återlästa, 49 verifierade och behållna. HA Core-snapshot 2026-11-24 matchar alla 120 engelska strängar; aktuell källrevision saknar nycklarna. Referenser 0; platshållare 120/120; osäkra fall 14. TMX-manifest tillagt.


## Batch 82: 39,017–39,136

120/120 granskade; 49 ändringar sparade och återlästa, 71 verifierade och behållna. Snapshot 2026-11-24 matchar alla 120 engelska källtexter och 120 tidigare svenska måltexter. Aktuell källrevision saknar posterna. Referenser 0; platshållare 120/120; osäkerhetsuppföljningar 14. Nästa indexposition: **39,137**.


## Batch 83: 39,137–39,256

120/120 granskade; 40 ändringar sparade och återlästa, 80 texter behållna. 63 engelska strängar matchar aktuell Core-källa, 49 äldre Alexa-ljudposter matchar snapshot 2026-11-24. Åtta referenser (sju unika mål) verifierade. Platshållare 120/120, inga pluraler. Osäkra ljudetiketter 14. Nästa indexposition: **39,257**.


## Batch 84: 39,257–39,376

120/120 granskade; 69 ändringar sparade och återlästa, 51 texter verifierade och behållna. 99 källmatchningar och 21/21 referenser verifierade. Fem gemensamma fan-preset-mål rättades retroaktivt för att synka klimat-alias. Platshållare 120/120, inga pluraler. Nästa indexposition: **39,377**.


## Batch 84: 39,257–39,376

120/120 granskade; 69 ändringar sparade och återlästa, 51 texter verifierade och behållna. 99 källmatchningar och 21/21 referenser verifierade. Fem gemensamma fan-preset-mål rättades retroaktivt för att synka klimat-alias. Platshållare 120/120, inga pluraler. Nästa indexposition: **39,377**.


## Batch 85: 39,377–39,496

120/120 granskade; 15 ändringar sparade och återlästa, 105 texter behållna. 48 aktuella källmatchningar och 12 arkivmatchningar. 60/60 referenser (35 unika mål) verifierade. Platshållare 120/120, inga pluraler. Nästa indexposition: **39,497**.


## Batch 86: 39,497–39,616

120/120 poster radgranskade; 17 ändringar sparade och återlästa, 103 texter verifierade och behållna. 65 direkta källmatchningar och 32 referensnycklar till 26 unika mål verifierades live. 23 äldre poster matchar exakt HA Core-snapshoten från 2026-11-24 och har uteslutits från aktuell TM. Platshållare 120/120; inga pluraler. TM-manifestet med 97 aktiva poster API-verifierades och TMX validerar med 27 924 enheter. Nästa position: **39 617**.


## Batch 87: 39,617–39,736

120/120 poster radgranskade; nio ändringar sparade slutligt och återlästa, 111 värden verifierade och behållna. 40 direkta källmatchningar och 52 referensnycklar till 50 unika mål kontrollerades; alla alias matchar. 28 äldre poster matchar exakt snapshoten 2026-11-24 och uteslöts från aktuell TM. Platshållare 120/120; inga pluraler. 92 aktiva TM-poster liveverifierade; TMX innehåller nu 28 009 enheter. Hunspell falsklarm för `Homee`/`homee-enheten` rättat; 19 tester passerade. Osäkert: Mieles etikett “Rinse salt” och emonCMS-källans “32 bits API key”. Nästa position: **39 737**.


## Batch 88: 39,737–39,856

120/120 rader radgranskade; 11 direkta texter och 19 Husqvarna-alias sparades och återlästes. Ytterligare 19 tidigare granskade Husqvarna-mål korrigerades retroaktivt och deras händelsealias synkades; totalt 49 Lokalise-ändringar. 90 värden verifierades och behölls. 55 direkta källmatchningar, 63/63 referenser till 59 mål verifierade. Två äldre poster snapshotmatchade och uteslöts från aktuell TM. Platshållare 120/120; inga pluraler. 118 aktuella manifestposter och 19 retroaktiva mål API-verifierade; TMX validerar med 28 146 enheter. `svlang` falsklarm för PPPoE rättat; alla 114 verktygstester passerade. Osäkra Husqvarna-förkortningar: `curr`, `dir`, `drive`. Nästa position: **39 857**.


### Senaste batch: 39 857–39 976

120/120 positioner radgranskades; 117 poster matchar aktuell Core-källa (23 direkta och 94 referenser), tre poster saknar aktuell källväg och matchar exakt 2026-11-24-snapshoten. 35 ändringar i intervallet sparades och lästes tillbaka; 82 aktiva texter verifierades oförändrade. Samtliga 94 referenser matchar live efter synkning. Dessutom rättades 27 delade Husqvarna-mål retroaktivt och lästes tillbaka. Lokalise verifierade 144 TM-manifestposter (117 aktuella + 27 retroaktiva). Kanonisk TMX validerar med 28 288 enheter. `svlang` fann inga skrivregelfel; Hunspell-sv fick verifierade Automower-termer och produktnamn, 20/20 tester passerade. Nästa position: **39 977**; 37 620 aktiva poster återstår efter markören. Rapport och komplett radräkning: `2026-11-26-reviewed-core-39857-39976.md`. Granskningen fortsätter.


### Terminologikorrigering: Husqvarna GeoFence

Efter kontroll av Husqvarnas svenska dokumentation korrigerades fyra tidigare sparade händelse-/sensortexter: två feltexter för GeoFence och två för området utanför GeoFence. Textändringarna återlästes från Lokalise och skrevs retroaktivt över i den kanoniska HA Core-TM. Se `2026-11-26-husqvarna-geofence-terminology-correction.md`. swedish-foss-terminology har nu två kontextbundna Husqvarna-termer, och Hunspell-sv känner igen egennamnet GeoFence. Ingen ny verktygsrelease gjordes.


### Senaste batch: 39 977–40 096

119 aktuella nycklar (67 direkta källmatchningar och 52 referenser) samt en äldre nyckel granskades rad för rad. 33 slutliga textändringar sparades och återlästes; 86 aktiva mål verifierades utan slutlig textändring. Två förkonditioneringsetiketter återställdes till den tydligare ursprungliga formuleringen efter termkontroll. Alla 52 referenser matchar sina 32 mål live. Den historiska raden matchar exakt exporten 2026-11-24 och uteslöts ur TM. Alla 119 manifestposter API-verifierades; TMX validerar med 28 404 enheter. svlang 0 skrivregelfel; Hunspell-sv 20/20 tester; swedish-foss-terminology 20/20 tester. Teslas svenska dokumentation bekräftar ”förkonditionering”; termen lades till projektordlistan. Nästa position: **40 097**; 37 501 aktiva poster återstår efter markören. Rapport: `2026-11-26-reviewed-core-39977-40096.md`.

Terminologiverifiering av Husqvarna GeoFence ledde till en separat retroaktiv korrigering av fyra tidigare texter; Lokalise, TMX och verktygsordlistorna har synkats. Se `2026-11-26-husqvarna-geofence-terminology-correction.md`.


### Senaste batch: 40 097–40 216

113 aktuella nycklar (81 direkta och 32 referenser) samt sju källfrånvarande äldre poster granskades rad för rad. De sju äldre raderna matchar exakt 2026-11-24-snapshoten och uteslöts ur aktuell TM. 34 slutliga ändringar i intervallet sparades och återlästes; 79 aktiva texter verifierades utan slutlig ändring. Alla 32 referenser matchar live efter synkning. Ett tidigare oansenligt 1-Wire-alias (`Sensed {id}`) rättades retroaktivt till `Ingångskanal {id}` efter kontroll av dess fullständiga nyckel och Home Assistants beskrivning av insignalskanalen. Totalt 114 TM-manifestposter (113 aktuella + 1 retroaktiv) verifierades mot Lokalise. Kanonisk TMX validerar med 28 517 enheter och spegelkopian är byteidentisk. `svlang`: inga skrivregelfel; Hunspell-sv 20/20 tester; swedish-foss-terminology 20/20 tester. Termbanken fick nio HA-termer, bland annat kontextbundna Fyta-gränsvärden, RMS-mätvärden och 1-Wire-kanaler. Nästa position: **40 217**; 37 388 aktiva poster återstår efter markören. Rapport: `2026-11-26-reviewed-core-40097-40216.md`.


## Batch 92: 40 217–40 336

120 positioner granskade: 112 aktiva nycklar och 8 äldre poster som matchar exakt 2026-11-24-snapshoten. 18 ändringar sparade/återlästa; 94 aktiva mål verifierade. Alla 9 referenser till 8 mål matchar. Aktuellt TM-manifest: 112 aktiva poster; TMX validerad med 28 629 enheter.

## Batch 93: 40 337–40 456

120 positioner granskade: 84 aktiva nycklar och 36 snapshotmatchade äldre poster. 22 ändringar sparade/återlästa; 62 aktiva mål verifierade. Alla 25 referenser till 21 mål matchar.

## Batch 94: 40 457–40 576

120 positioner granskade: 108 aktiva nycklar och 12 snapshotmatchade poster. 19 ändringar sparade/återlästa; 89 aktiva mål verifierade. Alla 58 referenser till 45 mål matchar. TMX validerad med 28 815 enheter före nästa batch.

## Batch 95: 40 577–40 696

120 positioner granskade: 107 aktiva (36 direkta källmatchningar, 71 referenser) och 13 poster som matchar exakt 2026-11-24-snapshoten. 50 aktiva ändringar sparade/återlästa; 57 aktiva mål verifierade oförändrade. Alla 71 referenser till 32 mål matchar live. 13 snapshotposter exkluderade från aktuell TM. Därtill 9 retroaktiva delade Bayesian-mål/alias rättade och API-verifierade; totalt 59 sparade ändringar. 107 aktuella och 9 retroaktiva manifestposter synkade till TM; kanonisk TMX har 28 897 enheter (28 666 Lokalise-ID:n + 231 historiska poster), spegeln är identisk. `svlang`: inga skrivregelfel; termbank 20/20 tester; TMX-validator 8/8 tester och 0 valideringsfel. Nästa position: **40 697**; **36 844 aktiva positioner återstår**. Granskningen fortsätter.


## Batch 96: 40 697–40 816

120 positioner radgranskade: 102 aktuella Core-poster (88 direkta källmatchningar, 14 referenser) och 18 äldre snapshotmatchade poster. 47 slutliga ändringar inom intervallet sparades och lästes tillbaka; 55 aktiva texter verifierades utan ändring. Två äldre Bayesian-alternativ uppdaterades retroaktivt. Ett PoolDose-referenstarget utanför intervallet korrigerades och lästes tillbaka. Alla 14 aliasreferenser till 12 mål matchar live. Platshållare 120/120; inga pluraler. 104 aktiva/uppföljande manifestposter synkades till TMX; validerad med 28 994 enheter, spegeln är byteidentisk. Nästa position: **40 817**; 36 724 aktiva positioner återstår. Rapport: `2026-11-26-reviewed-core-40697-40816.md` och JSON-underlagen.


## Batch 97: 40 817–40 936

120 rader granskade: 110 aktuella (88 direkta källmatchningar och 22 referenser) samt 10 äldre poster som matchar exakt 2026-11-24-exporten. 34 slutliga ändringar sparades och återlästes; 76 aktiva mål verifierades utan slutlig ändring. MQTT-larmkoder och payload-fält rättades till konsekvent svenska; även Habitica-, Aladdin Connect-, Husqvarna-, Alexa- och AI Task-strängar förbättrades. Alla 22 referenser till 19 mål matchar live. Platshållare 120/120; inga pluraler. 110 aktuella poster uppdaterade i TMX, som validerar med 29 098 enheter; backupkopian är byteidentisk. `svlang`: inga skrivregelfel. Hunspell-ordlistan fick 20 granskade HA-termer med regressionsexempel. Nästa position: **40 937**; 36 604 aktiva positioner återstår. Rapport: `2026-11-26-reviewed-core-40817-40936.md` och JSON-underlagen.


## Batch 98: 40 937–41 056

120 positioner granskade: 118 aktuella Core-poster (97 direkta källmatchningar, 21 referenser) och två äldre poster som matchar exakt 2026-11-24-exporten. 35 aktiva texter korrigerades och återlästes; 83 aktiva mål verifierades utan ändring. En snapshotmatchad äldre MQTT-titel uppdaterades retroaktivt. Alla 21 referenser till 15 mål matchar live. Platshållare 120/120; inga pluraler. 118 aktuella och en separat source-path-follow-up-post uppdaterades i TM. TMX validerar med 29 215 enheter; backupkopian är identisk. ToGrill-källan visade att Taste gäller stekgrad; ”Mark A/B/C” är dokumenterade som osäkra etiketter eftersom källan inte förklarar dem. Nästa position: **41 057**; 36 484 aktiva positioner återstår. Rapport: `2026-11-26-reviewed-core-40937-41056.md` och JSON-underlagen.


### Senaste batch: 41 057–41 176

120 köpositioner radgranskade: 116 aktuella Core-poster (38 direkta källmatchningar och 78 referensnycklar), samt fyra äldre OTBR-poster som matchar exakt den arkiverade exporten 2026-11-24. 89 ändringar i intervallet och 38 retroaktiva mål-/aliasändringar sparades i Lokalise och lästes tillbaka; totalt 127 ändringar bland 157 unika Lokalise-poster. 26 ytterligare förslag verifierades oförändrade. Alla 78 referenskanter kontrollerade; platshållare 120/120, inga pluraler. `svlang skrivregler` fann inga fel. Aktuell Core-TMX innehåller 153 poster från batchens manifest och validerar med 29 353 enheter; spegeln är byteidentisk. Nästa position: **41 177**; 36 368 aktiva positioner återstår. Se `2026-11-26-reviewed-core-41057-41176.md` med JSON-underlagen.


### Senaste batch: 41 177–41 296

120 köpositioner radgranskade: 103 aktuella Core-poster (73 direkta källmatchningar och 30 referensnycklar), samt 17 äldre poster som matchar exakt arkiverad export 2026-11-24. 36 textändringar sparades i Lokalise och lästes tillbaka; 75 poster/targets verifierades oförändrade. Alla 30 referenskanter till 28 mål matchar efter synkning. Platshållare 120/120; inga pluralnycklar. `svlang skrivregler` fann inga fel. `hunspell-sv` fick rekommenderad pluralform `emojier` och sammansättningen `emojikortkoder` med regressioner; 19/19 verktygstester passerade. Kanonisk TMX innehåller 29 449 enheter och spegeln är byteidentisk. Ingen ny verktygsrelease gjordes eftersom en redan publicerats samma dag. Nästa position: **41 297**; 36 265 aktiva positioner återstår. Se `2026-11-26-reviewed-core-41177-41296.md` med JSON-underlagen.


### Senaste batch: 41 297–41 416

120 positioner radgranskade: 104 aktiva Core-poster och 16 äldre poster som matchar arkiverad export. 44 ändringar sparades i Lokalise och lästes tillbaka; 60 aktiva mål verifierades oförändrade. Alla 39 referenskanter matchar efter alias-synkning. Platshållare 104/104; inga pluralnycklar. `svlang skrivregler` fann inga fel. TMX validerar med 29 544 enheter (29 313 Lokalise-ID, 231 historiska), spegeln är byteidentisk. Osäker uppföljning: kontrollera IMEON-källstatusen `Grid unsynchronized but used` mot protokoll/enhetsvisning. Nästa position: **41 417**; 36 161 aktiva positioner återstår. Se `2026-11-26-reviewed-core-41297-41416.md` och JSON-underlagen.


### Senaste batch: 41 417–41 536

120 positioner radgranskade: 101 aktiva Core-poster (71 direkta källmatchningar och 30 referensnycklar) samt 19 äldre poster som matchar exakt Lokalise-snapshoten 2026-11-24. 29 aktiva ändringar sparades och återlästes; 72 texter verifierades oförändrade. Alla 30 referenser matchar efter synkning av alias, inklusive ett alias vars mål ändrades i samma batch. Platshållare 101/101; inga pluralnycklar. `svlang skrivregler` utan fel; hunspellgranskning krävde ingen ordboksändring. TMX validerar med 29 637 enheter (29 406 Lokalise-ID, 231 historiska) och spegeln är byteidentisk. Nästa position: **41 537**; 36 060 aktiva positioner återstår. Se `2026-11-26-reviewed-core-41417-41536.md` och JSON-underlagen.


### Senaste batch: 41 537–41 656

120 positioner granskade: 83 aktuella Core-nycklar (52 direkta källmatchningar och 31 referensnycklar) samt 37 poster utan aktuell Core-källväg. 36 historiska poster matchar arkiverad snapshot; en tidigare ändrad Shelly-text är redan dokumenterad i batch 35 417–35 536 och finns i TMX. 43 aktiva ändringar sparades och lästes tillbaka; 40 aktiva mål verifierades oförändrade. Alla 31 referenser matchar. Platshållare 83/83; inga pluralnycklar. `svlang` utan skrivregelfel. `swedish-foss-terminology` fick `VRM site` → `VRM-anläggning`; exportvalideringen passerade. TMX validerar med 29 714 enheter (29 483 Lokalise-ID, 231 historiska), spegeln är identisk. Nästa position **41 657**; 35 977 aktiva positioner återstår. Se `2026-11-26-reviewed-core-41537-41656.md` och JSON-underlagen.


### Senaste batch: 41 657–41 776

120 positioner granskade: 113 aktiva Core-nycklar (32 direkta strängar, 81 referensnycklar) samt 7 äldre poster som matchar arkiverad snapshot. 35 ändringar inom intervallet och ett ZHA-alias från position 41 656 sparades i Lokalise och lästes tillbaka; 78 aktiva mål verifierades oförändrade. Alla 81 referenser matchar. Platshållare 113/113; inga pluralnycklar. HA:s officiella namn Zigbee Home Automation behålls på engelska och dokumenteras i termbanken. `svlang` utan skrivregelfel. TMX validerar med 29 821 enheter (29 590 Lokalise-ID, 231 historiska) och backupen är byteidentisk. Nästa position: **41 777**; 35 864 aktiva positioner återstår. Se `2026-11-26-reviewed-core-41657-41776.md` och JSON-underlagen.


### Senaste batch: 41 777–41 896

120 positioner radgranskade: 115 aktuella Core-poster (82 direkta källmatchningar, 33 referensnycklar) och 5 äldre poster som matchar exakt arkiverad snapshot. 75 ändringar sparades och lästes tillbaka; 40 aktiva mål verifierades oförändrade. Alla 33 referenser matchar efter synkning. Platshållare 115/115; inga pluralnycklar. `svlang` utan skrivregelfel; inga verktygsändringar krävdes. Kanonisk TMX validerar med 29 915 enheter (29 684 Lokalise-ID, 231 historiska), spegeln är byteidentisk. Nästa position: **41 897**; 35 749 aktiva positioner återstår. Se `2026-11-26-reviewed-core-41777-41896.md` och JSON-underlagen.


### Senaste batch: 41 897–42 016

120 köpositioner radgranskade: 103 aktiva Core-nycklar (72 direkta källmatchningar och 31 referensnycklar) samt 17 historiska nycklar utan aktiv källa. Samtliga 13 föreslagna korrigeringar verifierades i en färsk Lokalise API readback och skrevs till slutligt granskad text; 90 aktiva mål bedömdes oförändrade. Alla 31 aliasreferenser matchar källmål. Platshållare kontrollerades, inga pluralnycklar. `svlang skrivregler --enable-interpunktion` utan träffar; Hunspell-flaggor bedömdes manuellt, inga verktygsändringar motiverades. TMX validerar med 29 998 poster (29 767 Lokalise-ID, 231 historiska); backupen är byteidentisk. Osäkra uppföljningar: SmartThings Samsung-lägesnamn och benämningen `fingerprint controller` för ekey bionyx. Se `2026-11-26-reviewed-core-41897-42016.md` och JSON-underlagen. Nästa position: **42 017**; 35 646 aktiva positioner återstår.


### Senaste batch: 42 017–42 136

120 köpositioner granskade: 102 aktiva Core-nycklar (72 direkta och 30 referenser) samt 18 historiska/källfrånvarande poster. 39 ändringar sparades och lästes tillbaka i Lokalise; ett delat AIROS-lösenordsmål uppdaterades och alias synkades. Alla referenser kontrollerades; två Reolink cykeldetektoralias fick kontextuella statusvärden i stället för gasdetektorns generiska ”Klar/Detekterad”. Platshållare 102/102, inga pluraler. `svlang skrivregler --enable-interpunktion` utan träffar; hunspell-granskning krävde ingen ordboksändring. TMX validerar med 30 095 poster (29 864 Lokalise-ID, 231 historiska). Osäker uppföljning: kontrollera pickup-benämning och Reolinks cykelalias mot produktens UI. Se `2026-11-26-reviewed-core-42017-42136.md` och JSON-underlagen. Nästa position: **42 137**; 35 544 aktiva positioner återstår.

### Senaste batch: 42 137–42 256

120 köpositioner granskades: 112 aktuella Core-nycklar (82 direkta källmatchningar och 30 referenser) samt åtta historiska/källfrånvarande poster. 35 texter ändrades i batchen och ytterligare ett Lunatone-referenstarget rättades; samtliga 36 poster sparades och API-lästes tillbaka. 77 aktiva mål verifierades oförändrade. Alla 30 referenser matchar efter synkning. Platshållare kontrollerades för samtliga aktiva poster; inga pluralnycklar. `svlang skrivregler --enable-interpunktion` utan fel. Hunspell-träffar bedömdes manuellt; ingen entydigt verifierad ordlistebrist motiverade verktygsändring. TMX validerar med 30 195 enheter (29 964 Lokalise-ID och 231 historiska), och translations-spegeln är byteidentisk. Uppföljning: kontrollera Vaillant-termen ”hydraulisk separatortemperatur” och produkttermen ”vindavkylningsindex”. Nästa position: **42 257**; 35 432 aktiva positioner återstår. Rapport och fullständiga radunderlag: `2026-11-26-reviewed-core-42137-42256.md` med JSON-filer.


### Senaste batch: 42 257–42 376

120 köpositioner granskades: 100 aktuella Core-nycklar (52 direkta källmatchningar och 48 referenser) samt 20 källfrånvarande poster, alla verifierade mot 2026-11-24-snapshoten. 29 ändringar sparades och lästes tillbaka i Lokalise: 28 ändringar i intervallet och en ytterligare Comelit-referens. 71 aktiva poster verifierades utan ändring. Alla 48 referenser matchar live efter synkning. Platshållare 100/100; inga pluralnycklar. `svlang skrivregler --enable-interpunktion` utan träffar; Hunspell-träffar granskades, ingen tydligt belagd verktygsändring behövdes. TMX validerar med 30 288 enheter (30 057 Lokalise-ID, 231 historiska), spegeln är byteidentisk. Uppföljning: verifiera Satel Integra-termen ”Partition” och SmartThings-luftflödeslägen mot produktmodeller. Nästa position: **42 377**; 35 332 aktiva positioner återstår. Rapport och radunderlag: `2026-11-26-reviewed-core-42257-42376.md` med JSON-filer.


### Senaste batch: 42 377–42 496

120 köpositioner granskades: 98 aktuella Core-nycklar (68 direkta källmatchningar och 30 referenser) samt 22 äldre poster. Tjugo äldre texter matchar exakt 2026-11-24-snapshoten; två tidigare dokumenterade Actron Air-objekt är tom metadata utan text. 48 ändringar sparades och lästes tillbaka (45 i intervallet och tre referensalias). 50 aktiva mål verifierades oförändrade. Alla 30 referenser matchar live efter synkning. Platshållare 98/98, inga pluralnycklar. Growatt-sensorernas effekt- och energienheter kontrollerades mot HA-källkod. `svlang` utan skrivregelfel; Hunspell-träffar verifierades som produkt-/kodnamn eller korrekta former. TMX validerar med 30 385 enheter (30 154 Lokalise-ID, 231 historiska), backup byteidentisk. Nästa position **42 497**; 35 234 aktiva positioner återstår. Se `2026-11-26-reviewed-core-42377-42496.md` och JSON-underlagen.


### Senaste batch: 42 497–42 616

120 köpositioner granskades: 113 aktuella Core-nycklar (85 direkta källmatchningar och 28 referenser) samt sju historiska poster som matchar snapshoten. 55 ändringar sparades och API-lästes tillbaka: 47 ändringar i intervallet, sex delade alias och två OpenRGB-effektnamn där tidigare svenska ordval var vilseledande. 58 aktiva mål verifierades oförändrade. Alla 28 referenser matchar live. Platshållare 113/113; inga pluralnycklar. `svlang` utan skrivregelfel; Hunspell-träffar granskades mot sammanhang och presetnamn. TMX validerar med 30 603 poster (30 372 Lokalise-ID, 231 historiska), spegeln är byteidentisk. Uppföljning: `Stack` är fortsatt ett oklart hårdvarupresetnamn. Nästa position: **42 617**; 35 121 aktiva poster återstår. Se `2026-11-26-reviewed-core-42497-42616.md` och JSON-underlagen.


### Senaste batch: 42 617–42 736

120 köpositioner granskades: 114 aktuella Core-nycklar (78 direkta och 36 referenser) samt sex historiska poster som matchar snapshoten. 31 ändringar sparades och återlästes; 83 aktiva mål verifierades oförändrade. Alla 36 referenser matchar live efter synkning. Platshållare 114/114; inga pluralnycklar. `svlang` flaggade endast mellanslaget i kodoperatorn `!=` i den oförändrade Nightscout-konfigurationen; uttrycket är korrekt kod och bevarades. Hunspell-träffar granskades manuellt, ingen verktygsändring motiverades. TMX validerar med 30 598 poster (30 367 Lokalise-ID, 231 historiska), backup byteidentisk. Nästa position **42 737**; 35 007 aktiva poster återstår. Se `2026-11-26-reviewed-core-42617-42736.md` och JSON-underlagen.


### Senaste batch: 42 737–42 856

120 köpositioner granskades: 114 aktuella Core-nycklar (78 direkta och 36 referenser) samt sex historiska snapshotmatchade poster. 31 ändringar sparades och lästes tillbaka; 83 aktiva texter verifierades oförändrade. Alla 36 referenser matchar live. Platshållare 114/114; inga pluralnycklar. `svlang` utan skrivregelfel. Hunspell hittade en giltig term, `extruder`, som saknades; RISE belägger svensk teknisk användning. Termen och dess former/sammansättning lades till i båda ordböckerna med regressioner; 19 tester och språkpolicykontrollen passerade. Ingen ny Hunspell-release skapades eftersom dagens release redan gjorts. TMX validerar med 30 713 poster (30 482 Lokalise-ID, 231 historiska), spegel byteidentisk. Nästa position **42 857**; 34 893 aktiva poster återstår. Se `2026-11-26-reviewed-core-42737-42856.md` och JSON-underlagen.


### Senaste batch: 42 857–42 976

120 köpositioner granskades: 108 aktuella Core-nycklar (102 direkta och sex referenser) samt 12 historiska poster som matchar 2026-11-24-snapshoten. 35 ändringar sparades och lästes tillbaka; 73 aktuella texter verifierades oförändrade. Alla sex referenser matchar. Platshållare 108/108; inga pluralnycklar. `svlang` utan skrivregelfel; Hunspell-träffar granskades manuellt som produkt- eller tekniktermer. TMX validerar med 30 819 poster (30 588 Lokalise-ID, 231 historiska), spegel byteidentisk. Uppföljning: kontrollera termen `HVAC-gateway` mot svensk KNX-terminologi. Nästa position: **42 977**; 34 785 aktiva poster återstår. Se `2026-11-26-reviewed-core-42857-42976.md` och JSON-underlagen.


### Senaste batch: 42 977–43 096

120 köpositioner granskades: 116 aktuella Core-nycklar (100 direkta och 16 referenser) samt fyra historiska poster som matchar 2026-11-24-snapshoten. 50 ändringar sparades i Lokalise och lästes tillbaka; 66 aktuella texter verifierades oförändrade. Alla 16 referenser matchar. Platshållare 116/116; inga pluralnycklar. `svlang skrivregler --enable-interpunktion` utan fel. Hunspell-träffarna granskades; `torrentfil` stöds av termbanken och inga ordboksändringar krävdes. Kanonisk TMX validerar med 30 933 poster (30 702 Lokalise-ID och 231 historiska); spegeln är byteidentisk. Nästa position **43 097**; 34 669 aktiva poster återstår. Se `2026-11-26-reviewed-core-42977-43096.md` och JSON-underlagen.


### Senaste batch: 43 097–43 216

120 köpositioner granskades: 108 aktuella Core-nycklar (89 direkta och 19 referenser) samt 12 äldre poster, samtliga matchade mot den tidigare rapporten `2026-11-25-full-core-missing-audit.json`. 36 aktiva texter ändrades inom intervallet och sparades/lästes tillbaka; 53 direkta texter verifierades oförändrade. Ett delat Portainer-URL-mål uppdaterades retroaktivt och aliaset matchar. Alla 19 referenser matchar efter uppdatering av sex delade mål. Platshållare 108/108, inga pluraler. `svlang skrivregler --enable-interpunktion` utan fel. TMX validerar med 31 034 enheter (30 803 Lokalise-ID, 231 historiska), spegeln byteidentisk. Uppföljning: bekräfta betydelsen för Tuya `cover_off` och utsöndringssensorerna mot berörda enhetsmodeller. Nästa position **43 217**; 34 561 aktiva poster återstår. Se `2026-11-26-reviewed-core-43097-43216.md` och JSON-underlagen.


### Senaste batch: 43 217–43 336

120 köpositioner granskades: 112 aktuella Core-nycklar (84 direkta och 28 referenser) samt åtta äldre poster som alla matchade den tidigare missing-audit-rapporten före granskningen. 26 aktuella direkttexter ändrades och API-lästes tillbaka; 58 verifierades oförändrade. Tolv referensmål och tolv ZHA-alias uppdaterades och lästes live. En äldre ViCare-översättning korrigerades också på både aktiverings- och avaktiveringsknappen. Den historiska SMHI-nyckeln `fwi` harmoniserades med den aktiva brandriskindex-sensorn och har noterad saknad källväg. Sammanlagt ändrade mål bland aktiva poster: 39/112; 73 oförändrade. Platshållare 112/112; inga pluraler. `svlang` utan skrivregelfel. SMHI-termer lades till i Home Assistant-glossariet; samtliga exporter validerar. TMX validerar med 31 144 poster (30 913 Lokalise-ID, 231 historiska), spegeln identisk. Nästa position **43 337**; 34 449 aktiva poster återstår. Se `2026-11-26-reviewed-core-43217-43336.md` och JSON-underlagen.


### Senaste batch: 43 337–43 456

120 köpositioner granskades: 109 aktuella Core-nycklar (105 direkta och fyra referenser) samt 11 äldre poster som matchar tidigare missing-audit och uteslöts ur Core-TM. 25 ändringar sparades och API-lästes tillbaka; 80 direkta mål och fyra referenser verifierades oförändrade. Ett delat Shelly-mått (`objects`) harmoniserades retroaktivt till ”objekt” och dess alias matchar. Platshållare 109/109; inga pluralnycklar. `svlang skrivregler --enable-interpunktion` utan fel. Hunspell-träffar bedömdes som varumärken, identifierare eller platshållare. TMX validerar med 31 251 poster (31 020 Lokalise-ID, 231 historiska), spegel byteidentisk. Uppföljning: bekräfta om Shelly Cury `vial` ska vara ”flaska” mot tillbehörets svenska benämning. Nästa position **43 457**; 34 340 aktiva poster återstår. Se `2026-11-26-reviewed-core-43337-43456.md` och JSON-underlagen.


### Senaste batch: 43 457–43 576

120 positioner radgranskades: 98 aktuella Core-nycklar (64 direkta och 34 referenser) samt 22 äldre poster som alla matchar 2026-11-25-audit och uteslöts ur aktuell Core-TM. 22 direkta ändringar sparades och API-lästes tillbaka. Sex referensalias inom intervallet synkades; det delade OAuth2-målet samt Home Assistant- och Geocaching-alias verifierades också. Alla 34 Core-referenser matchar efteråt. Platshållare 98/98; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar bedömda manuellt. TMX validerar med 31 343 enheter (31 112 Lokalise-ID och 231 äldre), spegel byteidentisk. Kvar att kontrollera: produktbetydelsen för Plugwise avluftningslägen och Tuya-fördröjningstiden. Nästa position **44 177**; 33 364 aktiva poster återstår. Se `2026-11-26-reviewed-core-43457-43576.md` och JSON-underlagen.


### Senaste batch: 43 577–43 696

120 positioner radgranskades: 102 aktuella Core-nycklar (76 direkta och 26 referenser) samt 18 äldre/källfrånvarande poster. Alla 18 jämfördes med auditrapporten; äldre OAuth2-texter harmoniserades retroaktivt och övriga historikposter följdes upp. 26 aktiva direkttexter sparades/lästes tillbaka, tillsammans med fem äldre OAuth2-nycklar. Alla 26 referenser matchar live; en Google Weather-referens måltext uppdaterades automatiskt av Lokalise och verifierades. Platshållare 102/102; inga pluralnycklar. `svlang` utan skrivregelfel; Hunspell-träffar manuellt granskade. TMX validerar med 31 445 poster (31 214 Lokalise-ID, 231 äldre); spegeln byteidentisk. Nästa position **44 177**; 33 364 aktiva poster återstår. Se `2026-11-26-reviewed-core-43577-43696.md` och JSON-underlagen.


### Senaste batch: 43 577–43 696

120 positioner radgranskades: 102 aktuella Core-nycklar (76 direkta och 26 referenser) samt 18 historiska/källfrånvarande nycklar. Historiken jämfördes med 2026-11-25-auditrapporten; fem OAuth2-texter harmoniserades retroaktivt. 26 ändringar av aktuella strängar sparades och API-lästes tillbaka, tillsammans med fem historiska ändringar. Alla 26 referenser matchar. Platshållare 102/102; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar bedömdes manuellt. TMX validerar med 31 448 enheter (31 217 Lokalise-ID, 231 äldre), spegel byteidentisk. Nästa position **44 177**; 33 364 aktiva poster återstår. Se `2026-11-26-reviewed-core-43577-43696.md` och JSON-underlagen.


### Senaste batch: 43 697–43 816

120 positioner granskades: 114 aktuella Core-nycklar (111 direkta och tre referenser) samt sex äldre nycklar som matchar tidigare audit. 44 direkta ändringar sparades/lästes tillbaka, och ett Victron BLE-referensalias synkades; samtliga tre referenser matchar. Platshållare 114/114; inga pluraler. `svlang` utan skrivregelfel, Hunspell-flaggor manuellt bedömda. TMX validerar med 31 552 enheter (31 321 Lokalise-ID, 231 historiska); spegel byteidentisk. Uppföljningar: bekräfta `Tester fail` mot Victron-protokolldokumentation och Shelly `Mute` mot enhets-UI. Nästa position **44 177**; 33 364 aktiva poster återstår. Se `2026-11-26-reviewed-core-43697-43816.md` och JSON-underlagen.


### Senaste batch: 43 817–43 936

120 positioner radgranskades: 109 aktuella Core-nycklar (93 direkta och 16 referenser) samt 11 historiska poster som matchar föregående audit. 18 ändringar sparades/lästes tillbaka, och ett Hanna-referensalias uppdaterades till det gemensamma anslutningsmålet. Alla 16 referenser matchar. Platshållare 109/109; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar granskades manuellt. TMX validerar med 31 653 enheter (31 422 Lokalise-ID, 231 historiska), spegel byteidentisk. Uppföljningar: verifiera Victron `Battery Safe`-termen och innebörden av Tuya kattlådans `level`. Nästa position **44 177**; 33 364 aktiva poster återstår. Se `2026-11-26-reviewed-core-43817-43936.md` och JSON-underlagen.


### Senaste batch: 43 937–44 056

120 positioner granskades: 111 aktuella Core-nycklar (68 direkta och 43 referenser) samt nio historiska poster som matchar föregående audit. 24 direkta ändringar sparades/lästes tillbaka. Alla 43 referenser matchar. Platshållare 111/111; inga pluraler. `svlang` utan skrivregelfel; Hunspell-flaggor bedömda manuellt. TMX validerar med 31 762 enheter (31 531 Lokalise-ID, 231 äldre), spegel byteidentisk. Uppföljningar: SmartThings `Eco Warm`, PoolDose binärt flödeslarm och enhetsmenynamn för Airobot/Saunum. Nästa position **44 177**; 33 364 aktiva poster återstår. Se `2026-11-26-reviewed-core-43937-44056.md` och JSON-underlagen.


### Senaste batch: 44 057–44 176

120 positioner granskades: 47 direkta strängar och 73 referenser, inga historiska/källfrånvarande poster. 29 direkta ändringar sparades/lästes tillbaka. Shellys gemensamma ärenderubrik rättades, och dess referensalias synkades automatiskt samt verifierades via translations-endpointen. Alla 73 referenser matchar. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-flaggor manuellt bedömda. TMX validerar med 31 882 enheter (31 651 Lokalise-ID, 231 äldre), spegel byteidentisk. Uppföljningar: officiell B&O Control-etikett och Home Connect AC-lägesnamn. Nästa position **44 177**; 33 364 aktiva poster återstår. Se `2026-11-26-reviewed-core-44057-44176.md` och JSON-underlagen.

### Senaste batch: 44 657–44 776

120 positioner radgranskades: 55 direkta aktuella strängar, 21 referenser och 44 tidigare dokumenterade poster utan aktiv Core-källväg. 36 aktuella ändringar sparades och API-lästes tillbaka; alla 21 referenser matchar. Platshållare 120/120; inga pluralnycklar. `svlang` utan skrivregelfel. Hunspell flaggade endast produkt-/företagsnamn. TMX validerar med 32 338 enheter (32 107 Lokalise-ID, 231 historiska); spegel byteidentisk. Nästa position **44 777**; **32 764 aktiva poster** återstår. Se `2026-11-26-reviewed-core-44657-44776.md` och JSON-underlagen.

### Senaste batch: 44 777–44 896

120 positioner radgranskades: 99 direkta aktuella strängar, 11 referenser och 10 historiska nycklar utan aktuell källväg (samtliga 10 fanns i tidigare rapporter). 23 ändringar sparades och API-lästes tillbaka. Alla 11 referenser matchar sina live-mål. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar granskades manuellt. TMX validerar med 32 458 poster (32 227 Lokalise-ID, 231 historiska), spegel byteidentisk. Nästa position **44 897**; **32 644 aktiva poster** återstår. Se `2026-11-26-reviewed-core-44777-44896.md` och JSON-underlagen.

### Senaste batch: 44 897–45 016

120 positioner radgranskades: 79 direkta aktuella strängar, 27 referenser och 14 historiska nycklar utan aktuell källväg (samtliga 14 fanns i tidigare rapporter). 30 ändringar sparades och API-lästes tillbaka. Alla 27 referenser matchar sina live-mål. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar granskades manuellt. Music Assistant-autentiseringsfelet rättades; dess alias verifierades. TMX validerar med 32 577 poster (32 346 Lokalise-ID, 231 historiska); spegel byteidentisk. Nästa position **45 017**; **32 524 aktiva poster** återstår. Se `2026-11-26-reviewed-core-44897-45016.md` och JSON-underlagen.

### Senaste batch: 45 017–45 136

120 positioner radgranskades: 66 direkta aktuella strängar, 16 referenser och 38 historiska nycklar utan aktuell källväg (samtliga 38 tidigare dokumenterade). 21 ändringar sparades och API-lästes tillbaka. Alla 16 referenser matchar sina live-mål. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar granskades manuellt. TMX validerar med 32 694 poster (32 463 Lokalise-ID, 231 historiska); 117 poster tillkom och tre befintliga uppdaterades. Spegel byteidentisk. Nästa position **45 137**; **32 404 aktiva poster** återstår. Se `2026-11-26-reviewed-core-45017-45136.md` och JSON-underlagen.

### Senaste batch: 45 137–45 256

120 positioner radgranskades: 59 direkta aktuella strängar, 26 referenser och 35 historiska nycklar utan aktuell källväg (samtliga 35 tidigare dokumenterade). 15 ändringar sparades och API-lästes tillbaka. Alla 26 referenser matchar sina live-mål. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar granskades manuellt. TMX validerar med 32 804 poster (32 573 Lokalise-ID, 231 historiska); 110 poster tillkom och tio befintliga uppdaterades. Spegel byteidentisk. Nästa position **45 257**; **32 284 aktiva poster** återstår. Se `2026-11-26-reviewed-core-45137-45256.md` och JSON-underlagen.

### Senaste batch: 45 257–45 376

120 positioner radgranskades: 72 direkta aktuella strängar, 26 referenser och 22 historiska nycklar utan aktuell källväg (samtliga 22 tidigare dokumenterade). 22 ändringar sparades och API-lästes tillbaka. Alla 26 referenser matchar sina live-mål. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar granskades manuellt. TMX validerar med 32 923 poster (32 692 Lokalise-ID, 231 historiska); 119 poster tillkom och en befintlig uppdaterades. Spegel byteidentisk. Nästa position **45 377**; **32 164 aktiva poster** återstår. Se `2026-11-26-reviewed-core-45257-45376.md` och JSON-underlagen.

### Senaste batch: 45 377–45 496

120 positioner radgranskades: 84 direkta aktuella strängar, 12 referenser och 24 historiska nycklar utan aktuell källväg (samtliga 24 tidigare dokumenterade). 18 ändringar (15 direkttexter och tre osynkade referensalias) sparades och API-lästes tillbaka; samtliga 12 referenser matchar nu live-målen. En eGauge-text från position 45 276 återlästes retroaktivt och var redan korrigerad i Lokalise. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar granskades manuellt. TMX validerar med 33 029 poster (32 798 Lokalise-ID, 231 historiska); 106 poster tillkom och 15 befintliga uppdaterades. Spegel byteidentisk. Nästa position **45 497**; **32 044 aktiva poster** återstår. Se `2026-11-26-reviewed-core-45377-45496.md` och JSON-underlagen.


### Senaste batch: 45 497–45 616

120 positioner granskades: 72 direkta aktuella strängar, 38 referenser och tio historiska nycklar utan aktuell källväg (alla tio redan dokumenterade). Sju förbättringar sparades och API-lästes tillbaka. Samtliga referenser matchar live-målen. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-flaggor manuellt bedömda. TMX validerar med 33 038 poster (32 807 Lokalise-ID, 231 historiska); nio befintliga poster uppdaterades och 111 tillkom. Spegel byteidentisk. Nästa position **45 617**; **31 924 positioner** återstår enligt den löpande positionsräkningen. Core-granskningen fortsätter. Se `2026-11-26-reviewed-core-45497-45616.md` och JSON-underlagen.


### Senaste batch: 45 617–45 736

120 positioner granskades: 77 direkta aktuella strängar, 27 referenser och 16 historiska nycklar utan aktuell källväg (samtliga 16 redan dokumenterade). Två källverifierade ändringar sparades och API-lästes tillbaka. Alla referensmål stämmer. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-flaggor manuellt bedömda. TMX validerar med 33 054 poster (32 823 Lokalise-ID, 231 historiska); 16 tillkom och 104 befintliga poster uppdaterades. Spegel byteidentisk. Nästa position **45 737**; **31 804 positioner** återstår enligt positionsräkningen. Core-granskningen fortsätter. Se `2026-11-26-reviewed-core-45617-45736.md` och JSON-underlagen.


### Senaste batch: 45 737–45 856

120 positioner radgranskades: 109 direkta aktuella strängar och 11 referenser; inga källvägar saknades. Alla referensmål matchar på engelska och svenska. Inga ändringar behövdes. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffar bedömdes som numeriska intervall. TMX validerar med 33 054 poster (32 823 Lokalise-ID, 231 historiska); alla 120 poster återverifierades, ingen nyckel tillkom. Spegel byteidentisk. Nästa position **45 857**; **31 684 positioner** återstår enligt positionsräkningen. Core-granskningen fortsätter. Se `2026-11-26-reviewed-core-45737-45856.md` och JSON-underlagen.


### Senaste batch: 45 857–45 976

120 positioner granskades: 33 direkta aktuella strängar, sju referenser och 80 äldre nycklar utan aktuell källväg (alla 80 tidigare dokumenterade). Samtliga sju referenser matchar sina mål. Ingen aktuell översättning behövde ändras. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell flaggade inga stavfel. TMX validerar med 33 054 poster (32 823 Lokalise-ID, 231 historiska); posterna återverifierades och inga nya nycklar tillkom. Spegel byteidentisk. Nästa position **45 977**; **31 564 positioner** återstår enligt positionsräkningen. Core-granskningen fortsätter. Se `2026-11-26-reviewed-core-45857-45976.md` och JSON-underlagen.


### Senaste batch: 45 977–46 096

120 positioner granskades: 50 direkta aktuella strängar, 29 referenser och 41 historiska nycklar utan aktuell källväg (alla redan dokumenterade). Fyra ändringar sparades och API-lästes tillbaka. Alla 29 referenser matchar sina mål. Platshållare 120/120; inga pluraler. `svlang` utan skrivregelfel; Hunspell-träffarna avsåg endast engelska länknamn i platshållare. TMX validerar med 33 054 poster (32 823 Lokalise-ID, 231 historiska); posterna återverifierades, utan nya nycklar. Spegel byteidentisk. Nästa position **46 097**; **31 444 positioner** återstår enligt positionsräkningen. Core-granskningen fortsätter. Se `2026-11-26-reviewed-core-45977-46096.md` och JSON-underlagen.


### Senaste batch: 46 097–46 216

120 positioner granskades: 50 direkta aktuella strängar, 11 referenser och 59 historiska nycklar utan aktuell källväg (alla tidigare dokumenterade). Fyra ändringar sparades och API-lästes tillbaka; samtliga referenser matchar. Platshållare 120/120; inga pluralnycklar. `svlang` utan skrivregelfel. Hunspell-luckan för `torrent`/`torrenter` rättades i båda ordlistorna, och hela sviten passerar 19/19. TMX validerar med 33 058 poster (32 827 Lokalise-ID, 231 historiska); fyra poster tillkom. Spegel byteidentisk. Nästa position **46 217**; **31 324 positioner** återstår enligt positionsräkningen. Core-granskningen fortsätter. Se `2026-11-26-reviewed-core-46097-46216.md` och JSON-underlagen.


### Senaste batch: 46 217–46 336

120 positioner granskades: 83 aktuella direkta strängar, 30 referenser och sju historiska nycklar utan aktuell källväg; samtliga sju var tidigare dokumenterade. Fyra ändringar sparades och API-lästes tillbaka. Ett historiskt Fressnapf-telefonexempel synkades retroaktivt till +46 och verifierades i Lokalise. Alla 30 referenser matchar nu mål. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell-luckor för `torrent`-böjningar och `Airobot` rättades; 20/20 tester passerar. TMX validerar med 33 065 poster (32 834 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **46 337**; **31 204 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-46217-46336.md` och JSON-underlagen.


### Senaste batch: 46 337–46 456

120 positioner granskades: 85 aktuella direkta strängar, 16 referenser och 19 historiska nycklar utan aktuell källväg; alla 19 var tidigare dokumenterade. Två ändringar sparades och API-lästes tillbaka: korrigerad KNX-term `datapunkttyper` i projektimportstegen. Alla 16 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. TMX validerar med 33 079 poster (32 848 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **46 457**; **31 084 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-46337-46456.md` och JSON-underlagen.


### Senaste batch: 46 457–46 576

120 positioner granskades: 67 aktuella direkta strängar, 18 referenser och 35 historiska nycklar utan aktuell källväg; samtliga 35 var tidigare dokumenterade. Fyra VeSync-översättningar för tillagningsstatus rättades, sparades och API-lästes tillbaka. Alla 18 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. TMX validerar med 33 114 poster (32 883 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **46 577**; **30 964 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-46457-46576.md` och JSON-underlagen.


### Senaste batch: 46 577–46 696

120 positioner granskades: 85 aktuella direkta strängar, 24 referenser och 11 historiska nycklar utan aktuell källväg; samtliga 11 var tidigare dokumenterade. Fem ändringar sparades och API-lästes tillbaka, bland annat Eheim-avstängningstider, Namecheap DNS-feltexter och en grammatiskt ofullständig kalendertriggeretikett. Alla 24 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. TMX validerar med 33 125 poster (32 894 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **46 697**; **30 844 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-46577-46696.md` och JSON-underlagen.


### Senaste batch: 46 697–46 816

120 positioner granskades: 57 aktuella direkta strängar, 26 referenser och 37 historiska nycklar utan aktuell källväg; samtliga 37 var tidigare dokumenterade. En kalendertriggeretikett sparades och API-lästes tillbaka för att harmonisera med formuleringen i föregående batch. Alla 26 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. TMX validerar med 33 162 poster (32 931 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **46 817**; **30 724 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-46697-46816.md` och JSON-underlagen.


### Senaste batch: 46 817–46 936

120 positioner granskades: 76 aktuella direkta strängar, 22 referenser och 22 historiska nycklar utan aktuell källväg; samtliga 22 var tidigare dokumenterade. De 76 direkta texterna behölls. Alla 22 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. TMX validerar med 33 184 poster (32 953 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **46 937**; **30 604 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-46817-46936.md` och JSON-underlagen.


### Senaste batch: 46 937–47 056

120 positioner granskades: 48 aktuella direkta strängar, 26 referenser och 46 historiska nycklar utan aktuell källväg; alla 46 var tidigare dokumenterade. De direkta texterna behölls. Alla 26 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick två korrekta SMA-sammansättningar (`växelriktareffekt`, `växelriktartemperatur`) i båda ordböckerna och regressionerna; verktygssviten passerar 19/19. TMX validerar med 33 228 poster (32 997 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 057**; **30 484 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-46937-47056.md` och JSON-underlagen.


### Senaste batch: 47 057–47 176

120 positioner granskades: 41 aktuella direkta strängar, 19 referenser och 60 historiska nycklar utan aktuell källväg; alla 60 var tidigare dokumenterade. De direkta texterna behölls. Alla 19 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel och Hunspell utan flaggor. TMX validerar med 33 288 poster (33 057 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 177**; **30 364 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47057-47176.md` och JSON-underlagen.


### Senaste batch: 47 177–47 296

120 positioner granskades: 89 aktuella direkta strängar, 16 referenser och 15 historiska nycklar utan aktuell källväg; samtliga 15 var tidigare dokumenterade. En korrigering av ntfy-feltexten sparades i Lokalise och API-lästes tillbaka. Alla 16 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell-ordlistan uppdaterades med `ntfy`, `ntfy-ämne` och `Kylningsfas`; sviten passerar 19/19 utan ny release. TMX validerar med 33 303 poster (33 072 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 297**; **30 244 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47177-47296.md` och JSON-underlagen.


### Batch: 47 297–47 416

120 positioner granskades: 108 aktuella direkta strängar, 10 referenser och två historiska nycklar utan aktuell källväg; båda historiska nycklarna var tidigare dokumenterade. De direkta texterna behölls. Alla 10 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med NRGkick-/uHoo-termer och `fasförskjutningsfel`; 20/20 tester passerade utan ny release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 417**; **30 124 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47297-47416.md` och JSON-underlagen.


### Batch: 47 417–47 536

120 positioner granskades: 88 direkta aktuella strängar, 20 referenser och 12 historiska nycklar utan aktuell källväg; samtliga historiska nycklar fanns tidigare dokumenterade. En länktext om Device Database ändrades i Lokalise och API-lästes tillbaka. Alla 20 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Cloudflare-, Prana- och S3-termer; 20/20 tester passerade utan ny release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 537**; **30 004 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47417-47536.md` och JSON-underlagen.


### Batch: 47 537–47 656

120 positioner granskades: 94 direkta strängar, 23 referenser och tre tidigare dokumenterade historiska poster utan aktuell källväg. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick det återkommande svenska HVAC-ordet `förbikoppling`; 20/20 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 657**; **29 884 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47537-47656.md` och JSON-underlagen.


### Batch: 47 657–47 776

120 positioner granskades: 70 direkta strängar, 25 referenser och 25 historiska poster utan aktuell källväg; alla historiska poster fanns tidigare dokumenterade. Tre Portainer-strängar korrigerades och API-lästes tillbaka. Alla 25 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick BTHome-sammansättningar; 20/20 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 777**; **29 764 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47657-47776.md` och JSON-underlagen.


### Batch: 47 777–47 896

120 positioner granskades: 41 direkta strängar, 56 referenser och 23 tidigare dokumenterade historiska poster. En tidigare osparad WaterFurnace-förbättring, ”Looptemperatur” → ”Slingtemperatur”, sparades och API-lästes tillbaka. Alla 56 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick produkt- och tekniksammansättningar; 20/20 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 897**; **29 644 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47777-47896.md` och JSON-underlagen.


### Batch: 47 897–48 016

120 positioner granskades: 91 direkta strängar, 16 referenser och 13 tidigare dokumenterade historiska poster. Två strängar korrigerades och API-lästes tillbaka, däribland en tidigare osparad WaterFurnace-term. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick Ghost-, SmartTub- och SocialWeb-former; 20/20 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 017**; **29 524 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47897-48016.md` och JSON-underlagen.


### Batch: 48 017–48 136

120 aktuella Core-poster granskades: 63 direkta strängar och 57 referenser. Inga översättningar behövde ändras; samtliga referenser matchar. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med IntelliClima-, Globalping- och PTZ/SIP-termer; 20/20 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 137**; **29 404 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48017-48136.md` och JSON-underlagen.


### Batch: 48 137–48 256

120 positioner granskades: 74 direkta strängar, 33 referenser och 13 tidigare dokumenterade historiska poster. Sex strängar korrigerades och API-lästes tillbaka. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Homevolt/Victron-fas- och låsplatstermer; 20/20 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 257**; **29 284 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48137-48256.md` och JSON-underlagen.


### Batch: 48 257–48 376

120 positioner granskades: 78 direkta strängar, 33 referenser och nio tidigare dokumenterade historiska poster. Två översättningar korrigerades och API-lästes tillbaka, bland annat SmartThings Speed Booster till ”Kortare disktid”. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Immich, Splunk, AQI/MIME och relaterade termer; 20/20 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 377**; **29 164 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48257-48376.md` och JSON-underlagen.


### Batch: 48 377–48 496

120 positioner granskades: 65 direkta strängar, 36 referenser och 19 historiska poster som redan fanns dokumenterade. Två översättningar korrigerades och API-lästes tillbaka, inklusive officiell svensk Microsoft Entra-terminologi. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick Entra-, IDrive e2-, appregistrerings- och relaterade termer; 20/20 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 497**; **29 044 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48377-48496.md` och JSON-underlagen.


### Batch: 48 497–48 616

120 positioner granskades: 84 direkta strängar, 17 referenser och 19 tidigare dokumenterade historiska poster. Fem äldre referensmål uppdaterades retroaktivt; efter API-readback matchar alla 17 referenser. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick Mastodon-termer; 20/20 tester passerade utan release. TMX validerar med 33 306 poster (33 075 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 617**; **28 924 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48497-48616.md` och JSON-underlagen.


### Senaste batch: 48 617–48 736

120 positioner granskades: 84 direkta strängar, 25 referenser och 11 historiska poster som redan fanns dokumenterade. Sex MTA-strängar korrigerades; två Mastodon-mål uppdaterades retroaktivt så att samtliga referenser matchar. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Advantage Air, Daikin, Hypontech, Indevolt, MTA och Mealie-termer; 20/20 tester passerade utan release. TMX validerar med 33 308 poster (33 077 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 737**; **28 804 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48617-48736.md` och JSON-underlagen.


### Senaste återgranskning · 2026-11-29

Block **72 617–72 736:** 120/120 aktiva nycklar återgranskade. 103 direkta källtexter och 17 referenser till 16 live-kontrollerade ägare; platshållare matchar 120/120. En iZone-beskrivning rättades till `Minimalt luftflöde`/`Maximalt luftflöde`, sparades och API-återlästes. Se `2026-11-29-reviewed-core-72617-72736.md` och QA/manifest.


### Senaste återgranskning · 2026-11-29

Block **72 737–72 856:** 120/120 nycklar revaliderade; 87 direkta källor och 33 referenser till 22 live-kontrollerade ägare. En Velbus-etikett ändrades till `Räknare för {channel_name}`, sparades och API-återlästes. Se `2026-11-29-reviewed-core-72737-72856.md` och QA/manifest.


### Källåtervalidering · 2026-11-29

Block **72 857–72 976:** föregående radgranskning med 19 sparade rättelser bekräftades mot aktuell Core-revision. 120/120 Lokalise-par, källor och platshållare stämmer; 34 referenser till 25 ägare verifierades live. Inga nya måländringar. Se `2026-11-29-revalidated-core-72857-72976.md` och QA/manifest.


### Senaste batch · 2026-11-29

Block **76 577–76 696:** 120/120 rader granskade; 97 direkta källor och 23 live-verifierade referenser. En Electrolux-etikett rättades till `Auto` och API-återlästes. Två modellberoende programnamn markeras för manualkontroll. Se `2026-11-29-reviewed-core-76577-76696.md` och QA/manifest.


### Senaste batch · 2026-11-29

Block **76 697–76 816:** 120/120 rader kontrollerade, 109 direkta källor och 11 live-verifierade referenser. Ingen svensk måltext ändrades. Electrolux-nyckeln `chips` är mappad till `CHIPS_AIRFRY` i koden, men den engelska UI-källan säger `Hamburgers`; svenska `Pommes frites` behålls och källmotsägelsen är dokumenterad. Se `2026-11-29-reviewed-core-76697-76816.md` och QA/manifest.


### Senaste batch · 2026-11-29

Block **76 817–76 936:** 120/120 aktiva nycklar kontrollerade; 23 direkta källor och 97 live-verifierade referenser. En Electrolux-sensoretikett rättades och sparades. Två apparatnamn behöver modellmanual; en Electrolux-engelska källa säger `Hamburgers` trots `CHIPS_AIRFRY`-mappningen, så `Pommes frites` behålls och källkonflikten är rapporterad. Se `2026-11-29-reviewed-core-76817-76936.md` och QA/manifest.


### Senaste batch · 2026-11-29

Block **76 937–77 056:** 120/120 kontrollerade; 63 direkta källor och 57 live-matchade referenser till 14 ägare. Två matlagningstermometeretiketter rättades och API-återlästes. Fyra modellberoende Electrolux RVC-lägen har nyckelspecifika uppföljningskommentarer. Se `2026-11-29-reviewed-core-76937-77056.md` och QA/manifest.


### Ny källgranskning av tidigare bedömda rader · 2026-11-29

Block **77 057–77 176:** 120/120 rader jämfördes med aktuell Core-källa, referensägare och tidigare TM; 100 direkta källtexter och 20 liveverifierade referenser. Tio översättningar rättades, sparades och återlästes. QA/manifest och TMX är uppdaterade. Lokalises Reviewed-flagga kunde inte sättas: API:t returnerade 403 `No permission to update translation status`. Nästa gapblock börjar vid 77 177. Se `2026-11-29-reviewed-core-77057-77176.md`.


### Fresh granskning av tidigare rapporterade rader · 2026-11-29

Block **77 177–77 296:** 120/120 kontrollerade mot aktuell Core-källa och TM; 100 direkta källtexter och 20 liveverifierade referenser till 17 ägare. Elva rättelser sparades och API-återlästes. Termbanken, HTML-rapporten och canonical TMX uppdaterades. Lokalises Reviewed-flagga nekas med 403 på grund av saknad statusbehörighet. Se `2026-11-29-reviewed-core-77177-77296.md` och QA/manifest.


### Fortsatt radgranskning · 2026-11-29

Block **77 297–77 416:** 120/120 kontrollerade mot källkod, tidigare rapport, TM och Lokalise. 103 direkta källtexter, 17 referenser (alla live-matchade); 17 ändringar sparade och återlästa samt ett delat referensmål utanför intervallet korrigerat och verifierat. En ägarreferens uppdaterades automatiskt. Tre retroaktiva MQTT-korrigeringar synkades till Lokalise och TMX; två saknar aktuell Core-källväg. Terminologirapporten har 326 kommenterade poster. Nästa ordningslucka: **77 417–77 536**. Se `2026-11-29-reviewed-core-77297-77416.md` och QA/manifest.


### Fortsatt radgranskning · 2026-11-29

Block **77 537–77 656:** 120/120 kontrollerade mot Core, Lokalise, tidigare rapporter och TM; 91 källtexter, 29 referenser, 120/120 platshållaruppsättningar. Sju ändringar sparade och återlästa; position 77 539 verifierades på nytt efter retroaktiv MQTT-rättelse. Termrapporten innehåller 333 kommenterade poster. Nästa åtgärd är helindexets dokumentationstäckning. Se `2026-11-29-reviewed-core-77537-77656.md` och QA/manifest.


### Helindexlucka 20 · 2026-11-29

Nästa 120 nycklar (indexpositioner 2720–2846) har radgranskats. 115 aktuella källnycklar består av 73 direkta matchningar och 42 referenser; fem äldre nycklar saknar aktuell källväg, var redan identifierade i Git-historikrapporten och lämnas oförändrade. Fjorton ändringar sparades och återlästes från Lokalise, alla 42 referenser matchar live och platshållare passerar 120/120. Somfy MyLink-solskydd, fysiska Lutron-knapphändelser och Z-Wave JS-appterminologi korrigerades. Se `2026-11-29-reviewed-core-gap-0020-position-02720-02846.md`, QA och manifest.


### Helindexlucka 20 · 2026-11-29

Nästa 120 nycklar (indexpositioner 2720–2846) har radgranskats. 115 aktuella källnycklar består av 73 direkta matchningar och 42 referenser; fem äldre nycklar saknar aktuell källväg, var redan identifierade i Git-historikrapporten och lämnas oförändrade. Fjorton ändringar sparades och återlästes från Lokalise, alla 42 referenser matchar live och platshållare passerar 120/120. Somfy MyLink-solskydd, fysiska Lutron-knapphändelser och Z-Wave JS-appterminologi korrigerades. Se `2026-11-29-reviewed-core-gap-0020-position-02720-02846.md`, QA och manifest.


### Helindexlucka 20 · 2026-11-29

Nästa 120 nycklar (indexpositioner 2720–2846) har radgranskats. 115 aktuella källnycklar består av 73 direkta matchningar och 42 referenser; fem äldre nycklar saknar aktuell källväg, var redan identifierade i Git-historikrapporten och lämnas oförändrade. Fjorton ändringar sparades och återlästes från Lokalise, alla 42 referenser matchar live och platshållare passerar 120/120. Somfy MyLink-solskydd, fysiska Lutron-knapphändelser och Z-Wave JS-appterminologi korrigerades. Se `2026-11-29-reviewed-core-gap-0020-position-02720-02846.md`, QA och manifest.


### Helindexlucka 20 · 2026-11-29

Nästa 120 nycklar (indexpositioner 2720–2846) har radgranskats. 115 aktuella källnycklar består av 73 direkta matchningar och 42 referenser; fem äldre nycklar saknar aktuell källväg, var redan identifierade i Git-historikrapporten och lämnas oförändrade. Fjorton ändringar sparades och återlästes från Lokalise, alla 42 referenser matchar live och platshållare passerar 120/120. Somfy MyLink-solskydd, fysiska Lutron-knapphändelser och Z-Wave JS-appterminologi korrigerades. Se `2026-11-29-reviewed-core-gap-0020-position-02720-02846.md`, QA och manifest.


### Helindexlucka 21 · 2026-11-29

Nästa 120 nycklar (indexpositioner 2847–2975) har radgranskats. 113 aktuella källnycklar består av 56 direkta matchningar och 57 referenser; sju äldre nycklar saknar aktuell källväg, var redan identifierade i Git-historikrapporten och lämnas oförändrade. Elva ändringar sparades och återlästes från Lokalise, alla 57 referenser matchar live och platshållare passerar 120/120. MySensors MQTT-ämnen och baudhastighet rättades; MySensors- och Tesla-produktnamn behölls. Se `2026-11-29-reviewed-core-gap-0021-position-02847-02975.md`, QA och manifest.


### Helindexlucka 21 · 2026-11-29

Nästa 120 nycklar (indexpositioner 2847–2975) har radgranskats. 113 aktuella källnycklar består av 56 direkta matchningar och 57 referenser; sju äldre nycklar saknar aktuell källväg, var redan identifierade i Git-historikrapporten och lämnas oförändrade. Elva ändringar sparades och återlästes från Lokalise, alla 57 referenser matchar live och platshållare passerar 120/120. MySensors MQTT-ämnen och baudhastighet rättades; MySensors- och Tesla-produktnamn behölls. Se `2026-11-29-reviewed-core-gap-0021-position-02847-02975.md`, QA och manifest.


### Helindexlucka 22 · 2026-11-29

Nästa 120 nycklar (indexpositioner 2976–3099) har radgranskats. 111 aktuella källnycklar består av 59 direkta matchningar och 52 referenser; nio äldre nycklar saknar aktuell källväg, fanns redan dokumenterade i äldre källhistorikrapporter och lämnas oförändrade. Sjutton textändringar sparades och återlästes från Lokalise, alla 52 referenser matchar live och platshållare passerar 120/120. AirVisual-, MySensors-, Subaru-, Total Connect- och Z-Wave-strängar granskades; Netatmos frostskyddsterm korrigerades. Se `2026-11-29-reviewed-core-gap-0022-position-02976-03099.md`, QA och manifest.


### Helindexlucka 23 · 2026-11-29

Nästa 120 nycklar (Lokalise-positioner 3100–3230) har radgranskats: 102 aktuella källrader (61 direkta och 41 referenser) samt 18 historiska nycklar utan aktuell källväg. Alla 18 historiska nycklar fanns redan i tidigare källhistorikrapporter. Femton svenska textkorrigeringar sparades och lästes tillbaka via Lokalise API. Alla 41 referensrader matchar sina liveägare; platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0023-position-03100-03230.md`, QA och manifest.


### Helindexlucka 24 · 2026-11-29

120 poster, positioner 3231–3353: 115 aktuella källrader (50 direkta och 65 referenser), fem historiska poster utan källväg som redan dokumenterats tidigare. Åtta måltexter korrigerades och verifierades via Lokalise API; samtliga 65 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0024-position-03231-03353.md`, QA och manifest.


### Helindexlucka 25 · 2026-11-29

120 poster, positioner 3354–3475: 101 aktuella källrader (58 direkta och 43 referenser), nitton historiska poster utan källväg som redan dokumenterats tidigare. Fyra måltexter korrigerades och verifierades via Lokalise API; samtliga 43 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0025-position-03354-03475.md`, QA och manifest.


### Helindexlucka 26 · 2026-11-29

120 poster, positioner 3476–3607: 73 aktuella källrader (44 direkta och 29 referenser), 47 historiska poster utan källväg som redan dokumenterats tidigare. Tre måltexter korrigerades och verifierades via Lokalise API; samtliga 29 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0026-position-03476-03607.md`, QA och manifest.


### Helindexlucka 24 · 2026-11-29

120 poster, positioner 3608–3740: 115 aktuella källrader (50 direkta och 65 referenser), fem historiska poster utan källväg som redan dokumenterats tidigare. Åtta måltexter korrigerades och verifierades via Lokalise API; samtliga 65 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0027-position-03608-03740.md`, QA och manifest.


### Helindexlucka 24 · 2026-11-29

120 poster, positioner 3741–3870: 115 aktuella källrader (50 direkta och 65 referenser), fem historiska poster utan källväg som redan dokumenterats tidigare. Åtta måltexter korrigerades och verifierades via Lokalise API; samtliga 65 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0028-position-03741-03870.md`, QA och manifest.


### Helindexlucka 24 · 2026-11-29

120 poster, positioner 3871–4002: 115 aktuella källrader (50 direkta och 65 referenser), fem historiska poster utan källväg som redan dokumenterats tidigare. Åtta måltexter korrigerades och verifierades via Lokalise API; samtliga 65 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0029-position-03871-04002.md`, QA och manifest.


### Helindexlucka 24 · 2026-11-29

120 poster, positioner 4003–4135: 115 aktuella källrader (50 direkta och 65 referenser), fem historiska poster utan källväg som redan dokumenterats tidigare. Åtta måltexter korrigerades och verifierades via Lokalise API; samtliga 65 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0030-position-04003-04135.md`, QA och manifest.


### Helindexlucka 24 · 2026-11-29

120 poster, positioner 4136–4263: 115 aktuella källrader (50 direkta och 65 referenser), fem historiska poster utan källväg som redan dokumenterats tidigare. Åtta måltexter korrigerades och verifierades via Lokalise API; samtliga 65 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0031-position-04136-04263.md`, QA och manifest.


### Helindexlucka 24 · 2026-11-29

120 poster, positioner 4264–4422: 115 aktuella källrader (50 direkta och 65 referenser), fem historiska poster utan källväg som redan dokumenterats tidigare. Åtta måltexter korrigerades och verifierades via Lokalise API; samtliga 65 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0032-position-04264-04422.md`, QA och manifest.


### Helindexlucka 24 · 2026-11-29

120 poster, positioner 4423–4554: 115 aktuella källrader (50 direkta och 65 referenser), fem historiska poster utan källväg som redan dokumenterats tidigare. Åtta måltexter korrigerades och verifierades via Lokalise API; samtliga 65 referensrader matchar ägare och platshållare passerar 120/120. Se `2026-11-29-reviewed-core-gap-0033-position-04423-04554.md`, QA och manifest.


### Granskningslucka 34 · 2026-11-29

120 poster, indexpositioner 4555–4768: 92 aktuella källrader (51 direkta och 41 referenser) samt 28 historiska poster utan aktuell källväg, alla redan dokumenterade. 12 måltexter korrigerades och verifierades via Lokalise API; samtliga 41 referensrader matchar live och platshållarkontrollen passerar 120/120. Se `2026-11-29-reviewed-core-gap-0034-position-04555-04768.md`, QA och manifest.


### Granskningslucka 35 · 2026-11-29

120 poster, positioner 4769–4932: 106 aktuella källposter (44 direkta och 62 referenser) samt 14 historiska nycklar utan exakt aktuell källväg; samtliga redan dokumenterade. 10 måltexter korrigerades och verifierades via Lokalise API. Referenserna matchar 62/62, platshållarkontrollen passerar 120/120. Se `2026-11-29-reviewed-core-gap-0035-position-04769-04932.md`, QA och manifest.


### Granskningslucka 36 · 2026-11-29

120 poster, positioner 4933–5076: 110 aktuella poster (49 direkta och 61 referenser) samt 10 historiska nycklar utan exakt aktuell källväg, alla redan dokumenterade. 22 måltexter korrigerades och API-återlästes; referenserna matchar 61/61, platshållare 120/120. Fyra giltiga HA-sammansättningar lades till i Hunspell-SV och dess regressioner (20/20 tester, ingen release). Terminologirapporten korrigerades till 213 kommenterade poster. Se `2026-11-29-reviewed-core-gap-0036-position-04933-05076.md`, QA och manifest.


### Granskningslucka 37 · 2026-11-29

120 poster, positioner 5077–5197: 98 aktuella poster (50 direkta och 48 referenser) samt 22 historiska nycklar utan exakt aktuell källväg, samtliga redan rapporterade. 23 måltexter korrigerades och API-återlästes; referenserna matchar 48/48, platshållare 120/120. Fibaro-insticksmoduler, Home Assistant-select-entitet och utility-meter-termer verifierades. Se `2026-11-29-reviewed-core-gap-0037-position-05077-05197.md`, QA och manifest.


### Terminologikorrigering · 2026-11-29-plugin-to-insticksmodul-reconciliation

Två tidigare granskade Core-mål uppdaterades retroaktivt, och en aktiv Fibaro-hjälptext rättades vid samma termgenomgång från `plugin/plugins` till `insticksmodul/insticksmoduler` enligt användarens termbeslut. Båda värdena sparades och återlästes från Lokalise; aktuell TMX uppdaterades. Se `2026-11-29-plugin-to-insticksmodul-reconciliation.md` och JSON.


### Granskningslucka 38 · 2026-11-29

120 poster, positioner 5198–5317: 92 aktuella poster (50 direkta och 42 referenser) samt 28 historiska nycklar utan aktuell källväg som redan dokumenterats. 26 ändringar sparades och API-återlästes; referenserna matchar 42/42 och platshållare 120/120. Se `2026-11-29-reviewed-core-gap-0038-position-05198-05317.md`, QA och manifest.


### Granskningslucka 39 · 2026-11-29

120 positioner (5318–5437): 90 aktuella källsträngar (44 direkta och 46 referenser), 28 äldre strängar utan aktuell källväg som redan dokumenterats och två tidigare rapporterade tomma containrar. 21 textvärden ändrades och API-återlästes; referenserna matchar 46/46. De två testvärdena Tom/Tomma exkluderades från TMX eftersom källan saknar text och Lokalise kräver pluralvärden. Se `2026-11-29-reviewed-core-gap-0039-position-05318-05437.md`, QA och manifest.


### Granskningslucka 40 · 2026-11-29

120 positioner (5438–5557): 39 direkta källsträngar och 39 referenser verifierade. 42 historiska nycklar har tidigare dokumentation; 22 har mappats till aktiva LitterRobot-källnycklar och matchar live, medan 20 är fortsatt källvägsuppföljning. 18 måltexter ändrades och API-återlästes; referenserna matchar 39/39. TMX använder aktiva nycklar för de 22 aliasen och innehåller inga dubbla äldre poster. Se `2026-11-29-reviewed-core-gap-0040-position-05438-05557.md`, QA och manifest.


### Granskningslucka 41 · 2026-11-29

120 positioner (5558–5677): 45 direkta källmatchningar och 54 referenser verifierade; 21 historiska nycklar hade redan dokumenterats. Fem mappades till aktiva nycklar, varav ett Overkiz-värde korrigerades till **Vinklad**; 16 källvägar återstår att bedöma. 21 postertexter sparades och API-återlästes, ett aktivt Overkiz-alias korrigerades och två beroende referenser synkades; referenserna matchar 54/54. Se `2026-11-29-reviewed-core-gap-0041-position-05558-05677.md`, QA och manifest.


### Korrigering efter granskningslucka 41 · 2026-11-29

Två delade Generic-referenser uppdaterades efter sina ägartexter; API-återläsning bekräftade att de nu matchar. Granskningsflaggan kunde inte ändras med aktuell Lokalise-roll (HTTP 403).


### Granskningslucka 42 · 2026-11-29

120 positioner (5678–5797): 44 aktuella strängar, 47 referenser verifierade och 21 historiska nycklar mappade till 16 aktiva nycklar; åtta strängar från borttagna integrationer behölls som historisk källvägsuppföljning. 27 måltexter ändrades, fem korrigeringar överfördes till aktiva Thread-nycklar och en beroende Verisure-referens synkades. Totalt 33 Lokalise-värden sparades och lästes tillbaka. TMX validerar med 47 485 poster. `is_reviewed=true` nekades av API-rollen (HTTP 403). Se `2026-11-29-reviewed-core-gap-0042-position-05678-05797.md`, QA och manifest.


### Granskningslucka 43 · 2026-11-29

120 positioner (5798–5917): 42 direkta källmatchningar, 55 live-referenser och 23 historiska nycklar utan direkt källväg. Arton alias mappades till aktiva nycklar, fem äldre källvägar behålls som historiska uppföljningar. Fem textändringar sparades och API-återlästes. Referenser 55/55 och platshållare 120/120; `svlang` utan skrivregelfel eller anglicismer. TMX uppdaterades och alias deduplicerades. Se `2026-11-29-reviewed-core-gap-0043-position-05798-05917.md`, QA, manifest och TMX-underlag.


### Granskningslucka 43 · 2026-11-29

120 positioner (5798–5917): 42 direkta källmatchningar, 55 live-referenser och 23 historiska nycklar utan direkt källväg. Arton historiska nycklar mappades till aktiva källnycklar; flera mappar till samma delade aktiva post och dupliceras därför inte i TMX. Fem äldre källvägar behålls som historiska uppföljningar. Fem textändringar sparades och API-återlästes. Referenser 55/55 och platshållare 120/120; `svlang` utan skrivregelfel eller anglicismer. TMX uppdaterades och alias deduplicerades. Se `2026-11-29-reviewed-core-gap-0043-position-05798-05917.md`, QA, manifest och TMX-underlag.


### Granskningslucka 44 · 2026-11-29

120 positioner (5918–6037): 45 direkta källmatchningar, 53 live-referenser och 22 äldre nycklar utan direkt källväg. Nitton äldre nycklar mappades till 15 aktiva nycklar; tre följs upp historiskt. Femton aktiva texter sparades/lästes tillbaka och sex referensmål synkades automatiskt och verifierades. Referenser 53/53, platshållare 120/120. `svlang` utan skrivregelfel eller anglicismer. TMX validerar med 47 688 poster. Se `2026-11-29-reviewed-core-gap-0044-position-05918-06037.md`, QA och manifest.


### Granskningslucka 45 · 2026-11-29

120 positioner (6038–6157): 47 direkta källmatchningar, 53 live-referenser och 20 historiska källvägar. Nitton nycklar mappades till 13 aktiva mål; en Volvo On Call-nyckel följs upp historiskt. 17 texter sparades och API-återlästes. Referenser 53/53, platshållare 120/120. `svlang` utan skrivregelfel eller anglicismer; Hunspell-namnunderlaget uppdaterades. TMX validerar med 47 784 poster. Se `2026-11-29-reviewed-core-gap-0045-position-06038-06157.md`, QA och manifest.

### Granskningslucka 49 · 2026-11-29

120 positioner (6518–6637): 30 direkta källmatchningar, 22 live-referenser och 68 historiska källvägar. 65 historiska nycklar mappades till aktiva ägare; två gamla Scrape-menyposter står kvar som uppföljningar. En strukturell plural-/containerpost exkluderades från TMX. 25 ändringar sparades och API-återlästes. Referenser 22/22; platshållare 119/119 vanliga strängar; tomma mål 0. `svlang` gav inga skrivregelfel eller anglicismer. Källtextfelet `Beautifulsoup` rapporterades i [Home Assistant Core issue #195310](https://github.com/home-assistant/core/issues/195310). TMX validerar med **48 125 poster**. Nästa gap-indexposition: **7118**. Core-granskningen fortsätter. Se `2026-11-29-reviewed-core-gap-0049-position-06518-06637.md` och JSON-underlagen.
### Granskningslucka 50 · 2026-11-29

120 positioner (6638–6757): 72 direkta källmatchningar, 24 live-referenser och 24 historiska källvägar. Historiska Scrape-texter stämdes av mot aktiva ägare; ändrade beskrivningar synkades. 25 Lokalise-ändringar sparades och API-återlästes. Referenser 24/24, platshållare 120/120, tomma mål 0. Matter Server benämns nu app i stället för det äldre tillägg. Tuya ”Previous state” och tre dammsugarlägen rättades. `LG Soundbar`-källtextfelet rapporterades i [issue #195313](https://github.com/home-assistant/core/issues/195313). Scrape issue #195310 om Beautiful Soup är fortsatt öppen. TMX validerar med **48 207 poster**. Nästa indexposition: **7118**. Core-granskningen fortsätter. Se `2026-11-29-reviewed-core-gap-0050-position-06638-06757.md`, QA, manifest, read-back, referens- och aliasunderlag.
### Granskningslucka 51 · 2026-11-29

120 positioner (6758–6877): 82 direkta källmatchningar, 28 live-referenser och 10 historiska källvägar. 24 tidigare fullgranskade strängar återanvändes utan dubbelarbete. Åtta ändringar sparades och API-återlästes; referenser 28/28, platshållare 120/120, tomma mål 0. Plugwise-historik mappades till redan granskade aktiva ägare. Inga nya källkodsfel hittades. TMX validerar med **48 270 poster**. Nästa position: **6878**. Core-granskningen fortsätter. Se `2026-11-29-reviewed-core-gap-0051-position-06758-06877.md` och JSON-underlagen.
### Granskningslucka 52 · 2026-11-29

120 positioner (6878–6997): 101 direkta källmatchningar, 16 live-referenser och tre historiska källvägar (bland annat Xbox Live från HA 2023.1). Två översättningar ändrades och API-återlästes; WolfLink-referensen synkades också. Referenser 16/16, platshållare 120/120, tomma mål 0. Inga nya källkodsfel upptäcktes. TMX validerar med **48 361 poster**. Nästa indexposition: **7118**. Core-granskningen fortsätter. Se `2026-11-29-reviewed-core-gap-0052-position-06878-06997.md` och JSON-underlagen.
### Granskningslucka 53 · 2026-11-29

120 positioner (6998–7117): 78 direkta källmatchningar, 29 live-referenser och 13 historiska källvägar. 33 tidigare fullgranskade rader återanvändes. Åtta ändringar sparades och återlästes; referenser 29/29, platshållare 120/120, tomma mål 0. Google Assistant SDK och PurpleAir-historik behölls utan att räknas som aktuella luckor. Inga nya källkodsfel hittades. TMX validerar med **48 406 poster**. Nästa position: **7118**. Core-granskningen fortsätter. Se `2026-11-29-reviewed-core-gap-0053-position-06998-07117.md` och JSON-underlagen.

### Granskningslucka 54 · 2026-11-29

120 positioner (7118–7237): 45 direkta källmatchningar, 37 live-referenser och 38 historiska källvägar. 19 ändringar sparades och API-återlästes; referenser 37/37, platshållare 120/120, tomma mål 0. KNX- och SwitchBot-alias synkades retroaktivt. AirVisual #195319 och SwitchBot #195320 rapporterades som källtextfel. TMX validerar med 48 462 poster. Nästa position 7238. Se `2026-11-29-reviewed-core-gap-0054-position-07118-07237.md`.

### Granskningslucka 55 · 2026-11-29

120 positioner (7238–7357): 33 direkta källmatchningar, 41 live-referenser och 46 historiska källvägar. Tre förbättringar sparades och API-återlästes; referenser 41/41, platshållare 120/120, tomma mål 0. Inga nya källkodsfel hittades. TMX validerar med 48 495 poster. Nästa position 7358. Se `2026-11-29-reviewed-core-gap-0055-position-07238-07357.md`.

### Granskningslucka 56 · 2026-11-29

120 positioner (7358–7477): 54 direkta källmatchningar, 56 live-referenser och 10 historiska källvägar. En rad hade tidigare fullständig granskning. 12 Lokalise-ändringar sparades och API-återlästes, varav fyra retroaktiva poster för samma Bluetooth-källtexter. Referenser 56/56, platshållare 120/120, tomma mål 0. Energi-källtextfelet rapporterades i [issue #195323](https://github.com/home-assistant/core/issues/195323). TMX validerar med 48 549 poster. Nästa position 7478. Se `2026-11-29-reviewed-core-gap-0056-position-07358-07477.md`.

### Granskningslucka 57 · 2026-11-29

120 positioner (7478–7597): 59 direkta källmatchningar, 52 live-referenser och 9 historiska källvägar. 14 ändringar sparades och API-återlästes; referenser 52/52, platshållare 120/120, tomma mål 0. MariaDB Core-appterminologin uppdaterades. Källfelet i MariaDB-titeln rapporterades i [issue #195324](https://github.com/home-assistant/core/issues/195324). TMX validerar med 48 616 poster. Nästa position 7598. Se `2026-11-29-reviewed-core-gap-0057-position-07478-07597.md`.

### Granskningslucka 58 · 2026-11-29

120 positioner (7598–7717): 69 direkta källmatchningar och 33 vanliga live-referenser. Tolv Tuya-nycklar med ett extra kolon verifierades mot aktuella källvägar (7 direkt, 5 referenser). Fyra historiska KNX-/MET-poster matchar aktiva ägare; sex vägar behålls som historik. 34 ändringar sparades och API-återlästes. Platshållare 120/120, tomma mål 0. Källfelen i dKey och OTBR rapporterades i [#195325](https://github.com/home-assistant/core/issues/195325) och [#195326](https://github.com/home-assistant/core/issues/195326). TMX validerar med 48 702 poster. Nästa position 7718. Se `2026-11-29-reviewed-core-gap-0058-position-07598-07717.md`.

### Granskningslucka 59 · 2026-11-29

120 positioner (7718–7837): 56 direkta källmatchningar, 48 vanliga live-referenser, fyra nycklar med extra kolon som verifierats mot kanoniska källvägar samt åtta äldre Shelly-alias som synkats mot aktiva källägare. Fyra historiska rader saknar aktiv motsvarighet. 11 ändringar sparades och API-återlästes; referenser 51/51, platshållare 120/120, tomma mål 0. Fyra alarmtermer återanvände tidigare fullgranskning. TMX validerar med 48 773 poster. Nästa position 7838. Se `2026-11-29-reviewed-core-gap-0059-position-07718-07837.md`.

### Granskningslucka 60 · 2026-11-29

120 positioner (7838–7957): 56 direkta källmatchningar, 63 live-referenser och en äldre standby-nyckel som matchar gemensam aktiv ägare. 7 ändringar sparades och API-återlästes; referenser 63/63, platshållare 120/120, tomma mål 0. En tidigare fullgranskad rad återanvändes. TMX validerar med 48 828 poster. Nästa position 7958. Se `2026-11-29-reviewed-core-gap-0060-position-07838-07957.md`.


### Granskningslucka 61 · 2026-11-29

120 positioner (7958–8077): 69 direkta källmatchningar och 51 live-referenser. Tre termförbättringar sparades och API-återlästes; referenser 51/51, platshållare 120/120, tomma mål 0. `svlang` hittade inga skrivregelfel eller anglicismer. Hunspell kontrollerades; kvarvarande flaggningar är HA-termer/produktnamn. Inga källkodsfel hittades. TMX validerar med 48 928 poster. Nästa position 8078. Se `2026-11-29-reviewed-core-gap-0061-position-07958-08077.md`.


### Granskningslucka 62 · 2026-11-29

120 positioner (8078–8197): 90 direkta källmatchningar och 30 live-referenser. 34 direktmatchade rader hade redan fullgranskats. En terminologisk förbättring (`Firmware` → `Fast programvara`) sparades och API-återlästes. Referenser 30/30, platshållare 120/120, tomma mål 0. `svlang` utan skrivregelfel eller anglicismer. Inga källkodsfel hittades i dessa strängar. TMX validerar med 48 989 poster. Nästa position 8198. Se `2026-11-29-reviewed-core-gap-0062-position-08078-08197.md` och `-changes.json`.


### Granskningslucka 63 · 2026-11-29

120 positioner (8198–8317): 96 direkta källmatchningar, 21 live-referenser och tre historiska mired-nycklar som har ersatts med aktiva Kelvin-nycklar. 21/21 referenser verifierade; fyra tidigare fullgranskade poster återanvändes. Inga Lokalise-värden ändrades. Tomma mål 0, platshållare 120/120. `svlang` utan skrivregelfel eller anglicismer. Inga källkodsfel i dessa strängar. TMX validerar med 49 081 poster. Nästa position 8318. Se `2026-11-29-reviewed-core-gap-0063-position-08198-08317.md` och `-source-absent.json`.

### Granskningslucka 64 · 2026-11-29

120 positioner (8318–8437): 46 direkta källmatchningar, 68 live-referenser och sex äldre källvägar. De 68 referenserna verifierades mot aktiva ägare; fem historiska nycklar mappades till aktuella ägare, medan BMW Connected Drive är borttagen ur Core. Fyra Lokalise-ändringar sparades och API-återlästes. Tomma mål 0, platshållare 120/120. `svlang` utan skrivregelfel eller anglicismer. Inga källkodsfel hittades i dessa rader. TMX validerar med 49 133 poster. Nästa position 8438. Se `2026-11-29-reviewed-core-gap-0064-position-08318-08437.md` och `-changes.json`.

### Granskningslucka 65 · 2026-11-29

120 positioner (8438–8557): 31 direkta källmatchningar, 55 live-referenser och 34 äldre källvägar mappade till 29 aktuella ägare. Alla referenser och mappningar verifierades; tomma mål 0, platshållare 120/120. 11 texter sparades och API-återlästes. `svlang` utan skrivregelfel eller anglicismer. Reolinks engelska källfel lades till i PR #195329. Lokalise avvisade `is_reviewed` med 403 behörighetsfel. TMX validerar med 49 198 poster. Nästa position 8558. Se `2026-11-29-reviewed-core-gap-0065-position-08438-08557.md`.

### Senaste batch: 8558–8677

120 positioner granskades rad för rad: 65 aktuella källmatchningar, 16 live-referenser och 39 historiska källvägar. 37 texter sparades och API-återlästes; 16/16 referenser och 29/29 mappade ägare verifierades. Tomma mål 0, platshållare 120/120, tidigare granskade 0. `svlang` utan skrivregelfel eller anglicismer. Lokalise nekar statusändring med 403. TMX validerar med 137 poster. Nästa position: **8678**. Se `2026-11-29-reviewed-core-gap-0066-position-08558-08677.md`.

### Senaste batch: 8678–8797

120 positioner granskades rad för rad: 105 aktuella källmatchningar, fem live-referenser och tio historiska/omdöpta källvägar. Sex texter sparades och API-återlästes; 5/5 referenser verifierades. Tomma mål 0, platshållare 120/120, tidigare granskade 0. `svlang` utan skrivregelfel eller anglicismer. Lokalise nekar statusändring med 403. TMX validerar med 122 poster. Nästa position: **8798**. Se `2026-11-29-reviewed-core-gap-0067-position-08678-08797.md`.

### Senaste batch: 8798–8917

120 positioner granskades rad för rad: 116 aktuella källmatchningar, två live-referenser och två historiska NUT-nycklar. 20 texter sparades och API-återlästes; 2/2 referenser verifierades. Tomma mål 0, platshållare 120/120, tidigare granskade 0. `svlang` utan skrivregelfel eller anglicismer. Lokalise nekar statusändring med 403. TMX validerar med 121 poster. Nästa position: **8918**. Se `2026-11-29-reviewed-core-gap-0068-position-08798-08917.md`.

### Senaste batch: 8918–9037

120 positioner granskades rad för rad: 105 aktuella källmatchningar, fem live-referenser och tio historiska/omlagda källvägar. 25 texter sparades och API-återlästes; 5/5 referenser verifierades. Tomma mål 0, platshållare 120/120, tidigare granskade 0. `svlang` utan skrivregelfel eller anglicismer. Lokalise nekar statusändring med 403. TMX validerar med 121 poster. Nästa position: **9038**. Se `2026-11-29-reviewed-core-gap-0069-position-08918-09037.md`.

### Senaste batch: 9038–9157

120 positioner granskades: 107 aktuella källmatchningar, tre live-referenser och tio historiska Tractive/SMS-nycklar. 28 texter sparades och API-återlästes; 3/3 referenser verifierades. Tomma mål 0, platshållare 120/120, tidigare granskade 0. `svlang` utan skrivregelfel eller anglicismer. Lokalise nekar statusändring med 403. TMX validerar med 120 poster. Nästa position: **9158**. Se `2026-11-29-reviewed-core-gap-0070-position-09038-09157.md`.

### Senaste batch: 9158–9277

120 positioner granskades: 103 aktuella källmatchningar, 12 live-referenser och fem historiska nycklar utan exakt aktuell källväg. 44 texter sparades och API-återlästes; 12/12 referenser verifierades. Tomma mål 0, platshållare 120/120, tidigare granskade 0. `svlang` utan skrivregelfel eller anglicismer. Lokalise nekar statusändring med 403. TMX validerar med 119 poster. Nästa position: **9278**. Se `2026-11-29-reviewed-core-gap-0071-position-09158-09277.md`.

### Senaste batch: 9278–9397

120 positioner granskades mot Core `caed1d35c8939e89e5a4431cb4e0efb5429eefca`: 47 direkta källmatchningar, 46 referenser och 27 historiska/omlagda vägar. Alla 46 referenser verifierades; 14 vägar mappades till aktuella ägare och 13 AccuWeather-värden klassades som historiska. 13 textvärden sparades; 18 poster API-återlästes. Tomma mål 0, platshållaravvikelser 0, tidigare fullgranskade 0. `svlang` utan skrivregelfel eller anglicismer. Hunspell-träffarna var kodidentifierare, datumformat och en korrekt sammansättning. Lokalise nekar granskningsstatus med HTTP 403. TMX validerar med 104 poster. Nästa position: **9398**. Se `2026-11-29-reviewed-core-gap-0072-position-09278-09397.md`.

### Senaste batch: 9398–9517

120 positioner granskades mot Core `caed1d35c8939e89e5a4431cb4e0efb5429eefca`: 92 direkta källmatchningar, 22 referenser och 6 historiska/omlagda vägar. Alla 22 referenser verifierades; 1 väg mappades till aktuell ägare och 5 klassades som historiska/semantiska TM-träffar. 18 textvärden sparades och API-återlästes. Tomma mål 0, platshållaravvikelser 0, tidigare fullgranskade 0. `svlang` inga skrivregelfel; anglicismträff endast för produktnamnet Backup Gateway. Hunspell-träffar var kodidentifierare/platshållare och facktermer. Lokalise nekar granskningsstatus med HTTP 403. TMX validerar med 116 poster. Nästa position: **9518**. Se `2026-11-29-reviewed-core-gap-0073-position-09398-09517.md`.

### Batch 74: 9518–9637

120 positioner granskade mot Core `caed1d35c8939e89e5a4431cb4e0efb5429eefca`: 72 direkta källmatchningar, 40 referenser (26 unika ägare), 8 historiska källvägar redan noterade i full-core audit. Alla referenser och ägartexter verifierade. Två aktivt delade ägare och två referensrader rättades; API-återläsning bekräftade samtliga. Tomma mål 0, platshållaravvikelser 0. svlang utan fel/anglicismer; Hunspell-träffarna var `entity`/`name`. Lokalise is_reviewed nekad med HTTP 403. TMX validerad med 92 poster. Nästa position: **9638**. Se `2026-11-29-reviewed-core-gap-0074-position-09518-09637.md`.

### Batch 75: 9638–9757

120 positioner granskades mot Core `caed1d35c8939e89e5a4431cb4e0efb5429eefca`: 79 direkta källmatchningar, 30 referenser (21 unika live-ägare), 11 källvägar utan aktuellt blad. Samtliga 30 referenser verifierade. Alla 11 gamla vägar fanns i full-core saknadsrapporten 2026-11-25; 3 mappades till aktiva YouTube/gemensamma ägare, 8 historiska TM-poster. 21 textvärden sparades och API-återlästes; 4 var retroaktiva DSMR-fasrättningar. Tomma mål 0, platshållaravvikelser 0, tidigare radgranskade 0. svlang utan fel. Hunspellregressioner för spänningsdipp och rumsstorlek passerar; verktygsgrenen pushad utan extra release. Lokalise nekar `is_reviewed` med HTTP 403. TMX validerar med 111 poster. Nästa position: **9758**. Se `2026-11-29-reviewed-core-gap-0075-position-09638-09757.md`.

### Batch 76: 9758–9877

120 positioner granskade mot Core `caed1d35c8939e89e5a4431cb4e0efb5429eefca`: 25 direkta källmatchningar, 95 referensrader och 17 live-ägare; alla referenser verifierade. Tomma mål 0, platshållaravvikelser 0, pluralrader 0. 15 ändringar i intervallet samt 3 retroaktiva rättningar på dag 5 sparades/lästes tillbaka. Tolv äldre nycklar hittades; 11 tidigare förslag var redan sparade, en felaktig rekommendation om lättare regn ersattes. Hunspell kompletterades med väderkod och böjningar, utan ny release. Lokalise `is_reviewed`-flagga kan inte ändras (HTTP 403); textvärden sparade och återlästa. TMX validerad med 50267 poster. Nästa position **9878**. Se `2026-11-29-reviewed-core-gap-0076-position-09758-09877.md`.

### Batch 77: 9878–9997

120 rader granskade mot Core `caed1d35c8939e89e5a4431cb4e0efb5429eefca`: 92 direkta källmatchningar, 28 referenser och 21 ägare; alla referenser verifierade. Alla 120 täcktes av historiska sidor 494–500, och gamla granskningsnoteringar stämdes av mot stabil nyckelordning. Skillnader mot 2026-11-28-snapshoten: 22, varav 3 rättades i batch 76 och 19 sparades/lästes tillbaka i denna batch. Nederbördssensorernas namn preciserades utifrån enheterna mm respektive mm/h. Tomma mål, platshållaravvikelser, pluraler och svlang/Hunspell-fel: 0. TMX validerad med 50384 poster; 117 nya ID och 3 uppdaterade från batch 76. Nästa position **9998**. Se `2026-11-29-reviewed-core-gap-0077-position-09878-09997.md`.

### Batch 78: 9998–10117

120 rader återgranskade mot Core `caed1d35c8939e89e5a4431cb4e0efb5429eefca`; alla 120 finns i historiska sidor 500–506. 73 direkta källmatchningar, 45 live-referenser och 25 ägare; 45/45 referenser verifierade. Två äldre källvägar saknar aktiva blad och dokumenteras som uppföljning. Åtta översättningar rättades, sparades och API-återlästes: Roborock punktstädning, Yale radiosignalstörning, group maximum/variationsbredd, två multiprotokollmenyreferenser, YAML-plattformsvarning och YouTube-återautentisering. Tomma mål 0, pluraler 0, platshållaravvikelser 0. `svlang skrivregler` utan fel. Hunspell saknade det belagda ordet `arsin`; ordlista och regressionstest uppdaterade i gren `codex/ha-arsin-20261129` (`633bac0`), 19 tester passerade; ingen release skapades. TMX före batchen hade 50 384 poster, 14 batchnycklar var redan representerade (2 inaktuella), 106 läggs till. TMX validerad med 50 490 poster; 106 nya poster och 14 uppdaterade. Nästa position **10118**. Se `Lokalise/{prefix}.md`.

### Batch 79: 10118–10237

120 rader granskade mot aktuell Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; samtliga fanns i tidigare rapportsidor. 104 direkta källnycklar, 9 referenser med livehämtade ägare och 7 äldre källvägar utan lokalt blad (uppföljning dokumenterad). 22 ändringar sparades och API-återlästes: AirQ fosfin/silan, AdGuard bearbetningstid, Airthings BLE radonmedelvärden/status, BAF rörelsedetektering och värmeassistans, ESPHome tillåtelsemeddelanden och EasyEnergy-prisetiketter. Fyra ytterligare ändringar gjordes efter Hunspell-granskning: `metantiol`, BAF-värmeassistans och `Varmare ljus vid dimring`. Tomma 0, pluraler 0, platshållaravvikelser 0; alla 120 hade tidigare rapporttäckning. TMX validerad med 50610 poster; 3 nya, 117 befintliga enheter uppdaterade/återverifierade. Nästa position **10238**. Se `Lokalise/2026-11-29-reviewed-core-gap-0079-position-10118-10237.md` och JSON-underlagen.

### Batch 80: 10238–10357

120 rader återgranskade mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; alla fanns i tidigare sidorapporter. 85 direkta källnycklar, 5 verifierade referenser och 30 äldre BMW Connected Drive-nycklar utan aktiva entitetstexter eftersom integrationen tagits bort. 25 ändringar sparades och API-återlästes: EasyEnergy-priser, Dormakaba hakregel, Environment Canada-vädertermer/Humidex, EDL21-mätarnamn och Dremel temperaturmål. Platshållare 120/120; tomma 0; pluraler 0. `svlang` utan fynd; Hunspell 20 tester passerar (gren `codex/ha-core-terms-20261129`, commit `1d5fdaf`). TMX validerad med 50730 unika enheter, 120 nya och 0 uppdaterade. Nästa position **10358**. Se `Lokalise/2026-11-29-reviewed-core-gap-0080-position-10238-10357.md` och JSON-underlagen.

### Batch 81: 10358–10477

120 rader återgranskade mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; alla hade historisk rapporttäckning. 104 direkta källnycklar, 8/8 live-verifierade referensrader, och åtta äldre vägar: en EufyLife-viktpost mappad till gemensam aktiv ägare; sex Flipr- och en Flick Electric-post kommer från borttagna integrationer. Åtta unika värden korrigerades; nio API-skrivningar och återläsningar gjordes, inklusive en språkförfining av samma SwitchBot-nyckel: EnergyZero timpriser, Eufy vikt, SwitchBot Bot-läge och Litter-Robot-portionsstorlek/väntetid. Platshållare 120/120; tomma 0; pluraler 0. `svlang` utan fynd; Hunspell 20 tester passerar (gren `codex/ha-core-terms-20261129`, commit `1d5fdaf`). TMX validerad med 50850 enheter, 120 nya. Nästa position **10478**. Se `Lokalise/2026-11-29-reviewed-core-gap-0081-position-10358-10477.md` och JSON-underlagen.

### Batch 82: 10478–10597 (backfill)

120 rader granskade mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; alla hade historisk rapporttäckning. 99 direkta nycklar, 16/16 liveverifierade referenser och fem äldre källpaths mappade till aktuella generella ägare eller ersatta config-fält. Tre ändringar sparades och återlästes: Flume aktuellt flöde, månadsperiodens etikett och LOQED:s länkade instruktion. Platshållare 120/120, tomma mål 0, pluraler 0. `svlang` utan fynd; Hunspell-regressioner 20/20. TMX 51211 poster, 0 nya och 120 uppdaterade. Nästa position **10598**. Se `2026-11-29-reviewed-core-gap-0082-position-10478-10597.md` och JSON-underlagen.

### Batch 83: 10598–10717

120 rader livegranskade mot aktuell Core; manifestets fullständiga nycklar motsvarar positionerna 10598–10717. Åtta rättningar sparades och återlästes. TMX validerad med 50970 poster. Se `2026-11-29-reviewed-core-gap-0083-position-10598-10717.md`.

### Batch 84: 10718–10837

120 rader livegranskade mot aktuell Core; manifestets fullständiga nycklar motsvarar positionerna 10718–10837. 29 ändringar och en LIFX-referensägare sparades och återlästes. TMX validerad med 51091 poster. Se `2026-11-29-reviewed-core-gap-0084-position-10718-10837.md`. Nästa position **10838**.

### Batch 85: 10838–10957

120 rader återgranskade mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 109 direkta källnycklar, 8/8 liveverifierade referenser och tre historiska källpaths mappade till aktiva ägare. 28 strängar rättades, sparades och API-återlästes: RDW-fordonstermer, vindkyla, RainMachine-begränsningar och pulser, PVOutput specifik produktion samt Plugwise tariffperioder och wattmätningar. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd; Hunspell 20/20 tester och inga oerkända svenska ord efter att `aviseringstagg`, `PM5`, `Transmogrifier` och läckagepulsböjningar lagts till (gren `codex/ha-core-terms-20261129`, commit `c5ecc92`). TMX 51331 poster, 120 nya, 0 uppdaterade/återverifierade. Nästa position **10958**. Se `2026-11-29-reviewed-core-gap-0085-position-10838-10957.md` och JSON-underlagen.

### Batch 86: 10958–11077

120 rader återgranskade mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 67 direkta källnycklar, 2/2 liveverifierade referenser och 51 äldre källpaths mappade till aktiva sensor-/SQL-/Sensibo-ägare. 14 ändringar sparades och API-återlästes: Plugwise låg-/högpristid, effekt-/gas-/nettomätvärden, Sensibo Climate React och AirQ samt Slack sluttid för Stör ej. Två gamla SQL-beskrivningar skiljer sig från aktiva ägare och dokumenteras som historiska alias. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd; Hunspell 20/20 och inga okända svenska ord (gren `codex/ha-core-terms-20261129`, commit `7530500`). TMX 51440 poster, 109 nya, 11 uppdaterade. Nästa position **11078**. Se `2026-11-29-reviewed-core-gap-0086-position-10958-11077.md` och JSON-underlagen.

### Batch 87: 11078–11197

120 rader hämtades på nytt från Lokalise och granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och historik. 99 direkta källmatchningar, 3 liveverifierade referenser; 14 föråldrade sökvägar mappade till aktiva ägare, fyra saknar exakt aktiv motsvarighet och är dokumenterade. 21 ändringar i intervallet samt en relaterad aktiv Ring-ägare sparades och återlästes. Rättelser omfattar Roborock-feltexter, Starlink-alarmer och mätetiketter, historiska Ring-etiketter samt CSS-färgnamn. `svlang` utan fynd; Hunspell 20/20 tester, inga oerkända målord. Ny Hunspell-vokabulär pushad (`d94ae5a`), ingen release. TMX 51559 poster; 0 nya och 121 uppdaterade/återverifierade. Nästa position **11198**. Se `2026-11-29-reviewed-core-gap-0087-position-11078-11197.md` och dess JSON-audit.

### Batch 88: 11198–11317

120 rader granskade mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter; 120/120 är direkta aktuella källmatchningar. 25 översättningar sparades och API-återlästes. Färgnamnen har stämts av mot granskad Inkscape-palett och Svensk-FOSS-termbank; bland annat enhetliggjordes cyan/turkos och `medium`-formerna till `mellan`. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd; Hunspell 20/20 tester och inga okända ord. Nya ordlistetermer pushade (`c1d2c0c`), ingen release. TMX 51679 poster, 120 nya, 0 uppdaterade/återverifierade. Nästa position **11318**. Se `2026-11-29-reviewed-core-gap-0088-position-11198-11317.md` och JSON-underlagen.

### Batch 89: 11318–11437

120 rader återgranskade mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter; 53 direkta källmatchningar, 55 referensrader och 12 historiska källvägar utan aktivt blad. Alla 120 hade rapporttäckning. 55/55 referensrader matchar efter återläsning sina 29 liveägare. 20 Lokalise-rader ändrades (16 direkta API-skrivningar inklusive sex gemensamma ägare; tio referensvärden uppdaterades när ägarna ändrades), och varje påverkat värde verifierades. Rättningar omfattar färgnamnet Teal, delade ljusfält (HS/XY/flash/övergång), kelvinstavning, Ukraina-larmtyper samt Rainforest Eagle-prisetiketten; mireds- och borttagna JuiceNet-sökvägar dokumenterades utan felaktig mappning. Tomma 0, platshållaravvikelser 0, pluraler 0. `svlang` utan fynd; Hunspell inga okända måltermer. `arsin` finns redan i ordlistan efter tidigare korrigering; inga nya ord krävdes i denna batch. TMX innehåller 51 801 poster, 122 nya och 5 uppdaterade/återverifierade; alla fyra speglar har SHA-256 `b48b1242664929534a97a71e4a4055d5f9310aba0127fbc050b0f57e43ed73bb`. TMX-validerarens kompatibilitet med historiska `review-status` och äldre statusnamn rättades; riktade tester 12/12 och hela TMX validerad. Nästa position **11438**. Se `2026-11-29-reviewed-core-gap-0089-position-11318-11437.md` och tillhörande JSON-underlag.

### Batch 90: 11438–11557

120 rader återgranskade mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 107 direkta källmatchningar, 10 referensrader, 3 historiska källvägar utan aktivt blad; 120/120 har tidigare rapporttäckning. Samtliga referenser matchar sina 6 ägare. 14 texter i intervallet ändrades och återlästes (13 API-skrivningar samt en referensrad som följde ägarändringen). Rättningar omfattar nummerentitetens beskrivning, MP4-formatet, bildtagning, AdGuard-prenumerationer och AfterShip/transportörskod. Källanmärkning: HA:s AfterShip-strängar använder varumärkesstavningen `Aftership`; avvikelsen dokumenterades. Hunspell och `svlang` utan fynd; ordlistan behövde inga nya ord. Tomma mål 0, pluraler 0, platshållaravvikelser 0. TMX innehåller 51 919 poster, 118 nya och 5 uppdaterade/återverifierade; alla fyra speglar har SHA-256 `da15669b540ddc8c139f36b5ee0e2389d2cc6aab3bc0882f8d14dd992e7d90de`. Nästa position **11558**. Se `2026-11-29-reviewed-core-gap-0090-position-11438-11557.md` och batchens JSON-underlag.


### Batch 91: 11558–11677

120 rader återgranskade mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 76 direkta källmatchningar, 28 referensrader och 16 historiska AmbiClimate-vägar utan aktivt blad. Alla 120 har rapporttäckning; 28/28 referenser matchar 10 liveägare. 23 svenska värden ändrades (21 API-skrivningar samt två länkade värden) och återlästes. Ändringar omfattar AlarmDecoder-knappsekvenser, AmbiClimate-återkoppling/temperaturenhet, Amcrest PTZ-förinställda positioner och rundtur samt Blackbird-källbyte. Tomma mål 0, pluraler 0, platshållaravvikelser 0. `svlang` och Hunspell utan fynd; inga nya ord eller release behövdes. TMX innehåller 52 036 poster, 117 nya och 6 uppdaterade/återverifierade; alla fyra speglar har SHA-256 `9725e40e30c911f0b8d97aed38a39a6c5345205f60fedc815db6c16c8de96340`. Nästa position **11678**. Se `2026-11-29-reviewed-core-gap-0091-position-11558-11677.md` och batchens JSON-underlag.

### Batch 92: 11678–11797

120 rader hämtades och granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 81 direkta källmatchningar, 15 aliasreferenser och 24 äldre poster utan aktuell källväg. Alla 24 historiska rader är tidigare rapporterade. 66 aktuella strängar ändrades och API-lästes tillbaka; resterande 30 aktiva värden behölls. Alla 15 referenskanter matchar livekällor och svenska ägare. Tomma mål 0, platshållaravvikelser 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` utan fynd. `kontrollpanelsvy` lades till i båda Hunspell-ordböckerna och regressionstester; 20/20 tester passerade. TMX innehåller 52 154 poster; 120 tillägg/uppdateringar för batchen; de fyra speglarna är byteidentiska (`29d80006f33c5ecf8a7c8da40f66e21576c92dbc1eb61249473fa3113866ca0f`). Nästa position **11798**. Se `2026-11-29-reviewed-core-gap-0092-position-11678-11797.md` och batchens JSON-underlag.

### Batch 93: 11798–11917

120 rader hämtades och granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 100 direkta källmatchningar, fem referensrader och 15 historiska nycklar utan aktuell källväg. Alla 120 har tidigare rapporttäckning. 13 aktuella översättningar ändrades och API-lästes tillbaka; 92 aktiva värden behölls. Alla fem referenskanter matchar nio liveägare. Tomma mål 0, platshållaravvikelser 0, pluralposter 0. `svlang` utan skrivregelfel eller anglicismer. Hunspell-sv fick `equalizer`, `equalizern`, produktnamnet `Audyssey` och regressioner efter att svenskt Spotify-stöd belagt ordformen; 20/20 tester passerade. `device_tracker.see`-beskrivning och tjänstenamn klargjordes; källan markerar tjänsten som utfasad från Core 2027.5. TMX innehåller 52 272 poster; batchmanifest innehåller 120 positioner och validerar; fyra speglar byteidentiska med SHA-256 `082c6973b3818cb15be7bda2ddf57aede9c93552bb7ead19ee43412d2830f9ab`. Nästa position **11918**. Se `2026-11-29-reviewed-core-gap-0093-position-11798-11917.md` och JSON-underlagen.

### Batch 94: 11918–12037

120 rader livegranskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 110 direkta källmatchningar, sex referensrader och fyra historiska nycklar utan aktuell källväg. Alla positioner var tidigare dokumenterade. 38 aktuella översättningar ändrades och API-lästes tillbaka; 78 verifierades oförändrade. Alla sex referenskanter matchar elva liveägare. Platshållare 120/120, tomma 0, pluraler 0. Rättelser omfattar kalenderns exklusiva slutdatum, ecobee-semesterlägen och deras fält, Elgato-lampidentifiering, ELK M1 instant-larm utan inpasseringsfördröjning samt textlängd och tidsgräns. `svlang` utan skrivregelfel/anglicismer. Hunspell-sv fick `equalizer`/`equalizern`, Audyssey, Elgato, ecobee, `förbikopplingen` och regressioner; 20/20 tester passerade. TMX innehåller 52 391 poster; batchmanifestet innehåller 120 positioner; fyra speglar byteidentiska med SHA-256 `304c89a60e0beac4c069988d9c0dcc3e7c6089528d37945f6f84464f36727ac5`. Nästa position **12038**. Se `2026-11-29-reviewed-core-gap-0094-position-11918-12037.md` och JSON-underlagen.

### Batch 95: 12038–12157

120 rader livegranskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 87 direkta aktuella källmatchningar, sju referensrader och 26 historiska nycklar utan aktuell källväg. Alla 120 hade tidigare rapporttäckning. 28 aktuella översättningar ändrades och API-lästes tillbaka; 66 aktuella värden behölls. Samtliga sju referenskanter matchar 13 liveägare. Platshållare 120/120, tomma mål 0, pluraler 0. `svlang` utan skrivregelfel och anglicismer. Hunspell-sv fick `frasnummer`, `knappsekvens`, `larmknappsekvens`, `förbikopplar` och produkt-/programnamnen Facebox, Evohome och FFmpeg med regressioner; testerna passerade 20/20. Evohome setpoint harmoniserades som börvärde enligt HA-TM. TMX innehåller 52 511 poster; fyra speglar byteidentiska med SHA-256 `08eac85ddfca25a4841b706098d7b3d1dc9febc434e0f60f76646d545f687e73`. Nästa position **12158**. Se `2026-11-29-reviewed-core-gap-0095-position-12038-12157.md` och batchens JSON-underlag.

### Batch 96: 12158–12277

120 rader livegranskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 91 direkta matchningar, elva referensrader och 18 äldre nycklar utan aktuell källväg; alla 18 hade tidigare rapporttäckning. Tre direkta aktuella rader saknade tidigare fullnyckelrapport. 19 översättningar ändrades och API-lästes tillbaka; 83 aktuella värden behölls. Alla elva referenskanter matchar live mot 20 mål. Platshållare 120/120, tomma 0, pluraler 0. LCN-källkoden bekräftar att regulatorn låser börvärden och att tidsbegränsad knapplåsning bara fungerar för tabell A; etiketterna justerades därefter. `svlang` utan fel. Hunspell-sv fick `låstid`/`låstiden` och protokollnamnet PCK med regressioner; 20/20 tester passerade. TMX innehåller 52 626 poster, fyra kopior byteidentiska med SHA-256 `d6ebf53bbeb3b124f87fc8af83262b1c4db01219cc08ee5bb1acdf6da7a81e43`. Nästa position **12278**. Se `2026-11-29-reviewed-core-gap-0096-position-12158-12277.md` och JSON-underlagen.


### Batch 97: 12278–12397

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 96 direkta källmatchningar, 14 referenser och 10 historiska LCN-adressnycklar utan aktiv källväg. Alla tio är upptagna i full-core missing-audit från 2026-11-25; totalt 15/120 hade tidigare fullnyckelrapport. 24 översättningar ändrades och API-lästes tillbaka; 86 aktuella värden behölls. Alla 14 referenser matchar sina 10 ägare. Platshållare 120/120, tomma mål 0, pluraler 0. `svlang` utan skrivregelfel eller anglicismer. Hunspell-sv fick relätillstånds-/pulseringstermer, HEV-former och LIFX-modell-/effektnamn med regressioner; 20/20 tester passerade. TMX innehåller 52 720 poster, 94 nya och 26 uppdaterade/återverifierade poster; rapport, manifest och QA-underlag finns i `2026-11-29-reviewed-core-gap-0097-position-12278-12397.md` och sidofilerna. Nästa position **12398**.


### Batch 98: 12398–12517

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 62 direkta källmatchningar, fyra referenser och 54 äldre poster utan aktiv källväg. Alla 54 saknade källvägar var tidigare rapporterade. 16 aktiva strängar i intervallet ändrades och API-lästes tillbaka. Även local_file-ägaren utanför intervallet korrigerades retroaktivt; dess alias uppdaterades, och dessutom synkades MinIO:s delade bucket-alias; totalt ändrades 18 synliga strängar och 48 aktiva batchvärden behölls. Alla fyra referenser matchar sina ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd; Hunspell 20/20 tester, inga saknade svenska måltermer (två identifierarfragment undantagna). Hunspell-termer pushade (`8211ec0`), ingen release. TMX 52808 poster; 88 nya och 33 uppdaterade/återverifierade. Fyra speglar SHA-256 `11b7425f85baa51f5ed2ef9c5347c8f23525280701340940d797b48f38a7b45d`. Nästa position **12518**. Se `2026-11-29-reviewed-core-gap-0098-position-12398-12517.md` och underlagen.


### Batch 99: 12518–12637

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 99 direkta källmatchningar, 17 referenser och fyra historiska Modbus-nycklar utan aktiv källväg. Alla fyra var tidigare rapporterade. 34 strängar ändrades och API-lästes tillbaka; 82 aktiva värden behölls. Alla 17 alias matchar sina 14 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd. Hunspell-sv-termer uppdaterade, 20/20 tester. Ingen release. TMX 52899 poster; 91 nya och 29 uppdaterade/återverifierade. Fyra speglar SHA-256 `d2fb690c36bbdd509577ed3266a03e90c43b125413d9632c74394befece8f825`. Nästa position **12638**. Se `2026-11-29-reviewed-core-gap-0099-position-12518-12637.md` och underlagen.


### Batch 100: 12638–12757

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 104 direkta källmatchningar, 16 referenser och inga historiska saknade källvägar. 21 strängar ändrades och API-lästes tillbaka; 99 aktiva värden behölls. Alla 16 alias matchar sina 10 ägare. Platshållare 120/120, tomma 0, pluraler 0. Hunspell-SV kompletterades med saknade svenska former och produktnamn, 20/20 tester. Commit `418f2a0`; ingen release. svlang utan fynd. TMX 52991 poster; 92 nya och 28 uppdaterade/återverifierade. Fyra speglar SHA-256 `9f54ffd337c2d5decf5bcc8adf7fdf6bec020915b358e99b33ddec7394408a7b`. Nästa position **12758**. Se `2026-11-29-reviewed-core-gap-0100-position-12638-12757.md` och underlagen.


### Batch 101: 12758–12877

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 94 direkta källmatchningar, 24 referenser, två historiska Plex-nycklar utan aktiv källväg. 34 aktiva Profiler-rader och de två Plex-raderna hade tidigare fullnyckelrapporter och kontrollerades utan dubbelarbete. 22 översättningar ändrades och API-lästes tillbaka; 96 aktiva värden behölls. Alla 24 alias matchar sina sju ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd. Hunspell-SV kompletterades med saknade ord, 20/20 tester; commit `58c4c0f`. TMX-appendverktyget rättades efter en upptäckt dublettbugg; 27/27 tester och commit `eb24e7ba`. Ingen release. TMX 53056 poster; 65 nya och 55 uppdaterade/återverifierade. Fyra speglar SHA-256 `ce4073d5638ab72d9baee47f512de09aede869e0ff812efd38aaf1fa105cecab`. Nästa position **12878**. Se `2026-11-29-reviewed-core-gap-0101-position-12758-12877.md` och underlagen.


### Batch 102: 12878–12997

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 104 direkta källmatchningar, 10 referenser och sex historiska Rain Bird-nycklar utan aktiv källväg. Sex Rain Bird-poster och två Python Script-poster hade tidigare fullnyckelrapporter. 23 ändringar sparades och API-lästes tillbaka; 91 aktiva värden behölls. Alla 10 alias matchar sina fyra ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd. Hunspell-SV kompletterades med Rain Bird, QVR, hydrologi-, enhets- och väderdatatermer; 20 tester/323 delkontroller, commit `c015ca6`. TMX-appenderns dubblettbugg rättad i `eb24e7ba`, 27 tester. TMX 53154 poster; 98 nya och 22 uppdaterade/återverifierade. Fyra speglar SHA-256 `39327afad72aed96330b43e449a69bd84c01915531a996882f562ad88f1b6a37`. Uppföljning: kontrollera RainMachine-appens exakta menyväg `Settings > Weather > Developer`. Nästa position **12998**. Se `2026-12-01-reviewed-core-gap-0102-position-12878-12997.md` och underlagen.


### Batch 103: 12998–13117

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 101 direkta källmatchningar, fem referenser och 14 historiska nycklar utan aktiv källväg. Samtliga 14 inaktiva och tre aktiva poster fanns i tidigare rapporter. 38 ändringar sparades och API-lästes tillbaka; 68 aktiva värden behölls. Alla fem alias matchar sina tre ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd. Hunspell-SV kompletterades med HVAC, RFLink, ScreenLogic, Sensibo, Remember The Milk och verifierade sammansättningar; 20 tester passerade, commit `45f8a26`. TMX-appenderns dubblettbugg rättad i `eb24e7ba`, 27 tester. TMX 53248 poster; 94 nya och 26 uppdaterade/återverifierade. Fyra speglar SHA-256 `f1c15608ffdeda6c20e19e86235f35962aa3558fadde8c64496d36848fe653f0`. Uppföljning: kontrollera RainMachine-appens exakta menyväg `Settings > Weather > Developer` mot enheten. Nästa position **13118**. Se `2026-12-01-reviewed-core-gap-0103-position-12998-13117.md` och underlagen.


### Batch 104: 13118–13237

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 76 direkta källmatchningar, sju referenser och 37 historiska nycklar utan aktiv källväg. Alla 37 inaktiva poster fanns i tidigare rapporter. 46 ändringar sparades och API-lästes tillbaka; 37 aktiva värden behölls. Alla sju alias matchar sina fyra ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd. Hunspell-SV har inga okända svenska målord efter ordlistekomplettering i föregående batch; 20 tester passerade, commit `45f8a26`. TMX-appenderns dubblettbugg rättad i `eb24e7ba`, 27 tester. TMX 53340 poster; 92 nya och 28 uppdaterade/återverifierade. Fyra speglar SHA-256 `917dbea8ed7ef727923c5d1429a151e50d824054c5cbfe037a95a78784d8485d`. Uppföljning: kontrollera RainMachine-appens exakta menyväg `Settings > Weather > Developer` mot enheten. Nästa position **13238**. Se `2026-12-01-reviewed-core-gap-0104-position-13118-13237.md` och underlagen.



### Batch 105: 13238–13357

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 102 direkta källmatchningar, 13 referenser och fem historiska nycklar utan aktiv källväg. De fem inaktiva nycklarna och fyra aktiva Streamlabs Water-nycklarna fanns i tidigare rapporter. 49 ändringar sparades och API-lästes tillbaka; 66 aktiva värden behölls. Alla 13 alias matchar sina 11 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd. Hunspell-SV kompletterades med JSON-RPC, OBD, Squeezebox, StarLine, Streamlabs och mediaspelarentitet-sammansättningar; 20 tester passerade, commit `7010d5c`. Endast API-identifikatorerna p0/p1/pN och kodfragmenten query/result flaggas. TMX-appenderns dubblettbugg rättad i `eb24e7ba`, 27 tester. TMX 53422 poster; 0 nya och 120 uppdaterade/återverifierade. Fyra speglar SHA-256 `dc9a541476080f1fd2b3f34c51bf4f18455592b2395f2490a26acb5c5ebec39e`. Uppföljning: kontrollera RainMachine-appens exakta menyväg `Settings > Weather > Developer` mot enheten. Nästa position **13358**. Se `2026-12-01-reviewed-core-gap-0105-position-13238-13357.md` och underlagen.


### Batch 106: 13358–13477

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 94 direkta källmatchningar, 22 referenser och fyra historiska nycklar utan aktiv källväg. Alla fyra historiska nycklarna fanns i tidigare rapporter. 28 ändringar sparades och API-lästes tillbaka; 88 aktiva värden behölls. Alla 22 alias matchar sina 16 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan fynd. Hunspell-SV kompletterades med Wake-on-LAN, webOS, WeMo, WeMo-luftfuktare, utlösarindex och utlösarregler; 20 tester passerade, commit `3391bc2`. Endast knapp-ID:n och ord som ingår i URL-platshållare flaggas. TMX-appenderns dubblettbugg rättad i `eb24e7ba`, 27 tester. TMX 53510 poster; 88 nya och 32 uppdaterade/återverifierade. Fyra speglar SHA-256 `44be548b4e77c865f0d3da652a3039601bc829b101dfd3a9d6cf0215685ca74f`. Uppföljning: kontrollera RainMachine-appens exakta menyväg `Settings > Weather > Developer` mot enheten. Nästa position **13478**. Se `2026-12-01-reviewed-core-gap-0106-position-13358-13477.md` och underlagen.


### Batch 107: 13478–13597

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 86 direkta källmatchningar, åtta referenser och 26 historiska nycklar utan aktiv källväg. Samtliga 26 saknade källnycklar fanns i tidigare rapporter. 10 ändringar sparades och API-lästes tillbaka; 84 aktiva värden behölls. Alla åtta alias matchar sina åtta ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan skrivregelfel eller svengelska; naturlighet 10,0/10. Hunspell-SV: inga svenska målord saknas; 20 tester passerade, commit `3391bc2`. Återstående flaggor är EYECARE SMART LAMP 2, Yamaha-scenetiketter och API-/knappidentifierare. TMX 53584 poster; 74 nya och 46 uppdaterade/återverifierade; SHA-256 `1bc5a5897676321c3f658ed9d204ac2507f53c94ba1850ad2efa54a02598b1f3`. Nästa position **13598**. Se `2026-12-01-reviewed-core-gap-0107-position-13478-13597.md` och underlagen.


### Batch 108: 13598–13717

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 91 direkta källmatchningar, 25 referenser och fyra historiska nycklar utan aktiv källväg. Alla fyra historiska källnycklarna var tidigare rapporterade; sex aktiva nycklar hade också tidigare fullnyckelgranskats. 8 ändringar sparades och API-lästes tillbaka; 108 aktiva värden behölls. Alla 25 alias matchar sina 19 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan skrivregelfel eller svengelska; naturlighet 10,0/10. Hunspell-SV kompletterades med ZoneMinder-körläge, Tado-boostläge och Telegram-termer för callback-data och inline-tangentbord; 20 tester passerade, commit `e18dffe`. TMX 53679 poster; 95 nya och 25 uppdaterade/återverifierade; SHA-256 `69eeee4f10b527fbddfe70fe29622d4880520422aec2fd84eaaa292e2d1445a7`. Nästa position **13718**. Se `2026-12-01-reviewed-core-gap-0108-position-13598-13717.md` och underlagen.


### Batch 109: 13718–13837

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 42 direkta källmatchningar, 62 referenser och 16 historiska nycklar utan aktiv källväg. Samtliga 16 historiska nycklar fanns i tidigare rapporter; 18 aktiva nycklar hade också tidigare fullnyckelgranskats. Fem värden i intervallet ändrades och API-lästes tillbaka, varav fyra referenser synkades automatiskt. En ägarsträng utanför intervallet uppdaterades och ingår i TMX. 99 aktiva värden behölls. Alla 62 alias matchar sina 26 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan skrivregelfel eller svengelska; naturlighet 10,0/10. Hunspell-SV kompletterades med Bearer-token och böjningar av förgodkänd; 20 tester passerade, commit `c86ade1`. TMX 53776 poster; 97 nya och 24 uppdaterade/återverifierade. SHA-256 `15d7fdf39710328c8210e14e1f30adf5921ecf3ca2d62002538c1785aa918ad3`. RainMachine-menyn Settings > Weather > Developer kvarstår som enhetsuppföljning. Nästa position **13838**. Se `2026-12-01-reviewed-core-gap-0109-position-13718-13837.md` och underlagen.


### Batch 110: 13838–13957

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 37 direkta källmatchningar, 63 referenser och 20 historiska nycklar utan aktiv källväg. Alla 20 historiska källnycklar var tidigare rapporterade; fem aktiva nycklar hade också tidigare granskats. Alla 100 aktiva värden behölls; inga ändringar behövdes. Alla 63 alias matchar sina 21 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan skrivregelfel eller svengelska; naturlighet 10,0/10. Hunspell-SV kompletterades med Meddelandetagg och böjningar; 20 tester passerade, commit `545e56d`. TMX 53870 poster; 0 nya och 120 uppdaterade/återverifierade. SHA-256 `25fb53a7e14bdcd6f61cd95b06f447cbb636f5ad748cfa686dc7299f88e436ef`. Nästa position **13958**. Se `2026-12-01-reviewed-core-gap-0110-position-13838-13957.md` och underlagen.


### Batch 111: 13958–14077

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 103 direkta källmatchningar, 13 referenser och fyra historiska nycklar utan aktiv källväg. Alla fyra historiska nycklar fanns i tidigare rapporter; två aktiva nycklar hade också tidigare granskats. Tio ändringar sparades och API-lästes tillbaka; 106 av 116 aktiva värden behölls. Alla 13 alias matchar sina åtta ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang skrivregler` och `svlang svengelska` utan fynd; naturlighetspoäng 10,0/10. Hunspell-SV kompletterades med Base64, Toon, Toon-display och ljusstyrkeintervall; 20 tester passerade, commit `5fee1ec`. Kvarvarande stavningsflaggor gäller UTC-interpunktion och datumformat. TMX 53961 poster; 91 nya och 29 uppdaterade/återverifierade. SHA-256 `0366a260794e61f2799aa28cbdced0e40be3919de733eef3edae9d75ace1a4ec`. Nästa position **14078**. Se `2026-12-01-reviewed-core-gap-0111-position-13958-14077.md` och underlagen.


### Batch 112: 14078–14197

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 93 direkta källmatchningar, 15 referenser och 12 poster utan aktiv källväg. Tio historiska nycklar fanns i tidigare rapporter; två äldre UPB-nycklar mappades till redan granskade aktiva `blink_rate`-nycklar. En aktiv nyckel hade tidigare fullnyckelgranskats. Tolv ändringar sparades och API-lästes tillbaka; 96 av 108 aktiva värden behölls. Alla 15 alias matchar sina elva ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang skrivregler` och `svlang svengelska` utan fynd; naturlighetspoäng 10,0/10. Hunspell-SV kompletterades med autolåsning och Core-termerna NVR, Lockguard, Protect-instans, SmartCam, UPB-scen, VelbusLink, ViCare-läge, Viessmann och Vizio; 20 tester passerade, commit `5caac21`. Kvarvarande Hunspell-flaggor gäller kodidentifierare, engelska UI-termer och modellbeteckningar. TMX 54036 poster; 75 nya och 45 uppdaterade/återverifierade. SHA-256 `da792f87b22174fc1c03c0448b6e11bbb509dbacb558200e1c1b1329923342ec`. Nästa position **14198**. Se `2026-12-01-reviewed-core-gap-0112-position-14078-14197.md` och underlagen.


### Batch 113: 14198–14317

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 84 direkta källmatchningar, 12 referenser och 24 historiska nycklar utan aktiv källväg. Samtliga 24 historiska poster fanns i tidigare rapporter; 27 poster hade tidigare rapportspår totalt. Av 96 aktiva poster var 93 nygranskade och tre tidigare granskade. Tretton ändringar inom intervallet samt en Guardian-referensägarändring sparades och API-lästes tillbaka. Alla 12 referenser stämmer med sina tio ägare; Guardian-ägaren synkade tre alias. Platshållare 120/120, tomma 0, pluraler 0. `svlang` naturlighet 10,0/10 och inga skrivregelfel; `Sheets` var en frekvensvarning för produktnamnet. Hunspell kompletterades med `Mail` för Google Mail i båda ordböckerna; 20 tester passerade. TMX 54130 poster; 94 nya och 27 uppdaterade/återverifierade. SHA-256 `6b0f0c1cfef74c26a02088ebf958583a0b7806b660a52e07877de6942242cfb9`. Nästa position **14318**. Se `2026-12-01-reviewed-core-gap-0113-position-14198-14317.md` och underlagen.


### Batch 114: 14318–14437

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 55 direkta källmatchningar, 7 referenser och 58 historiska nycklar utan aktiv källväg. Samtliga 58 fanns i tidigare rapporter. Alla 62 aktiva strängar är nygranskade. Två CEC-fältnamn sparades och API-lästes tillbaka; 60 aktiva texter behölls. Alla sju alias matchar sina sju ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` naturlighet 10,0/10 och inga skrivregelfel. Hunspell-SV kompletterades med Harmony, HEOS-kontoböjningar, råkommando, boostperiod och boostfunktion med böjningar; 20 tester passerade, senaste commit `58b716d`. Källvärdet `0x10` är kodliteral och exkluderas från ordlistan. TMX 54223 poster; 93 nya och 27 uppdaterade/återverifierade. SHA-256 `de67eb85cfe6af6622269945499da9e7d329075b64459f872003ee6f0f0c545a`. Nästa position **14438**. Se `2026-12-01-reviewed-core-gap-0114-position-14318-14437.md` och underlagen.


### Batch 115: 14438–14557

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 95 direkta källmatchningar, 19 referenser och 6 historiska nycklar utan aktiv källväg. Alla sex historiska poster fanns i tidigare rapporter; 16 poster hade tidigare rapportspår totalt. Av 114 aktiva strängar hade 104 inte granskats tidigare och 10 fanns i tidigare rapporter. Tolv ändringar sparades och API-lästes tillbaka; HomeMatic-kanalens referensägartext uppdaterades också. Samtliga 19 referenser stämmer efter kontroll mot sina 13 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` naturlighet 10,0/10 och inga skrivregelfel. Hunspell-SV kompletterades med HAP/SGTIN, HAP-konfiguration, BidCoS-RF, CCU, Homegear, XML-RPC och klimatprofilsindex; 20 tester passerade, commit `c27b67b`. API-metoder och enumvärden lämnades som kod. TMX 54314 poster; 91 nya och 29 uppdaterade/återverifierade. SHA-256 `6ad2b38c0ef31b19c7af8f43d0e25df4d78469a1e6d47ba0a476f37670b6db5a`. Nästa position **14558**. Se `2026-12-01-reviewed-core-gap-0115-position-14438-14557.md` och underlagen.


### Batch 116: 14558–14677

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 104 direkta källmatchningar, 12 referenser och 4 historiska nycklar utan aktiv källväg. Alla fyra fanns i tidigare rapporter; 37 poster hade tidigare rapportspår totalt. Av 116 aktiva strängar var 83 nygranskade och 33 redan rapporterade. Fjorton rättelser sparades och API-lästes tillbaka. Alla 12 referenser matchar sina 9 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` gav 10,0/10 i naturlighet och inga skrivregelfel. Hunspell-SV kompletterades med Hue-scen/brygga, Hue-app/grupp/rum, V2-bryggor och Jinja2-mallar; 20 tester passerade, commit `0687c74`. `custom_templates` är den enda kvarvarande flaggan och ett källkodskatalognamn. TMX 54415 poster; 101 nya och 19 uppdaterade/återverifierade. SHA-256 `915e01d0bf38663aab9bd3cd8e3be0070be6a4a842c3389534db327105cbdd40`. Nästa position **14678**. Se `2026-12-01-reviewed-core-gap-0116-position-14558-14677.md` och underlagen.

### Batch 117: 14678–14797

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 97 direkta källmatchningar och 23 referenser; inga poster saknar aktiv källväg. Alla 23 referensrader matchar efter API-kontroll sina 21 ägare. 22 ändringar sparades i Lokalise och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang` gav inga skrivregelträffar; Hunspell-SV täcker `sluggen` och dess böjningar; testerna passerade (11 tester, 10 deltester). TMX har 54535 poster, 120 tillagda; SHA-256 `db5f69f8e86a822f43ca3b0f0f4b679f4e7a226302199a3987b2a09a25634202`. Nästa position **14798**. Se `2026-12-01-reviewed-core-gap-0117-position-14678-14797.md` och tillhörande JSON-underlag.

### Batch 118: 14798–14917

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 104 direkta källmatchningar och 16 referensrader; inga saknade källvägar. Alla 16 referenser matchar sina 13 ägare. Fyra rader hade tidigare rapportspår och 116 är nygranskade. 32 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`-skrivregler utan fel; naturlighet 10,0/10 i genomsnitt för de 32 ändrade strängarna. Hunspell-SV kompletterades med `intent-skript`-böjningar; 11 tester och 10 deltester passerade, commit `8daa6f5`. TMX: 54653 poster, 118 nya och 2 uppdaterade/återverifierade; SHA-256 `f63b472267ac156d89880605d5cda123c56de6579643d3beef7b294aacfce5be`. LaMetric-ljudnamnens exakta betydelse markeras för uppföljning. Se `2026-12-01-reviewed-core-gap-0118-position-14798-14917.md` och batchunderlagen.

### Batch 119: 14918–15037

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 106 direkta källmatchningar, 10 referenser och 4 historiska poster utan aktiv källväg; alla fyra var tidigare rapporterade. Åtta nycklar hade tidigare rapportspår totalt; 112 av 116 aktiva strängar är nygranskade. Alla 10 referenser matchar sina fyra ägare. 47 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`-skrivregler utan fel; naturlighet 10,0/10 i snitt för ändrade texter. Hunspell-SV kompletterades med `intent-skript` och `multiroom-ljudsystem`-böjningar; 11 tester och 10 deltester passerade, commit `560596f`. TMX: 54765 poster, 112 nya och 8 uppdaterade/återverifierade; SHA-256 `20fa1fc43feb3d00b63fb0adeb7c175a3fd1747e9087c2dca08fb0f772250501`. Se `2026-12-01-reviewed-core-gap-0119-position-14918-15037.md` och batchunderlagen.

### Batch 120: 15038–15157

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 95 direkta källmatchningar och 25 referenser, inga saknade källvägar. Tre poster hade tidigare rapportspår och 117 är nygranskade. Alla 25 referenser matchar sina 13 ägare efter att ett Insteon-alias synkades. 48 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`-skrivregler utan fynd; naturlighet 10,0/10 för de 48 ändrade texterna. Hunspell-SV kompletterades med IFTTT/IHC-termer och `IM`; 11 tester och 10 deltester passerade, commit `e64f372`. TMX: 54883 poster, 118 nya och 2 uppdaterade/återverifierade; SHA-256 `09106432c0994a70526b898e23b9acb373950fb4c7e2afb643b08cc61b7f13bb`. Se `2026-12-01-reviewed-core-gap-0120-position-15038-15157.md` och underlagen.

### Batch 121: 15158–15277

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 104 direkta källmatchningar och 16 referenser; inga saknade källvägar. Fyra nycklar hade tidigare rapportspår; 116 är nygranskade. Alla 16 referenser matchar sina 13 ägare. 50 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`-skrivregler utan fynd; naturlighet 10,0/10 för de 50 ändrade texterna. Hunspell-SV kompletterades med X10-, ISY/NodeServer-, KEF-, IFTTT/IHC- och DIP-switch-termer; 11 tester och 10 deltester passerade, commit `e1ee0d8`. TMX-validering pågår. Se `2026-12-01-reviewed-core-gap-0121-position-15158-15277.md` och underlagen.

### Batch 122: 15278–15397

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 92 direkta källmatchningar, 14 referenser och 14 historiska rader utan aktiv källväg (samtliga redan rapporterade). Av 106 aktiva rader var 92 nygranskade och 14 återgranskade. Alla 14 referenser matchar sina 6 ägare. 30 ändringar sparades och API-lästes tillbaka (44 granskade förslag, varav 14 oförändrade). Platshållare 120/120, tomma 0, pluraler 0. `svlang`: skrivregler utan fynd, naturlighet 10,0/10. Hunspell-SV uppdaterades med Kodi/Kodis, händelsedataobjekt, bytelängd, DSP och DSP-inställningar; regressionsordlistan är ren i båda lexikonen; commit `9fef12b`. TMX: 55 103 poster, 103 nya och 17 ersatta/återverifierade; SHA-256 `0166ed1bb1818d5c3a3487eb018e0cb457501693afa0bc15847427d2aca77217`. Se `2026-12-01-reviewed-core-gap-0122-position-15278-15397.md` och underlagen.

### Batch 123: 15398–15517

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 118 direkta källmatchningar och 2 referenser; inga saknade källvägar. Tio nycklar hade tidigare rapportspår; 110 nygranskade och 10 återgranskade. Båda referenserna matchar sina 2 ägare. 68 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`: skrivregler utan fynd; naturlighet 10,0/10 för 68 individuellt kontrollerade texter. Hunspell-SV behövde inga nya termer; regressionsordlistan gav noll saknade ord i båda lexikonen; commit `9fef12b`. TMX: 55 222 poster, 119 nya och 1 ersatt/återverifierad; SHA-256 `5792fd5342b03892283b52249f691cc9d9497efabb54e7a13e75123d1bacd775`. Se `2026-12-01-reviewed-core-gap-0123-position-15398-15517.md` och underlagen.

### Batch 124: 15518–15637

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 103 direkta källmatchningar, 11 referenser och 6 historiska rader utan aktiv källväg (samtliga sex redan rapporterade). De 114 aktiva raderna är nygranskade. Alla 11 referenser matchar sina 9 ägare. 48 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`-skrivregler utan fynd; naturlighet 10,0/10 för de 48 individuellt kontrollerade texterna. Hunspell-SV kompletterades med `mediaspelarentiteten`, `talgenerering`/`talgenereringen` och `släppsignal`/`släppsignalen`; regressionsordlistan har noll saknade ord i båda lexikonen; commit `1f78017`. TMX: 55 337 poster, 115 nya och 5 ersatta/återverifierade; SHA-256 `173a1ecac034681299fd0e6d071bc702d17acb08c9a0ff7efe658db27c77ed5d`. Se `2026-12-01-reviewed-core-gap-0124-position-15518-15637.md` och underlagen.

### Batch 124: 15638–15757

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 103 direkta källmatchningar, 11 referenser och 6 historiska rader utan aktiv källväg (samtliga sex redan rapporterade). De 114 aktiva raderna är nygranskade. Alla 23 referenser matchar sina 9 ägare. 27 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`-skrivregler utan fynd; naturlighet 10,0/10 för de ändrade texterna. Hunspell-SV kompletterades med fem fackord/böjningsformer; regressionsordlistan har noll saknade ord i båda lexikonen; commit `1f78017`. TMX-validering genomförs nedan. Se `2026-12-01-reviewed-core-gap-0125-position-15638-15757.md` och underlagen.

### Batch 125: 15638–15757

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 93 direkta källmatchningar, 23 referenser och 4 historiska rader utan aktiv källväg (samtliga redan rapporterade). De 116 aktiva raderna granskades; 27 ändringar sparades och API-lästes tillbaka. Alla 23 referenser matchade sina 16 ägare. Platshållare 120/120, tomma 0, pluraler 0. Hunspell-SV fick `kodplatsen` och `ZCL-klustret`; samtliga 20 tester passerar och regressionslistan saknar stavningsflaggor i båda ordlistorna. TMX-validerad: 55 452 poster (+115, inklusive ersättningar). Nästa position: 15758.

### Batch 124: 15638–15757

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 103 direkta källmatchningar, 11 referenser och 6 historiska rader utan aktiv källväg (samtliga sex redan rapporterade). De 114 aktiva raderna är nygranskade. Alla 23 referenser matchar sina 9 ägare. 27 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`-skrivregler utan fynd; naturlighet 10,0/10 för de ändrade texterna. Hunspell-SV kompletterades med fem fackord/böjningsformer; regressionsordlistan har noll saknade ord i båda lexikonen; commit `1f78017`. TMX-validering genomförs nedan. Se `2026-12-01-reviewed-core-gap-0125-position-15638-15757.md` och underlagen.

### Batch 124: 15758–15877

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 103 direkta källmatchningar, 11 referenser och 6 historiska rader utan aktiv källväg (samtliga sex redan rapporterade). De 114 aktiva raderna är nygranskade. Alla 23 referenser matchar sina 9 ägare. 32 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`-skrivregler utan fynd; naturlighet 10,0/10 för de ändrade texterna. Hunspell-SV kompletterades med fem fackord/böjningsformer; regressionsordlistan har noll saknade ord i båda lexikonen; commit `1f78017`. TMX-validering genomförs nedan. Se `2026-12-01-reviewed-core-gap-0126-position-15758-15877.md` och underlagen.

### Batch 126: 15758–15877

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 77 direkta källmatchningar och 43 referenser; inga rader saknar aktiv källväg. 103 poster nygranskades, 17 hade tidigare rapporterats. 32 ändringar sparades och API-lästes tillbaka. Alla 43 referenser matchar sina 34 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan skrivregelfynd; naturlighet 9,96/10. Hunspell fick granskade ZHA/Z-Wave-termer; dess 20 tester passerar och båda regressionsordlistorna är rena. TMX-validerad: 55 564 poster (+112). Nästa position: 15878.

### Batch 124: 15878–15997

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 103 direkta källmatchningar, 11 referenser och 6 historiska rader utan aktiv källväg (samtliga sex redan rapporterade). De 114 aktiva raderna är nygranskade. Alla 23 referenser matchar sina 9 ägare. 26 ändringar sparades och API-lästes tillbaka. Platshållare 120/120, tomma 0, pluraler 0. `svlang`-skrivregler utan fynd; naturlighet 10,0/10 för de ändrade texterna. Hunspell-SV kompletterades med fem fackord/böjningsformer; regressionsordlistan har noll saknade ord i båda lexikonen; commit `1f78017`. TMX-validering genomförs nedan. Se `2026-12-01-reviewed-core-gap-0127-position-15878-15997.md` och underlagen.

### Batch 127: 15878–15997

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 106 direkta källmatchningar, 11 referenser och 3 historiska rader utan aktiv källväg (samtliga redan rapporterade). 117 aktiva rader: 101 nygranskade och 16 tidigare rapporterade. 26 ändringar sparades och API-lästes tillbaka. Alla 11 referenser matchar sina 11 ägare. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan skrivregelfynd; naturlighet 10,0/10. Hunspell fick `Loudness-korrigering` och `Pekkontroller`; 20 tester passerar, båda regressionlistorna är rena. TMX validerad: 55 682 poster (+118). Nästa position: 15998.

### Batch 128: 15998–16117

120 Core-strängar granskades; 47 ändringar sparades och API-lästes tillbaka. Källmatchning 120/120, aliasreferenser 0, tomma mål 0, platshållare 120/120. `svlang` utan skrivregelfynd; naturlighet 10,0/10. Hunspell-SV fick `avluft`/`avluften` och `Memcache`; 20 tester passerar. Källfel flaggat: Nextcloud `Amount of user` bör sannolikt vara `Amount of users`. Vallox `optional_air` lämnas markerad för kontextkontroll. TMX validerad: 55 794 poster (+112). Nästa position 16118. Se `2026-12-01-reviewed-core-gap-0128-position-15998-16117.md` och underlagen.

### Batch 130: 16118–16237

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 90 aktiva källmatchningar, 10 aliasreferenser och 20 tidigare rapporterade nycklar utan aktiv källväg. Alla 10 referenser matchar sina ägare. 30 ändringar sparades och API-lästes tillbaka (44 granskade förslag, varav 14 oförändrade). Tomma mål 0, pluraler 0, platshållarmismatch 0. `svlang skrivregler` utan fynd; Hunspell 20/20 tester passerar. Hunspell kompletterades med `Domäninnehavare`, `Domänombud`, `Molnrecept`, `Närdetektering` och böjningsformer för domäntermer. HA-TMX validerad: 55 910 poster (116 nya translation-ID:n, 4 ersättningar). Osäker Tuya-källbetydelse dokumenterad för uppföljning. Hunspell commit `eed0e76`. Nästa position: 16238. Se `2026-12-01-reviewed-core-gap-0130-position-16118-16237.md` och underlagen.

### Batch 131: 16238–16357

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 86 aktiva källmatchningar, 17 aliasreferenser och 17 tidigare rapporterade poster utan aktiv källväg. Alla alias matchar. 29 ändringar sparades och API-lästes tillbaka; tomma 0, pluraler 0, platshållarmismatch 0. `svlang` utan skrivregelfynd. Hunspell fick `anjon`/`anjoner` och `batterilås`/`batterilåset`; 20/20 tester passerar, commit `63f52af`. TMX validerad: 56 019 poster (109 nya, 11 ersatta). Tuya-termer med enhetsberoende betydelse är markerade för uppföljning. Nästa position 16358. Se `2026-12-01-reviewed-core-gap-0131-position-16238-16357.md` och underlagen.

### Batch 132: 16358–16477

120 Lokalise-poster granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 106 källmatchningar, 6 aliasreferenser och 8 tidigare rapporterade nycklar utan aktiv källväg. Alla alias matchar ägare. 42 ändringar sparades och API-lästes tillbaka. Tomma 0, pluralposter 0, platshållarmismatch 0. `svlang` utan skrivregelfynd. Hunspell fick granskade Core-termer för CoIoT, ECM, EV, IntelliFire, Subaru och Tolo; 20/20 tester passerar, commit `201a276`. TMX validerad: 56 127 poster (108 nya, 12 ersatta). Nästa position 16478. Se `2026-12-01-reviewed-core-gap-0132-position-16358-16477.md` och underlagen.

### Batch 133: 16478–16597

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 86 källmatchningar, 32 aliasreferenser och 2 tidigare rapporterade nycklar utan aktiv källväg. Alla alias matchar sina ägare. 40 ändringar sparades och API-lästes tillbaka. Tomma 0, pluraler 0, platshållarmismatch 0. `svlang` utan skrivregelfynd. Hunspell fick `brisläge`, `förbikopplingsnivå` och `geostaket` med böjningar; 20/20 tester passerar, commit `b5772d5`. TMX validerad: 56 240 poster (113 nya, 7 ersatta). Nästa position 16598. Se `2026-12-01-reviewed-core-gap-0133-position-16478-16597.md` och underlagen.

### Batch 139: 17198–17317

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 102 källmatchningar, 5 referensalias och 13 tidigare rapporterade poster utan aktiv källväg. Alla alias matchar sina ägare. 47 ändringar sparades och API-lästes tillbaka. Tomma 0, pluraler 0, platshållarmismatch 0. `svlang` skrivregler/anglicismer utan fynd; naturlighetskontrollens låga poäng beror på sammanfogade korta etiketter och lång-mening-varning. Hunspell 20 tester/323 deltester passerade. Kvarstående terminologipunkt: Powerwall “Busway”. TMX validerad: 56 860 poster (+107). Nästa position: **17318**. Se `2026-12-01-reviewed-core-gap-0139-position-17198-17317.md` och underlagen.

### Batch 138: 17078–17197

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 77 källmatchningar, 26 referensalias och 17 tidigare rapporterade poster utan aktiv källväg. Alla alias matchar ägarna. 27 ändringar sparades och API-lästes tillbaka. Tomma 0, pluraler 0, platshållarmismatch 0. `svlang` skrivregler och anglicismkontroll utan fynd; naturlighet 9,9/10. Hunspell 20 tester/323 deltester passerade. TMX validerad: 56 766 poster (+103). Nästa position: **17198**. Se `2026-12-01-reviewed-core-gap-0138-position-17078-17197.md` och underlagen.

### Batch 137: 16958–17077

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 104 källmatchningar, 13 aliasreferenser och 3 historiskt rapporterade nycklar utan aktiv källväg. Alla referenser matchar sina ägare. 15 ändringar sparades och API-lästes tillbaka; tomma 0, pluraler 0, platshållarmismatch 0. `svlang` skrivregler/anglicismer utan fynd, naturlighet 9,0/10. Hunspell 20 tester och 323 deltester passerade. Källfel flaggat: Ambient Station-nyckeln `pm25_indoor_aqi_24h_average` har felaktigt duplicerad engelska utan ”24 hour average”. TMX validerad: 56 665 poster (+117). Nästa position: **17078**. Se `2026-12-01-reviewed-core-gap-0137-position-16958-17077.md` och underlagen.

### Batch 136: 16838–16957

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 87 källmatchningar, 22 aliasreferenser och 11 tidigare rapporterade rader utan aktiv källväg. En inaktuell Sensibo-referens rättades till ägarens TM-verifierade värde; därefter matchar alla alias. 20 ändringar sparades och API-lästes tillbaka. Tomma 0, pluraler 0, platshållarmismatch 0. `svlang` skrivregler och anglicismkontroll utan fynd. Hunspell 20 tester/323 deltester passerade; inga ord behövde läggas till. TMX validerad: 56 567 poster (+109). Nästa position: **16958**. Se `2026-12-01-reviewed-core-gap-0136-position-16838-16957.md` och dess underlag.

### Batch 135: 16718–16837

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 74 direkta källmatchningar, 27 aliasreferenser och 19 historiskt rapporterade rader utan aktiv källväg. Alla alias matchar sina ägare. 26 ändringar sparades och API-lästes tillbaka; tomma 0, pluraler 0, platshållarmismatch 0. `svlang` skrivregler och anglicismkontroll utan fynd. Inga nya Hunspell-ord behövdes. TMX validerad: 56 461 poster (101 från batchen). Osäkra terminologipunkter: Pegel Online `clearance_height`/”Frihöjd” saknar definierad referensyta och AccuWeather `cloud_ceiling`/”Molntak” bör kontrolleras mot meteorologisk svensk termkälla. Nästa position: **16838**. Se `2026-12-01-reviewed-core-gap-0135-position-16718-16837.md` och dess underlag.

### Batch 134: 16598–16717

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 41 källmatchningar, 75 aliasreferenser och 4 tidigare rapporterade nycklar utan aktiv källväg. Alla alias matchar sina ägare. 20 ändringar sparades och API-lästes tillbaka; tomma 0, pluraler 0, platshållarmismatch 0. `svlang` utan skrivregelfynd. Hunspell kompletterades med `nederläge`/`nederläget`; 20/20 tester passerar, commit `cd16e14`. TMX validerad: 56 360 poster (+120). Nästa position 16718. Se `2026-12-01-reviewed-core-gap-0134-position-16598-16717.md` och underlagen.

### Batch 168: 20678–20797

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 64 källmatchningar, 49 referensanvändningar och 7 tidigare rapporterade nycklar utan direkt källväg. Alla 49 referenskanter matchar målens engelska och svenska. 36 ändringar sparades och API-lästes tillbaka. Tomma mål 0, platshållarmismatchar 0, pluralposter 0. `svlang` skrivregler utan fynd. Hunspell kompletterades med Electronics-, HUUM-, LUPUSEC-, LeaOne- och Olufsen-termer; 20/20 tester passerade. TMX validerad: 60 014 poster (+113). Nästa position: **20798**. `is_reviewed` flaggan kan inte sättas via API (HTTP 403). Se `2026-12-01-reviewed-core-gap-0168-position-20678-20797.md` och underlagen.

### Batch 169: 20798–20917

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 99 källmatchningar, 18 referensanvändningar och 3 tidigare rapporterade nycklar utan direkt källväg. Alla 18 referenskanter matchar. 41 ändringar sparades och API-lästes tillbaka. Tomma mål 0, platshållarmismatchar 0, pluralposter 0. `svlang` utan skrivregelfynd. Hunspell fick `enhetsmetadata`, `Mopptillsats`, `börvärdesändring`, `Life` och `ROMY`; 20/20 tester passerade. Två ZHA-termer om ”Hooks” är markerade för källkontroll och utelämnade ur TMX tills betydelsen fastställts. TMX validerad: 60 119 poster (+115). Teslas `grid_qualifying` kontrollerades mot Teslas dokumentation och översattes som pågående stabilitetskontroll. Nästa position: **20918**. `is_reviewed` flaggan kan inte sättas via API (HTTP 403). Se `2026-12-01-reviewed-core-gap-0169-position-20798-20917.md` och underlagen.

 
### Batch 170: 20918–21037
 
120 Lokalise-rader granskades mot Core commit 7c74666feee00510df9b690fd6bcbdc5cc40e700: 84 källmatchningar, 20 referensanvändningar och 16 tidigare rapporterade nycklar utan direkt källväg. Alla 20 referenskanter matchar. 46 ändringar sparades och API-lästes tillbaka. Tomma mål 0, platshållarmismatchar 0, pluralposter 0. svlang utan skrivregelfynd. Hunspell fick Ecovacs-, OctoPrint- och TrueDetect-namnen; 20/20 tester passerade. OneWire-termen Latch är markerad för hårdvarukontroll och har lämnats utanför TMX. TMX validerad: 60 220 poster (+103). Nästa position: 21038. Flaggningen av is_reviewed kan inte sättas via API (HTTP 403). Se 2026-12-01-reviewed-core-gap-0170-position-20918-21037.md och underlagen.


### Batch 171: 21038–21157

120 Lokalise-poster granskades mot Core 7c74666feee00510df9b690fd6bcbdc5cc40e700: 81 källmatchningar, 33 referensanvändningar och 6 tidigare rapporterade nycklar utan direkt källväg. Alla 33 referenskanter matchar. 56 ändringar sparades och API-lästes tillbaka; tomma mål 0, platshållarmismatchar 0, pluralposter 0. svlang utan skrivregelfynd. Hunspell kompletterades med Oscilleringsknapp och 30-minuterstimer; 20/20 tester passerade. Retroaktivt korrigerades 17 Workday-nycklar där svenska ÅÅÅÅ-MM-DD inte motsvarade den bokstavliga YYYY-MM-DD-inmatning som koden kräver. TMX validerad: 60 326 poster. Källfel rapporterat som [Home Assistant-issue #195477](https://github.com/home-assistant/core/issues/195477): 60-minuterstimern har felaktigt samma engelska källtext som 30-minuterstimern. Nästa position: 21158. is_reviewed-flaggan kan inte sättas via API (HTTP 403). Se 2026-12-01-reviewed-core-gap-0171-position-21038-21157.md och underlagen.


### Batch 172: 21158–21277

120 Lokalise-rader granskades mot HA Core 7c74666feee00510df9b690fd6bcbdc5cc40e700: 69 källmatchningar, 21 referensanvändningar och 30 tidigare rapporterade poster utan direkt källväg. Alla 21 referenskanter matchar. 35 ändringar sparades och API-lästes tillbaka; tomma mål 0, platshållarmismatchar 0, pluralposter 0. svlang utan skrivregelfynd. Hunspell kompletterades med Hubbgeneration, multifaktorautentisering och Ubiquiti; 20/20 tester passerade. Husqvarna-läget HOME översattes som Parkering eftersom klipparen parkeras vid laddstationen. TMX validerad: 60 415 poster. Källfel rapporterade: [Home Assistant-issue #195477](https://github.com/home-assistant/core/issues/195477) för felaktig 60-minuterstimertext och [issue #195484](https://github.com/home-assistant/core/issues/195484) för föråldrad MFA-varning i framtidsform. Nästa position: 21278. is_reviewed-flaggning via API nekas med HTTP 403. Se 2026-12-01-reviewed-core-gap-0172-position-21158-21277.md och underlagen.

## 2026-12-01 – batch 0231

- Granskade Lokalise-råindexpositionerna 28 238–28 357: 75 direkta källsträngar, 42 liveverifierade referenser mot 26 unika ägare och 3 tidigare dokumenterade nycklar vars källväg saknas i aktuell Core.
- 20 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 62 148 enheter, SHA-256 `$(sha256sum tools/swedish-tm/Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-12-01.tmx | cut -d' ' -f1)`.
- Nästa råindexposition: 28 358. Råindexpositioner ska inte tolkas som antal kvarvarande ogranskade nycklar.
- Rapport och underlag sparas i `yeager/translations`; `yeager/swedish-tm` får endast kanoniska TMX-filer.

## 2026-12-01 – batch 0232

- Granskade Lokalise-råindexpositionerna 28 358–28 477: 74 direkta källsträngar, 32 referenser verifierade mot 19 liveägare och 14 historiska nycklar vars källväg saknas i aktuell Core.
- 25 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 62 248 enheter, SHA-256 `af008a4e7859589c72354e9c27320b35215ef05e0fa72411f07ce6a392f5597a`.
- Nästa råindexposition: 28 478. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.

## 2026-12-01 – batch 0233

- Granskade Lokalise-råindexpositionerna 28 478–28 597: 79 direkta strängar, 16 referenser verifierade mot 12 liveägare och 25 historiska nycklar vars källväg saknas i aktuell Core.
- 47 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 62 338 enheter, SHA-256 `71922f98ce801e1c5e8679b0b7c9a186e38f54480a1fb2b9a3f63f3ea9dbf206`.
- Nästa råindexposition: 28 598. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.

## 2026-12-01 – batch 0234

- Granskade Lokalise-råindexpositionerna 28 598–28 717: 68 direkta strängar, 42 referenser verifierade mot 19 liveägare och 10 historiska nycklar vars källväg saknas i aktuell Core.
- 25 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 62 448 enheter, SHA-256 `4652c8f56ca4af7edffcc67d4b2e36e7c8658aff0c7ddfbbb24938b79d2aba9e`.
- Nästa råindexposition: 28 718. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.

## 2026-12-01 – batch 0235

- Granskade Lokalise-råindexpositionerna 28 718–28 837: 53 direkta strängar, 63 referenser verifierade mot 62 liveägare och 4 äldre poster utan källväg i aktuell Core.
- 24 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 62 562 enheter, SHA-256 `749e8cbdc9483c718ad98a51f2070b21b0200bc8c4caec5b427d4c6715aa57de`.
- Nästa råindexposition: 28 838. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.

## 2026-12-01 – batch 0236

- Granskade Lokalise-råindexpositionerna 28 838–28 957: 1 direkt sträng och 119 referenser. 117 referenskanter verifierades mot ägarna; 2 Home Connect-aliaser med avvikande liveägare lämnades utanför TM och dokumenterades.
- 3 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 62 680 enheter, SHA-256 `7157fdc468f1ccbfa756f5188b8ed0314c722e59383794bcfd1e7c8547715232`.
- Nästa råindexposition: 28 958. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.

## 2026-12-01 – batch 0237

- Granskade Lokalise-råindexpositionerna 28 958–29 077: samtliga 120 är Home Connect-programalias; samtliga 120 referenser och unika ägare verifierades.
- 15 programägare och deras alias korrigerades/synkroniserades i Lokalise med API-readback.
- Kanonisk TMX validerad med 62 800 enheter, SHA-256 `65eb342984205067cd5ce6afac45e8648be5d63e6d61ce944b0d11286df9cd63`.
- Nästa råindexposition: 29 078. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.

## 2026-12-01 – batch 0238

- Granskade Lokalise-råindexpositionerna 29 078–29 197: 67 direkta strängar, 40 referenser verifierade mot 29 unika ägare och 13 historiska nycklar vars källväg saknas i aktuell Core.
- 25 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 62 899 enheter, SHA-256 `63cdc7166a43f9f264b3438347a2c63e725cac764cd5144626b83dccb79405a8`.
- Nästa råindexposition: 29 198. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.

## 2026-12-01 – batch 0239

- Granskade Lokalise-råindexpositionerna 29 198–29 317: 77 direkta strängar, 34 referenser verifierade mot 24 unika ägare och 9 historiska nycklar vars källväg saknas i aktuell Core.
- 25 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 62 989 enheter, SHA-256 `6516c5204350af7a1882adf56189e7a16949f97b283c792a2c2cf56a900d0dd8`.
- Nästa råindexposition: 29 318. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.

## 2026-12-01 – batch 0240

- Granskade Lokalise-råindexpositionerna 29 318–29 437: 74 direkta strängar, 32 referenser verifierade mot 16 unika ägare och 14 historiska nycklar vars källväg saknas i aktuell Core.
- 27 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 63 090 enheter, SHA-256 `981f61fe08cb11b3dfded6c70df7b3af2e9ce1e387a953e08b40977b91576695`.
- Nästa råindexposition: 29 438. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.

## 2026-12-01 – batch 0241

- Granskade Lokalise-råindexpositionerna 29 438–29 557: 70 direkta strängar, 20 referenser verifierade mot 17 unika ägare och 30 äldre nycklar vars källväg saknas i aktuell Core.
- 3 korrigeringar sparades och verifierades med API-läsning tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.
- Kanonisk TMX validerad med 63 172 enheter, SHA-256 `d3cb625d646b916c9b64f072c7583f7333b2c790bbfcb9e5a4acaf369c819f38`.
- Nästa råindexposition: 29 558. Råindexpositioner är inte kvar-räkning.
- Rapport/underlag till `yeager/translations`; enbart TMX till `yeager/swedish-tm`.


### Batch 0251: 30638–30757

120 Lokalise-poster granskades mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 85 direkta källmatchningar, 12 referensposter och 23 tidigare rapporterade nycklar utan aktiv källnod. Alla 12 referensalias matchar sina liveägare. 21 korrigeringar sparades och API-lästes tillbaka; tomma 0, pluralposter 0, platshållarmismatchar 0. `svlang` naturlighetskontroll gav 10/10 för normala prosaförslag; Hunspell-anropet misslyckades på felaktig dictionary-sökväg och markeras som ej verifierat, inga ordlistor ändrade. Osäker Teslemetry-signal `emergency_lane_departure_avoidance` behöver fordonskällekontroll. TMX validerad: 64167 poster, SHA-256 `b79cb9c2a51db60d93621acd84ecb95fdfba732123db2fbb436b65333874ad71`. Nästa råindexposition: **30758**; råindex är inte kvar-räkning. Rapport och fullständiga nyckelspår sparade i translations.


## 2026-12-01 – batch 0252 (position 30 758–30 877)

120 poster radgranskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 86 direkta källmatchningar, 25 referenser och 9 tidigare dokumenterade nycklar utan aktiv källnod. 39 korrigeringar sparade och API-lästes tillbaka. Alla 25 referenskanter matchade; tomma värden, pluralposter och platshållarmismatchar: 0. `svlang` stickprov 10/10; Hunspell expanded inga Tesla-ord flaggade; inga verktygsordlistor ändrade. Osäkra Tesla Fleet-energinyanser och Enphase `fixtures` dokumenterade i rapporten. TMX: 64256 poster, SHA-256 `27e2f130667eefce299491cf4cb1afa235d5a2edb43c903602e71f13dfa94cff`. Nästa råindexposition: **30878**; ingen kvar-räkning anges. Rapport och fullständiga spår finns i `Home-Assistant/Lokalise`.


## 2026-12-01 – batch 0253 (position 30 878–30 997)

120 poster API-hämtade. 99 radgranskade i batchen 30 857–30 976 den 25 nov.; källorna stämde, och fem ändrade svenska mål granskades igen och godkändes. 21 nytillkomna nycklar radgranskades. 3 korrigeringar sparade och API-lästes tillbaka. 89 direkta källsträngar, 25 referenser utan mismatch och 6 historiska nycklar utan aktiv källnod; tomma/plural/platshållarmismatchar: 0. `svlang` 10/10 i stickprov; Hunspell flaggade endast MCP/SSE/admin. TMX 64256 poster, SHA-256 `8e97ed6fb7f2ae3e1ac31a90c4b235894ce3f031494bc86dc8830616ef802514`. Nästa råindexposition: **30998**, ingen kvar-räkning anges. Se batchrapport och underlag i `Home-Assistant/Lokalise`.


## 2026-12-01 – batch 0254 (position 30 998–31 117)

120 poster API-hämtade. 99 fanns i batch 30 977–31 096 (25 nov.); dagens engelska källa stämde, och två ändrade svenska mål verifierades på nytt. 21 nytillkomna nycklar radgranskades. 12 rättelser sparade och API-lästes tillbaka. 81 direkta, 15 referenser och 24 äldre källsaknade nycklar; 24 saknade paths tidigare dokumenterade. En Nest-referensavvikelse rättad; alla referenser matchar nu. Tomma/plural/platshållarmismatchar: 0. ZHA `block_time`, breath detection och frost lock dokumenterade som osäkra. TMX 64256 poster, SHA-256 `5b748e33a1ba1f4004a8ac8ca7342fdff72dd10511575e72b75536112fbdb4bf`. Nästa råindexposition: **31118**. Ingen kvar-räkning anges. Rapport och underlag i `Home-Assistant/Lokalise`.


## 2026-12-01 – batch 0255 (position 31 118–31 237)

120/120 poster jämförda mot Lokalise, Core-källa och historik; alla redan radgranskade i två batcher 25 nov. Engelska källor oförändrade; två ändrade svenska mål regranskades och godkändes. 114 direkta, 2 referenser utan mismatch och 4 historiska nycklar utan aktiv källnod. Inga nya ändringar behövdes. 116 aktiva mål API-verifierade; tomma/plural/platshållarmismatchar: 0. TMX 64256 poster, SHA-256 `b14fbd4da0dcb7eddb254143cdcb0287e5634bc43739efa9ce87e65a3ba9b3bf`. Nästa råindexposition: **31238**. Ingen kvar-räkning anges. Rapport och fullständiga spår i `Home-Assistant/Lokalise`.


## 2026-12-01 – batch 0256 (position 31 238–31 357)

120/120 poster finns redan i tidigare radgranskningar och jämfördes mot aktuell källa/livevärden. En Google Drive-måltext ändrades sedan snapshot och granskades på nytt; nuvarande lydelse godkänd. 42 direkta, 71 referenser utan mismatch och 7 tidigare dokumenterade poster utan aktiv källnod. Inga nya Lokalise-rättelser behövdes. 113 aktiva mål TM-verifierade; tomma/plural/platshållarmismatchar: 0. TMX 64256 poster, SHA-256 `e3f170f8180bc4b3d2e404f76b058d22b495ba58fa6e762d4d648f90f436396e`. Nästa råindexposition: **31358**. Se rapport och spår i `Home-Assistant/Lokalise`; ingen kvar-räkning anges.


## 2026-12-01 – batch 0257 (position 31 358–31 477)

120/120 poster live-jämförda med Core-källa och hela historiken; samtliga redan granskade, EN/SV oförändrade och inga nya strängar eller öppna följdpunkter. 99 direkta, 9 referenser utan mismatch och 12 tidigare dokumenterade nycklar utan aktiv källnod. Inga Lokalise-ändringar behövdes. 108 aktiva mål API-verifierade; tomma/plural/platshållarmismatchar: 0. TMX 64256 poster, SHA-256 `4e1d6cc0c284b49d102f58889c9a345ad23208c25d3d732271a4824fadde3937`. Nästa råindexposition: **31478**. Se rapport och spår i `Home-Assistant/Lokalise`; ingen kvar-räkning anges.


## 2026-12-01 – batch 0258 (position 31 478–31 597)

120/120 poster live-jämförda; alla hade tidigare granskats. Källor oförändrade; 13 ändrade svenska mål regranskades och godkändes utan ytterligare rättelse. 94 direkta, 16 referenser utan mismatch och 10 tidigare dokumenterade nycklar utan aktiv källnod. Inga Lokalise-ändringar behövdes. 110 aktiva mål API-verifierade; tomma/plural/platshållarmismatchar: 0. svlang 10/10 i 12 stickprov; Hunspell flaggade endast Q1–Q4-protokollbeteckningar. TMX 64256 poster, SHA-256 `ac1f2ec632fe9093966f50ecefcb81c034968abee3d609fe8a81c34e36fb04f7`. Nästa råindexposition: **31598**. Se rapport och spår i `Home-Assistant/Lokalise`; ingen kvar-räkning anges.


## 2026-12-01 – batch 0259 (position 31 598–31 717)

120/120 poster live-jämförda; alla hade tidigare granskats. Källor oförändrade, 41 ändrade svenska mål regranskade. Tre rättelser för Home Connect-köksfläktens intensivlägen sparade och API-lästes tillbaka. 110 direkta, 2 referenser utan mismatch och 8 historiska nycklar utan aktiv källnod. Tomma/plural/platshållarmismatchar: 0. `svlang` 10/10 i 7 stickprov; Hunspell inga nya mål flaggade. En Home Connect-kartetikett dokumenterad som osäker. TMX 64256 poster, SHA-256 `1c2628a00ce07046e3ab8e9e9a698adcac62d66a2b8fbef881b12599c0faf59c`. Nästa råindexposition: **31718**. Se rapport och spår i `Home-Assistant/Lokalise`; ingen kvar-räkning anges.


## 2026-12-01 – batch 0260 (position 31 718–31 837)

120/120 poster jämförda med live-Lokalise, aktuell Core-källa och historik; samtliga har aktiv källmatchning, 0 referenser och 0 källsaknade. Alla tidigare radgranskade; 64 måltexter hade ändrats sedan snapshots och kontrollerades på nytt. 2 fel i Home Connect-kaffeprogram rättades, sparades och API-lästes tillbaka. Tomma/plural/platshållarmismatchar: 0. `svlang` båda nya mål 10/10; Hunspell inga flaggor. TMX 64 256 enheter, 0 duplicerade ID:n, SHA-256 `b9592fed52825d4275e4a2f6cfaf6640b91a2bbf7fcf2a76b2b888cca929e026`. Nästa råindexposition: **31838**. Rapport och spår i `Home-Assistant/Lokalise`; enbart TMX till `yeager/swedish-tm`.


## Efterkontroll: verifieringsflagga, batch 0260

Samtliga 120 aktiva poster i batch 0260 markerades i Lokalise som verifierade (`is_unverified=false`); varje flagga och måltext verifierades genom API GET-readback. Detta är en statusändring, inga ytterligare måltextändringar. Underlag med fullständiga nycklar ligger i rapportkatalogen.

## 2026-12-01 – batch 0261 (position 31 838–31 957)

120/120 poster jämförda med live-Lokalise, Core-källa och historik: 79 direkta aktiva källmatchningar, 9 referenser (9/9 matchar 4 liveägare) samt 32 tidigare rapporterade nycklar utan aktiv källnod. Alla tidigare radgranskade; 29 ändrade svenska mål regranskades. Nya översättningsrättelser: 0. De 88 aktiva måltexterna markerades som verifierade (`is_unverified=false`) och API-lästes tillbaka; 32 källsaknade lämnades omarkerade och utanför TMX. Tomma/plural/platshållarmismatchar: 0. svlang 5/5 stickprov 10/10; Hunspell flaggor manuellt bedömda. TMX {len(units)} enheter, 0 duplicerade ID:n, SHA-256 `{h}`. Nästa råindexposition: **31958**. Rapport och spår i `Home-Assistant/Lokalise`; enbart TMX till `yeager/swedish-tm`.


## 2026-12-01 – batch 0262 (position 31 958–32 077)

120/120 poster granskade mot live-Lokalise, Core-källa och historik: 106 direkta aktiva källmatchningar och 14 referenser, inga källsaknade. Alla tidigare granskade; 37 ändrade svenska mål regranskades. Tre Synology DSM-alias rättades till sina ägartexter och API-verifierades. Alla 14 referenser matchar liveägare. Alla 120 aktiva mål verifierades i Lokalise (`is_unverified=false`) med API-readback. Tomma/plural/platshållarmismatchar: 0. svlang 5/5 etiketter 10/10 plus passiv men korrekt UI-mening manuellt bedömd; Hunspell flaggor endast namn/platshållarfragment. TMX 64256 enheter, 0 duplicerade ID:n, SHA-256 `22243a96307071efc093af97ed78a3327b20236c0999d48d7b48b132df47dcb1`. Nästa råindexposition: **32078**. Rapport och spår i `Home-Assistant/Lokalise`; enbart TMX till `yeager/swedish-tm`.


## 2026-12-01 – batch 0263 (position 32 078–32 197)

120/120 poster granskade mot live-Lokalise, Core-källa och historik: 29 direkta källmatchningar och 91 referenser; alla 91 referensalias matchar liveägare efter korrigering av ett Home Connect-alias (`Behållare för bönor` → `Bönbehållare`). Tio ändrade svenska mål regranskades. Alla 120 aktiva mål verifierades i Lokalise (`is_unverified=false`) med API-readback. Källsaknade/tomma/plural/platshållarmismatchar: 0. svlang 5/5 etiketter 10/10; Hunspell flaggade bara produktnamn och platshållare. TMX 64256 enheter, 0 duplicerade ID:n, SHA-256 `de8dc32b6851dcf555093a617fea46cd389bc13a6f64c84f6a750bce2c379619`. Nästa råindexposition: **32198**. Rapport och spår i `Home-Assistant/Lokalise`; enbart TMX till `yeager/swedish-tm`.


## Efterkontroll av Home Connect-källmappning och batch 0264

Batch 0264: 120/120 rader granskade. 33 direkta aktiva källmatchningar, 75 verifierade referenser (69 liveägare) och 12 äldre nycklar utan aktuell entity-källväg. 25 pre-refactor state-nycklar crosswalkades till faktiska Home Connect `entity.select`-källvägar och ägare; tre gamla `current_map`-nycklar saknar aktuell entity motsvarighet och exkluderades från TM. Källgranskningslogiken korrigerades så den normaliserar äldre enum-suffix och följer aktuell entity-state-referens, i stället för att felaktigt kalla dessa saknade. 21 ändrade svenska mål regranskades. Åtta tvättemperaturalias rättades till kanoniska ägartexter; fyra aktiva intensivlägesnycklar rättades retroaktivt från ”Intensiv fas” till ”Intensivläge 1/2”. 108 batchposter verifierades i Lokalise (`is_unverified=false`) med API-readback; 12 saknade källvägar lämnades omarkerade. Tomma/plural/platshållarmismatchar: 0. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `8285f10349cde6d9c66a63b33abc6ef8cab8df4476cb5b52063743c7e37c420d`. Nästa råindexposition: **32318**. Rapport och fullständiga spår i `Home-Assistant/Lokalise`; enbart TMX till `yeager/swedish-tm`.


## 2026-12-01 – batch 0265 (position 32 318–32 437)

120/120 poster granskade mot live-Lokalise, Core-källa och historik: 69 direkta matchningar, 42 referenser (42/42 matchar 34 liveägare) och 9 tidigare dokumenterade nycklar utan aktiv källväg. 35 svenska måltexter skiljde sig från snapshots och kontrollerades på nytt; nya textändringar: 0. Alla 111 aktiva mål verifierades i Lokalise (`is_unverified=false`) med API-readback; källsaknade omarkerades. Tomma/plural/platshållarmismatchar: 0. svlang 4/5 10/10, en korrekt passiv UI-text bedömdes manuellt; Hunspell flaggor endast produkt-/versions-/nyckelord. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `21202e0f8ad77f6ef7d04019b5e1b970e88e01705eac1484feb31fea1174a3ce`. Nästa råindexposition: **32438**. Rapport och spår i `Home-Assistant/Lokalise`; enbart TMX till `yeager/swedish-tm`.


## 2026-12-01 – batch 0266 (position 32 438–32 557)

120/120 poster granskade: 100 direkta aktiva källmatchningar, 11 referenser (alla matchar 9 liveägare) och 9 äldre nycklar utan aktuell källväg. Alla historiska målskillnader kontrollerades; 30 ändrade snapshots, 0 nya textändringar. Alla 111 aktiva poster verifierade och API-readback bekräftad; 9 utan källväg lämnades omarkerade. Tomma/plural/platshållarmismatchar: 0. svlang 5/5 10/10. Hunspell flaggade 5 tekniska/formatrelaterade poster; `Avfrågningsintervall` har lagts till i hunspell-sv och testerna passerar 22/22. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. Nästa råposition: **32558**. Rapport och spår här; till `swedish-tm` skickas endast TMX.


## 2026-12-01 – batch 0267 (position 32 558–32 677)

120/120 poster granskade: 77 aktiva källmatchningar, 11 referenser (alla matchar sex ägare) och 32 historiska nycklar utan aktiv källväg. 26 ändrade snapshots regranskades; nya textändringar: 0. Alla 88 aktiva poster verifierades med API-readback; 32 gamla källsaknade poster lämnades omarkerade och utanför TM. Tomma/plural/platshållarmismatchar: 0. Hunspell flaggade sex manuellt bedömda teknik-/produktord. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. Nästa råposition **32678**. Rapport och evidens sparas här; till `swedish-tm` endast TMX.


## 2026-12-01 – batch 0268 (position 32 678–32 797)

120/120 granskade: 79 direkta källmatchningar, 36 referenser (33 ägarmatchningar, 3 kontextspecifika undantag) och 5 äldre nycklar utan aktiv källväg. 24 historiskt ändrade mål regranskades; nya textändringar: 0. 103 verifieringsflaggor bekräftade med API-readback. 12 referensalias kan inte flaggas (Lokalise HTTP 400) men har ägarreadback; 5 källsaknade lämnades omarkerade. Tomma/plural/platshållarmismatchar: 0. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. Nästa råposition **32798**; rapport och evidens här, till TM repo endast TMX.


## 2026-12-01 – batch 0269 (position 32 798–32 917)

120/120 poster granskade: 53 direkta källmatchningar, 59 referenser (alla matchar 29 liveägare) och 8 äldre nycklar utan aktiv källväg. 28 ändrade historiska mål regranskades; nya textändringar: 0. 53 aktiva mål markerades verifierade med API-readback; 59 referenser granskades mot ägare; 8 källsaknade lämnades omarkerade. Tomma/plural/platshållarmismatchar: 0. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. Nästa råposition **32918**; rapport/evidens här, till TM repo endast TMX.


## 2026-12-01 – batch 0270 (position 32 918–33 037)

120/120 poster granskade: 63 direkta källmatchningar, 55 referenser (alla matchar 45 liveägare) och 2 äldre nycklar utan aktiv källväg. 36 historiskt ändrade måltexter regranskades; nya textändringar: 0. 63 aktiva mål verifierade med API-readback; 55 referenser verifierade mot ägare; 2 källsaknade poster omarkerade. Tomma/plural/platshållarmismatchar: 0. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. Nästa råposition **33038**; rapport/evidens här, till TM repo endast TMX.


## 2026-12-01 – batch 0271 (position 33 038–33 157)

120/120 granskade: 88 direkta källmatchningar, 22 referenser (alla matchar 22 ägare) och 10 äldre poster utan aktiv källväg. 35 mål som ändrats sedan snapshots regranskades; nya textändringar: 0. 88 aktiva mål verifierade med API-readback; 22 ägarreferenser verifierade; 10 källsaknade omarkerade. Tomma/plural/platshållarmismatchar: 0. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. Nästa råposition **33158**; rapport/evidens här, till TM repo endast TMX.


## 2026-12-01 – batch 0272 (position 33 158–33 277)

120/120 granskade: 23 direkta källmatchningar, 85 referenser (alla matchar 74 ägare) och 12 äldre poster utan aktiv källväg. 16 mål som ändrats sedan snapshots regranskades; nya textändringar: 0. 23 aktiva mål verifierade med API-readback; 85 referenser ägarverifierade; 12 källsaknade omarkerade. Tomma/plural/platshållarmismatchar: 0. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. Nästa råposition **33278**; rapport/evidens här, till TM repo endast TMX.


## 2026-12-01 – batch 0273 (position 33 278–33 397)

120/120 poster granskade: 81 direkta källmatchningar, 34 referenser (12 matchar generiska liveägare; 22 Reolink-tillstånd kontextgranskade separat) och 5 historiska poster utan aktiv källväg. 51 ändrade snapshots regranskades; nya textändringar: 0. 81 aktiva mål verifierade med API-readback; 12 referenser ägarverifierade; 22 kontextundantag och 5 källsaknade omarkerade. Tomma/plural/platshållarmismatchar: 0. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. Nästa råposition **33398**; rapport/evidens här, till TM repo endast TMX.


## 2026-12-01 – batch 0274 (position 33 398–33 517)

120/120 granskade: 90 direkta källmatchningar, 30 referenser (alla liveägare matchar), inga källsaknade. 57 historiskt ändrade mål regranskades; fyra Squeezebox-knappnamn rättades genom att ta bort meningsavslutande punkt och API-readback bekräftade ändringarna. 90 aktiva mål verifierade med API-readback. Tomma/plural/platshållarmismatchar: 0. TMX 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. Nästa råposition **33518**; rapport/evidens här, till TM repo endast TMX.

## 2026-12-01 – batch 0275 (position 33 518–33 637)

120/120 poster radgranskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 62 direkta matchningar, 50 live-verifierade referenser mot 14 ägare och 8 historiska källvägar som saknas i aktuell Core. Tre mål korrigerades i Lokalise och API-lästes tillbaka; 62 direkta aktuella strängar och en korrigerad historisk Shelly-sträng är markerade verifierade. Sju saknade källvägar står öppna. Tomma mål, pluralposter, platshållaravvikelser och olösta referenser: 0. Historiska skillnader för två Assist Satellite-etiketter granskades. `svlang skrivregler` hittade inga fel; en anglicismträff avsåg endast `{trigger}`-platshållaren. TMX validerar med 64 285 enheter, 0 duplicerade ID:n, SHA-256 `91e3bc0897276d1a558941030a6b7e2a9bf4177d969b67b5b335752f1c6251c4`. Swedish TM `v1.1.33` publicerad. Nästa råposition: **33 638**. Fullständig Core-granskning är inte klar. Se batchrapport och evidensfiler.

## 2026-12-01 – batch 0276 (position 33 638–33 757)

120/120 poster radgranskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 36 direkta strängar och 84 referenser mot 34 ägare; alla referenser matchar. Två texter korrigerades i Lokalise och API-lästes tillbaka; 36 direkta mål markerades verifierade. Inga tomma mål, pluralposter, platshållaravvikelser, ändrade historiska mål eller källuppföljningar. `svlang` skrivregler/anglicismkontroll utan fel; Hunspell flaggor är `Grey Daily` och `Calc'N'Clean`. TMX validerar med 64 285 enheter, 0 duplicerade ID:n, SHA-256 `b57efee6af232d3376b94a15dbb1ded70e77eaa5f9e20f846b2e8119ebb7ce64`. `swedish-tm` main är uppdaterad; v1.1.33 publicerades tidigare i dag, så ingen andra release gjordes. Nästa råposition: **33 758**. Fullständig Core-granskning är inte klar. Se batchrapport/evidens.

## 2026-12-01 – batch 0277 (position 33 758–33 877)

120/120 poster radgranskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 98 poster verifierades mot aktuell källa (20 äldre MQTT-sökvägar mappades till aktuell Core), 15 referenser mot 10 ägare matchade, 7 äldre poster saknar aktuell textnod. Sex översättningar korrigerades i Lokalise och API-lästes tillbaka; 98 aktuella direkta mål markerades verifierade. En tom sensorbeskrivningsbehållare har inga EN/SV-strängar. Pluralposter/platshållaravvikelser: 0. En historisk `MQTT-topic`-variant granskades; `MQTT-ämne` behålls. `svlang` utan fel; Hunspell-träffar avser URL-fragment/placeholderdelar. TMX XML-validerar med 64 287 enheter, 0 dubbletter, SHA-256 `8a2c09ffa9aad022a7252074542d23687f1e076a8abdd5f9eca2521e0247e38f`. `swedish-tm`-main uppdaterad; v1.1.33 släpptes tidigare i dag, så ingen ny release. Nästa råposition: **33 878**. Fullständig Core-granskning är inte klar. Se batchrapport/evidens.

## 2026-12-01 – batch 0278 (position 33 878–33 997)

120/120 poster lästa rad för rad; alla 120 API-lästes tillbaka. 86 aktuella direktsträngar (inklusive 9 mappade historiska MQTT/OpenAI-vägar (8 direkta, 1 referensalias)) markerades verifierade; 17 referensposter mot 16 ägare matchade; 17 borttagna historiska strängvägar står öppna. Inga mål tomma, inga pluralposter eller platshållaravvikelser. 19 äldre måländringar återgranskades och behölls; 0 nya textändringar. `svlang` skrivregler utan fel; anglicism-/Hunspellträffar gäller placeholders/kodfragment, samt möjlig ordlistekandidat `UPS-tillstånd` (ej tillagd). TMX: 64335 unika enheter, SHA-256 `6551d52a851e3b82aecad44d0bc68368635e98eaad50ca4c537fa18b78a136f`. Ingen ny release (v1.1.33 släpptes tidigare i dag). Nästa position: **33 998**. Core-granskningen är inte klar. Se batchrapport/evidens.

## 2026-12-01 – batch 0279 (position 33 998–34 117)

120/120 radgranskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`; alla 120 API-lästes tillbaka och står verifierade. 66 direkta källträffar, 5 äldre nyckelvägar mappade (4 direkta, 1 referens), 48 referenser mot 44 ägare matchade, 6 äldre källvägar öppna (fyra korrigerade SmartThings-texter med historisk TM-status och två Whirlpool-nycklar kvar). Sju Lokalise-rättelser. 35 historiska målskillnader återgranskades. Tomma/pluraler/platshållarfel: 0. `svlang` skrivregler utan fel; Hunspell uppdaterades och pushades till main (`0ceb5b2`) för MCP/NUT/UPS/SunWEG och `smartläge`; testord godkända. TMX: 8 tillagda, 4 befintliga par korrigerade, 64 343 unika enheter, SHA-256 `b7ab1d1f1fd120b5522c6eff088b9d8d1480faeb74f2a11de3b36430fd9e1da2`. Aktuell key-order: 77 927; 47 nya nycklar på position 77 881–77 927 dokumenterade. Nästa position: **34 118**. HA Core-granskningen är inte klar. Se batchrapport/evidens.
