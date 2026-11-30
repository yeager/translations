## 2026-11-30 – batch 0218, aktiv nyckelkö

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 76 direkta källsträngar, 39 referenser (39/39 live-matchade mot 28 ägare) och fem tidigare dokumenterade nycklar utan aktuell källväg. 33 rättelser sparades och API-lästes tillbaka. Tre aktiva poster återkontrollerades från äldre rapporter. Inga tomma mål, pluralrader eller platshållarmissar. `svlang` rent; Hunspell flaggade endast `size` i platshållaren `{size}`. TMX validerar med 60 860 enheter; SHA-256 `808653abc71fb729234b561a564c051c688124e144d29535385adeb3a1b9f97e`. Nästa råindexposition: 26 798. Kvar-räkningen är fortsatt indragen tills fullständig nyckelavstämning är klar. Se `2026-11-30-reviewed-core-gap-0218-position-26678-26797-report.md` och JSON-underlagen.

## 2026-11-30 – batch 0217, aktiv nyckelkö

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 73 direkta källsträngar, 32 referenser (32/32 live-matchade mot 23 ägare) och 15 tidigare dokumenterade nycklar utan aktuell källväg. 20 direkta rättelser sparades och API-lästes tillbaka. Fyra aktiva nycklar fanns i äldre rapporter och återkontrollerades. Tomma mål, pluralrader och platshållarmissar: 0. `svlang` rent. TMX validerar med 60 745 enheter; SHA-256 `16c42305e7fdd9dacbd4d1593de9338fc611c2c75613f50b59c9155c45fb1332`. Nästa råindexposition: 26 678. Råpositioner räknas inte som ogranskade poster; kvar-räkningen är indragen tills fullständig nyckelavstämning är klar. Se `2026-11-30-reviewed-core-gap-0217-position-26558-26677-report.md` och JSON-underlagen.

## 2026-11-30 – indexomräkning korrigerad och batch 0216

En kontroll upptäckte att den tidigare kvar-siffran 51 443 inte var verifierad: den bygger på råpositioner utan full deduplicering mot äldre granskningsrapporter och blandar indexmetoder. Den ska inte användas som aktuell täckningsgrad. Färsk Lokalise-lista: 77 880 nycklar totalt, 77 860 synliga/aktiva; totalen redan granskad är ännu inte tillförlitligt omräknad. Från och med denna rapport betyder positionsintervall råindexpositioner, inte antal återstående strängar. Nästa råindexposition efter denna batch: 26 558.

120 nycklar granskades mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 55 direkta källsträngar, 63 referenser verifierade mot 32 unika live-ägare och två tidigare dokumenterade nycklar utan aktuell källväg. 11 direkta värden korrigerades; en tolfte Lokalise-översättning ändrades automatiskt när den delade referensägaren uppdaterades. Alla 12 ändringar API-lästes tillbaka. Tomma mål, pluraler och platshållarmissar: 0. `svlang` rent. Hunspell-ordet `avlarmning` verifierades mot svensk alarmterminologi, lades till i båda ordböckerna och regressionerna; sv_SE-sviten passerade 22 tester. Kanonisk TMX validerar med 60 651 enheter; SHA-256 `51ad4dfa6dc1b0370723bbcf5734873f93a3c7d3f4f9105d2a3e0130dbc31cee`. Detaljer: `2026-11-30-reviewed-core-gap-0216-position-26438-26557-report.md` och JSON-underlagen.

## 2026-11-30 – indexuppdatering

En ny Lokalise API-hämtning hittade 26 nycklar efter tidigare indexposition 77 854. De har lagts till sist i indexet på position 77 855–77 880; äldre positioner är oförändrade. Uppdaterat totalt index: 77 880. Batch 215 avslutades på 26 437; nästa position är 26 438 och **51 443 återstår**. Se `2026-11-30-lokalise-key-index-refresh-77880.md`.

## 2026-11-30 – batch 215 (position 26 318–26 437)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 89 direkta källmatchningar (84 utan tidigare granskningsspår), 20 referensanvändningar (20/20 live-matchade mot 14 ägare) och 11 tidigare dokumenterade historiska nyckelvägar utan aktuell källtext. 47 rättelser sparades och API-återlästes; 37 nya direkta poster verifierades utan ändring. Åtta historiska rader har 29 live-verifierade exakta motsvarighetspar; tre saknar aktuell motsvarighet och kräver uppföljning. Tomma mål, pluralposter, platshållaravvikelser och källmismatchar: 0. `svlang` skrivregler och svengelska: inga fynd; Hunspell flaggade endast produktnamn och kod-/URL-delar. HA-TMX validerar med 64 597 enheter. Nästa position **26 438**; **51 443 återstår**. Se `2026-11-30-reviewed-core-gap-0215-position-26318-26437-report.md` och underlagen.

## 2026-11-30 – batch 214 (position 26 198–26 317)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 89 direkta källmatchningar (87 utan tidigare granskningsspår), 15 referenser (15/15 live-matchade mot 14 ägare) och 16 tidigare dokumenterade historiska nyckelvägar utan aktuell källtext. 36 rättelser sparades och API-återlästes; 51 nya direkta poster verifierades utan ändring. De 16 historiska posterna har 12 exakta, live-verifierade EN/SV-motsvarighetspar i tre grupper; 13 poster saknar verifierad aktuell motsvarighet och står kvar för uppföljning. Tomma mål, pluralposter, platshållaravvikelser och källmismatchar: 0. `svlang` skrivregler och svengelska: inga fynd; Hunspell flaggade endast `name` och `phase` ur platshållaren `{phase_name}`. HA-TMX validerar med 64 550 enheter efter 34 tillägg och två uppdateringar. Nästa position **26 318**; **51 537 återstår**. Se `2026-11-30-reviewed-core-gap-0214-position-26198-26317-report.md` och underlagen.

Latest completed batch: 211 (positions 25,838–25,957) against source revision `45570187c1096169efe67aad1dcf0890aef6f935`. Next: 25,958. The Lokalise index has 77,854 keys; 51,897 remain. Batch reviewed 91 direct source matches (87 previously unreported), 23 live references (all match across 6 owners), and 6 historical source-absent paths (3 exact current-source candidates; 2 live equivalents verified; remaining follow-ups documented). Twenty-eight batch translations were saved and read back, including two retroactive LG ThinQ corrections; one additional retroactive IronOS Markdown spacing fix was saved/read back during TMX reconciliation. No empty targets, plural rows or placeholder mismatches. TMX: 64,467 units; SHA-256 `53160f3b3fddbb1589550bf48e98638b59a5d78f41f1c3cb0874ac02fdb4b48a`. Review flags remain unchanged.

Latest completed batch: 209 (positions 25,598–25,717) against source revision `45570187c1096169efe67aad1dcf0890aef6f935`. Next: 25,718. The Lokalise index has 77,854 keys; 52,137 remain. Batch reviewed 40 direct source matches, 61 live references (all match across 46 owners), and 19 historical source-absent paths (3 have live-verified equivalents; 16 remain follow-ups). Sixteen direct translations were saved and read back. Thirty-seven retroactive Z-Wave reference/owner updates were saved and read back, including 22 keys in this interval. No empty targets, plural rows or placeholder mismatches. Review flags remain unchanged because the account lacks review permission. Canonical TMX: 64,323 units; SHA-256 `ee0949453a10b8d79d4b078c7e0b76abd94264c9e0a9a4a24bcd0b5d3bea3f9d`.

Latest completed batch: 208 (positions 25,478–25,597) against source revision `45570187c1096169efe67aad1dcf0890aef6f935`. Next: 25,598. The Lokalise index has 77,854 keys; 52,257 remain. Batch reviewed 56 direct source matches, 59 live references (all 59 match across 33 owners), and 5 historical source-absent paths (3 have exact live current equivalents; 2 remain follow-ups). Twenty-seven translations were saved and read back; 29 other direct source matches were unchanged. No empty targets, plural rows or placeholder mismatches. Review flags remain unchanged because the account lacks review permission. Canonical TMX: 64,203 units; SHA-256 `9d05b0a11921d0a35194ddc7f2fc7a5ed52ea2d0fecec3cbb3ab8e399edbc95d`.

## 2026-11-30 – batch 207 (position 25 358–25 477)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 58 direkta källmatchningar, 52 referensnycklar (52/52 live-matchade mot 49 ägare) och 10 historiska nyckelvägar. 23 aktuella översättningar och tre retroaktiva Anthropic-översättningar sparades och API-återlästes. Nio historiska nycklar har exakta aktuella engelsk/svenska motsvarigheter; en Swiss Public Transport-sträng saknar sådan motsvarighet. 35 direkta strängar och alla referenser lämnades oförändrade. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` passerade; Hunspell flaggade endast egennamn/tekniska termer. Review-flaggor lämnades orörda eftersom kontot saknar review-behörighet. TMX: 64 084 poster; SHA-256 `4a91ed619b070446bff5a16c504977fade4ea41b8ab64ffaa413ea33202f42e4`. Nästa position 25 478; 52 377 återstår. Se `2026-11-30-reviewed-core-gap-0207-position-25358-25477-report.md` och underlagen.

## 2026-11-30 – batch 206 (position 25 238–25 357)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 76 direkta källmatchningar, 23 referensnycklar (23/23 live-matchade mot 18 ägare) och 21 äldre nyckelvägar. 18 översättningar sparades och verifierades via API; två retroaktiva Reolink-referensägare och 11 berörda referensvärden uppdaterades/verifierades. 60 direkta källmatchningar och övriga 23 referenser lämnades oförändrade. Tre historiska nyckelvägar matchar exakta aktuella översättningar; 18 kvarstår som saknade källvägar. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` passerade; Hunspell flaggade endast tekniska termer. Review-flaggor lämnades orörda eftersom kontot saknar review-behörighet. TMX: 63 968 poster, SHA-256 `fdb37e46483c0ce6191b121f10b1c37ac247804a8201a18cb52245cbbf923d31`. Nästa position 25 358; 52 497 återstår. Se `2026-11-30-reviewed-core-gap-0206-position-25238-25357-report.md` och underlagen.

## 2026-11-30 – batch 205 (position 25 118–25 237)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 67 direkta källmatchningar, 41 referensnycklar (41/41 live-matchade mot 29 ägare) och 12 äldre nyckelvägar. 35 översättningar sparades och verifierades genom API-återläsning; 32 direkta källmatchningar och samtliga 41 referenser lämnades oförändrade. Fyra historiska nycklar har exakt aktuell motsvarighet och deras befintliga värden verifierades; åtta borttagna nycklar saknar exakt aktuell motsvarighet och är dokumenterade för uppföljning. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` passerade; Hunspell flaggade endast produktnamn och tekniska identifierare. Review-flaggor lämnades orörda eftersom kontot saknar review-behörighet. TMX: 63 890 poster, SHA-256 `7ff1915f58ed0892f039a3d0aeb85724761282eb54776a8262015cae7ac74d30`. Nästa position 25 238; 52 617 återstår. Se `2026-11-30-reviewed-core-gap-0205-position-25118-25237-report.md` och underlagen.

## 2026-11-30 – batch 204 (position 24 998–25 117)

120 nycklar granskade på position 24 998–25 117 mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 91 direkta källmatchningar och 29 referensnycklar, samtliga 29/29 live-verifierade mot 24 ägare. 32 översättningar sparades och lästes tillbaka via API (30 källmatchningar och två referensmål); 61 källmatchningar och 27 referenser lämnades oförändrade. Inga äldre källvägar saknades i blocket. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` passerade och Hunspell flaggade inga vanliga svenska ord. Review-flaggor lämnades orörda eftersom kontot saknar review-behörighet. TMX: 63 781 poster, SHA-256 `3dcbeb5a8e6b172c4a14a1a4eb151f0215b153e296da160fff0fae091d67092e`. Nästa position 25 118; 52 737 återstår. Se `2026-11-30-reviewed-core-gap-0204-position-24998-25117-report.md` och underlagen.

## 2026-11-30 – batch 203 (position 24 878–24 997)

120 nycklar granskade på position 24 878–24 997 mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 89 direkta källmatchningar, 14 referensnycklar med 14/14 live-verifierade länkar mot 12 ägare och 17 äldre källvägar. 33 ändringar i blocket, åtta historiska nyckelvärden och en aktuell referensägare sparades och lästes tillbaka via API. 57 direkta källmatchningar lämnades oförändrade. Tio historiska strängar har nu en exakt aktuell ägarmotsvarighet (14 par); sju saknar en sådan. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` passerade och Hunspell flaggade inga vanliga svenska ord. Review-flaggor lämnades orörda eftersom kontot saknar review-behörighet. TMX: 63 667 poster, SHA-256 `b7e450b42942560d45393311d74c3da8276d4095967b1e3462e375ccf331ccd9`. Nästa position 24 998; 52 857 återstår. Se `2026-11-30-reviewed-core-gap-0203-position-24878-24997-report.md` och underlagen.

## 2026-11-30 – batch 202 (position 24 758–24 877)

120 nycklar granskade på position 24 758–24 877 mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 51 källmatchningar, 58 referensnycklar med 58/58 live-verifierade länkar mot 37 ägare samt 11 äldre källvägar. Samtliga 11 äldre vägar matchade en aktuell engelsk/svensk ägare. 16 korrigeringar i blocket och två retroaktiva korrigeringar sparades och lästes tillbaka via API. 35 källmatchningar lämnades oförändrade. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` passerade och Hunspell flaggade inga vanliga svenska ord. Review-flaggor lämnades orörda eftersom kontot saknar review-behörighet. TMX: 63 555 poster, SHA-256 `f37f26020aa7e8b30de67115f90c38e4a15dadfdc77ae7f302c038051833542d`. Nästa position 24 878; 52 977 återstår. Se `2026-11-30-reviewed-core-gap-0202-position-24758-24877-report.md` och underlagen.

## 2026-11-30 – batch 201 (position 24 638–24 757)

120 nycklar granskade på position 24 638–24 757 mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 67 källmatchningar, 36 referensnycklar med 36/36 live-verifierade referenslänkar och 17 rapporterade äldre källvägar. 23 översättningar sparades och återlästes via API (22 aktiva källposter och en historisk nyckel); 45 direkta källmatchningar lämnades oförändrade. De 17 gamla källvägarna spårades; nio hade minst en exakt aktuell engelsk/svensk motsvarighet och åtta saknade exakt aktuell källträff. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` passerade, Hunspell gav inga felträffar bland vanliga svenska ord. Review-flaggor lämnades orörda på grund av saknad behörighet. TMX: 63 439 poster, SHA-256 `b7c0ceaec307bc7bdeaed62c587441895231efab7568d6f02175cc05c7cb08e3`. Nästa position 24 758; 53 097 återstår. Se `2026-11-30-reviewed-core-gap-0201-position-24638-24757-report.md` och underlagen.

## 2026-11-30 – batch 200 (position 24 518–24 637)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 83 direkta källmatchningar, 20 live-verifierade referenslänkar och 17 historiska poster utan gammal källväg. Alla 17 var rapporterade sedan tidigare; två Ollama-nycklar matchades mot aktuella config-subentry-ägare och 15 kvarstår som spårbara historiska uppföljningar. 31 korrigeringar sparades och lästes tillbaka: 26 i blocket, två äldre Ollama-nycklar och tre ägarnycklar utanför blocket. Alla referenser matchar live; tomma mål: 0, pluraler: 0, platshållaravvikelser: 0. `svlang` passerade och Hunspell flaggade bara kod/platshållare/numeriska värden. Review-flaggor lämnades orörda på grund av behörighet. TMX: 63 326 poster, SHA-256 `7168eba5facfa26a7f46751c197b8b417a00b6baf87270cd22457d78bb80278e`. Nästa position 24 638; 53 217 återstår. Se `2026-11-30-reviewed-core-gap-0200-position-24518-24637-report.md` och underlagen.

## 2026-11-30 – batch 199 (position 24 398–24 517)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 22 direkta källmatchningar, 8 live-verifierade referenslänkar och 90 historiska nycklar utan äldre källväg. Alla 90 spårades i tidigare rapporter; 84 matchades live mot aktuell gemensam sensorklass och sex utan direkt motsvarighet dokumenterades som äldre uppföljningar. Tre aktiva strängar och en äldre VOC-klass rättades och lästes tillbaka via Lokalise API. Tomma mål: 0, pluralposter: 0, platshållaravvikelser: 0. `svlang` och Hunspell godkände texten. Hunspell fick termen `VOC-halt`; 22 regressionstester passerade, ingen release gjordes. Review-flaggor lämnades orörda på grund av kontobehörighet. TMX: 63 207 enheter, SHA-256 `c264aa0a3cae1b9851a91e09dcf80195ffc8f7432ef700270d533ea6a1841f6f`. Nästa position 24 518; 53 337 återstår. Se `2026-11-30-reviewed-core-gap-0199-position-24398-24517-report.md` och `*-historic-equivalents.json`.

## 2026-11-30 – batch 198 (position 24 278–24 397)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 92 källmatchningar, 25 live-verifierade referenslänkar och 3 historiska poster utan aktuell källväg. 39 korrigerade mål verifierades via Lokalise API; de inkluderar Roborock- och Statistics-strängar. 54 direktmatchade strängar granskades utan ändring. Alla 25 referenslänkar matchade sina mål live; tomma mål: 0, pluralposter: 0, platshållaravvikelser: 0. `svlang` och Hunspell godkände förslagen. Granskningsflaggor lämnades orörda eftersom kontot saknar review-behörighet. TMX: 63 089 enheter, SHA-256 `362b70fe3bc55a0b74f8f906240244249a0e9fac4d99c5b454b6c288f0199a1f`. Nästa position 24 398; 53 457 återstår. Se `2026-11-30-reviewed-core-gap-0198-position-24278-24397-report.md`.

## 2026-11-30 – batch 196 (position 24 038–24 157)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 77 källmatchningar, 34 referenser och 9 saknade källvägar (8 tidigare rapporterade). 28 ändringar sparades/återlästes; 52 direktmatchade värden verifierades oförändrade. Alla referenser matchade live; tomma mål: 0, pluralobjekt: 1 (one/other bevarade), platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,852 enheter, SHA-256 `5708f5bbbb28120f8f9bcc905fb0b66b6cad4d90645051084e5b892497926f71`. Validatorn korrigerades för plural-JSON. Nästa position 24,158; 53,697 återstår. Se `2026-11-30-reviewed-core-gap-0196-position-24038-24157-report.md`.

## 2026-11-30 – batch 195 (position 23 918–24 037)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 60 källmatchningar, 46 referenser och 14 tidigare rapporterade saknade källvägar. 33 ändringar sparades/återlästes; 30 direktmatchade värden verifierades oförändrade. Alla referenser matchade live; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,745 enheter, SHA-256 `a0300fc407235f6522aab2c1c7d93b01cd80fe4da622a40df689855b79af3f27`. Nästa position 24,038; 53,817 återstår. Se `2026-11-30-reviewed-core-gap-0195-position-23918-24037-report.md`.

## 2026-11-30 – batch 194 (position 23 798–23 917)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 69 källmatchningar, 42 referenser och 9 tidigare rapporterade saknade källvägar. 25 ändringar sparades/återlästes; 49 direktmatchade värden verifierades oförändrade. Alla referenser matchade live; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,627 enheter, SHA-256 `f06a7cbdbd82d80f9bfbb296bac4b5cfcb8d270d11599f32917eb0ddaf4a31ee`. Nästa position 23,918; 53,937 återstår. Se `2026-11-30-reviewed-core-gap-0194-position-23798-23917-report.md`.

## 2026-11-30 – batch 193 (position 23 678–23 797)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 89 källmatchningar, 26 referenser och 5 tidigare rapporterade saknade källvägar. 14 ändringar sparades/återlästes; 76 direktmatchade värden verifierades oförändrade. Alla 26 referenser matchade live efter en korrigering av Mealie-fältet; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,511 enheter, SHA-256 `51607b9a2720a3c67991c1e65940b689b52f2e68fa8325cc7b720aae6b12425d`. Nästa position 23,798; 54,057 återstår. Se `2026-11-30-reviewed-core-gap-0193-position-23678-23797-report.md`.

## 2026-11-30 – batch 192 (position 23 558–23 677)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 92 källmatchningar, 26 referenser och 2 tidigare rapporterade saknade källvägar. 35 ändringar sparades/återlästes; 57 direktmatchade värden verifierades oförändrade. Alla 26 referenser matchade live; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan lämnades orörd på grund av kontobehörighet (`review: 0`), bekräftad av användaren. TMX: 62,412 enheter, SHA-256 `076bee3adfd6b2e3e74f4fcdc76dc770e45674aafa5b1006db563dffe8a4d92e`. Nästa position 23,678; 54,177 återstår. Se `2026-11-30-reviewed-core-gap-0192-position-23558-23677-report.md`.

## 2026-11-30 – batch 191 (position 23 438–23 557)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 74 källmatchningar, 23 referenser och 23 tidigare rapporterade saknade källvägar. 16 ändringar sparades/återlästes; 58 direkta värden verifierades oförändrade. Alla 23 referenser matchade live; tomma mål, pluralposter och platshållaravvikelser: 0. Reviewed-flaggan är blockerad av kontots behörighet (`review: 0`), bekräftad av användaren. TMX: 62,294 enheter, SHA-256 `1e27ee2dc007580226295954afb9d6fd65a7135acc630ff55d494dfbd6640116`. Nästa position 23,558; 54,297 återstår. Se `2026-11-30-reviewed-core-gap-0191-position-23438-23557.md`.

## 2026-11-30 – batch 190 (position 23 318–23 437)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 73 källmatchningar, 32 referenser och 15 tidigare rapporterade saknade källvägar. 38 textändringar sparades/återlästes; 35 direkta värden verifierades oförändrade. Alla referenser matchar live; tomma mål, pluralposter och platshållaravvikelser: 0. **Lokalise Reviewed-flagga kunde inte ändras**: API 403, kontobehörighet `review: 0`. TMX: 62,183 enheter, SHA-256 `b9e743ff997e90789e9f9d25f255ea8f3253b4cb460a4f10c580d24abd905839`. Nästa position 23,438; 54,417 återstår. Se `2026-11-30-reviewed-core-gap-0190-position-23318-23437.md` och `2026-11-30-reviewed-core-gap-0190-position-23318-23437-review-flag-blocked.json`.

## 2026-11-30 – batch 189 (position 23 198–23 317)

120 positioner granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 61 källmatchningar, 24 referenser och 35 tidigare rapporterade saknade källvägar. 25 ändringar sparades/återlästes; 36 direkta värden verifierades oförändrade. De 35 källvägarna finns som `source-path-follow-up` i TMX. Nya nycklar och retroaktiv MQTT-källsynk finns i `2026-11-30-lokalise-index-refresh-and-source-sync.md`. Tomma mål, pluralposter och platshållaravvikelser: 0. TMX: 62 081 enheter; SHA-256 `2010ad44a0595cda67ae4b93c5e1efc2279425aaa6a86fbfc86c4069832c3251`. Nästa position 23 318; 54 537 återstår. Se `2026-11-30-reviewed-core-gap-0189-position-23198-23317.md`.

## 2026-11-30 – batch 188 (position 23 078–23 197)

120 positioner granskade: 85 källmatchningar, 23 live-verifierade referenser och 12 tidigare rapporterade saknade källvägar. 30 ändringar sparades/återlästes; 55 direkta värden verifierades oförändrade. Inga tomma mål, pluralposter eller platshållaravvikelser. Fyra sent tillkomna Lokalise-nycklar verifierades och lades till i indexet. TMX efter batch 188: 61 958 enheter. Uppdaterad indexomfattning: 77 854 nycklar, 54 657 kvar efter batch 188. Se `2026-11-30-reviewed-core-gap-0188-position-23078-23197.md` och `2026-11-30-lokalise-index-refresh-and-source-sync.md`.

## 2026-11-30 – batch 188 (position 23 078–23 197)

120 positioner granskade: 85 källmatchningar, 23 live-verifierade referenser och 12 tidigare rapporterade saknade källvägar. 30 ändringar sparades/återlästes; 55 direkta värden verifierades oförändrade. Två Ecovacs-termer står som osäkra uppföljningar. Tomma mål, pluralposter och platshållaravvikelser: 0. TMX: 61 958 enheter; SHA-256 `9f9a47217159215f51dc99e0b4b2e92ea17a8e7b74323ffa797c96c4430ab49f`. Nästa position 23 198; 54 653 återstår. Se `2026-11-30-reviewed-core-gap-0188-position-23078-23197.md`.

## 2026-11-30 – batch 187 (position 22 958–23 077)

120 positioner granskade: 78 källmatchningar, 32 live-verifierade referenser och 10 historiskt rapporterade saknade källvägar. 31 ändringar sparades/återlästes, 47 direkta strängar verifierades oförändrade. Tomma mål, pluraler och platshållaravvikelser: 0. Hunspell-sv uppdaterades med *inod* och böjningar. TMX: 61 853 enheter; SHA-256 `417760431f7d886530d1cb2bfb4b8decaae234610b018ea19cd6ee5a596e9e5f`. Nästa position 23 078; 54 773 återstår. Se `2026-11-30-reviewed-core-gap-0187-position-22958-23077.md`.

## 2026-11-30 – batch 186 (position 22 838–22 957)

120 positioner granskade: 35 källmatchningar, 11 live-verifierade referenser och 74 historiskt rapporterade saknade källvägar. 12 ändringar sparades/återlästes; 23 direkta strängar verifierades oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 756 enheter; SHA-256 `300ce59d803ee8d49cd1f6b4398013f852e792455a24612ebff6b67e49f0c405`. Nästa position 22 958; 54 893 återstår. Se `2026-11-30-reviewed-core-gap-0186-position-22838-22957.md`.

## 2026-11-30 – batch 185 (position 22 718–22 837)

120 rader granskade: 66 källmatchningar, 34 live-verifierade referenser och 20 tidigare dokumenterade saknade källvägar. 19 ändringar i intervallet plus en retroaktiv Waze-korrigering sparades/återlästes; 47 direkta strängar oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 716 enheter; SHA-256 `51742fdea8a817ed617ed942053ec44c46e03c4d3fcf80bc5158fa4b5b196390`. Nästa position 22 838; 55 013 återstår. Se `2026-11-30-reviewed-core-gap-0185-position-22718-22837.md`.

## 2026-11-30 – batch 184 (position 22 598–22 717)

120 rader granskade: 51 källmatchningar, 40 live-verifierade referenser och 29 tidigare dokumenterade saknade källvägar. 14 rättelser sparade/återlästa; 37 direkta strängar oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 622 enheter; SHA-256 `9ebe12ea20f6b5da24ba4be54ce12fc8dfb065a2bb45a30fbee7105c82b4bc95`. Nästa position 22 718; 55 133 återstår. Se `2026-11-30-reviewed-core-gap-0184-position-22598-22717.md`.

## 2026-11-30 – batch 183 (position 22 478–22 597)

120 rader granskade: 78 källmatchningar, 34 live-verifierade referenser och åtta tidigare dokumenterade saknade källvägar. 34 rättelser sparade/återlästa; 44 direkta strängar oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 540 enheter; SHA-256 `1dbcdb819ec25d5e792f573b186b8add8673df75ca04fe386165e39ef817ec50`. Nästa position 22 598; 55 253 återstår. Se `2026-11-30-reviewed-core-gap-0183-position-22478-22597.md`.

## 2026-11-30 – batch 182 (position 22 358–22 477)

120 rader granskade: 81 källmatchningar, 30 live-verifierade referenser och nio tidigare rapporterade saknade källvägar. 21 ändringar sparade/återlästa; 60 direkta strängar oförändrade. Inga tomma mål, pluraler eller platshållaravvikelser. TMX: 61 428 enheter; SHA-256 `6c6c78647474b576195c8f780c45c12d55198f7964a6689ccc822274fedcf773`. `is_reviewed`-flaggan gav HTTP 403. Nästa position 22 478; 55 373 återstår. Se `2026-11-30-reviewed-core-gap-0182-position-22358-22477.md`.

# Home Assistant Core review status

