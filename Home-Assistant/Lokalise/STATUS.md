# Home Assistant Core Lokalise – aktuell status

Uppdaterad 2026-12-02. Se [aktuell granskningsstatus](CURRENT-STATUS-2026-12-02.md) och [täckningsaudit](2026-12-02-review-coverage-latest-dev.json). **68 771/68 771** aktuella Core-nycklar har granskningsspår; 18 tomma mål kompletterades och sparades i Lokalise. Kanonisk TMX validerar med 67 595 enheter, SHA-256 `505172c27de4615cad32220739057262d9f43f452bf92908006a1f030e80483a`. Huawei LTE-posten är färsk API-avstämd och synkad till TMX; Russound RIO korrigerades och API-lästes tillbaka. Tre ViCare-kategorier kvarstår semantiskt osäkra. Alexa Devices saknar fem aktiva strängkällor, Z-Wave JS saknar `signal_strength` i strängkällan; MQTT och Miele har fel i engelsk Core-källtext. Dessa är uppströmsuppföljningar, inte svenska mål som saknas i Lokalise. UniFi Protect-noteringarna är historiska och saknar aktuell Core-källväg.

---

# Historiska status- och batchanteckningar

# Home Assistant Core Lokalise – aktuell status

Uppdaterad 2026-12-01 efter batch 0299. 120/120 poster granskades i position 36 398–36 517; 22 ändringar sparades och API-lästes tillbaka. Nästa position: **36 518**. Alla 120 har `is_unverified=false`; `is_reviewed` nekades av API med 403.

Senaste rapport: [`2026-12-01-reviewed-core-gap-0299-position-36398-36517/report.md`](2026-12-01-reviewed-core-gap-0299-position-36398-36517/report.md). HA/MA-TMX-filer ligger direkt i `swedish-tm`-roten.

---

# Home Assistant Core Lokalise – löpande status

Uppdaterad 2026-12-01. Granskningen fortsätter; Core är inte färdiggranskat. Senaste batch 0298 täckte positionerna 36 278–36 397: 120/120 rader granskades och nio ändringar sparades/lästes tillbaka. 28 referenser verifierades live. Nästa position: **36 398**. Lokalise-indexet innehåller 77 969 nycklar; positionsmarkören är inte antalet återstående ogranskade nycklar.

Rapporter ligger i `yeager/translations/Home-Assistant/Lokalise`. HA/MA-TMX-filer ligger direkt i roten av `yeager/swedish-tm`. [Senaste batchrapport](2026-12-01-reviewed-core-gap-0298-position-36278-36397/report.md), [radtabell](2026-12-01-reviewed-core-gap-0298-position-36278-36397/rows.md), [samlad Core-status](CORE-REVIEW-STATUS.md).

# Home Assistant Core Lokalise – löpande status

Uppdaterad 2026-12-01. Granskningen fortsätter; Core är inte färdiggranskat. Senaste batch 0290 täckte indexpositionerna 35 318–35 437 (120/120 granskade; 1 ändring sparad/readback; 21 referenser verifierade; 8 källbortfall dokumenterade). Nästa position: **35 438**. Det uppdaterade Lokalise-indexet innehåller 77 927 nycklar, så positionsmarkören ska inte behandlas som antal kvarvarande ogranskade nycklar. Root-only HA/MA TMX-filer finns direkt i roten av `yeager/swedish-tm`; granskningsrapporter finns i `yeager/translations`.

Se [aktuell batchrapport](2026-12-01-reviewed-core-gap-0290-position-35318-35437/report.md), [radradstabell](2026-12-01-reviewed-core-gap-0290-position-35318-35437/rows.md) och [samlad Core-status](CORE-REVIEW-STATUS.md).

## 2026-11-30 – batch 215 (position 26 318–26 437)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 88 direkta källmatchningar, varav 84 tidigare orapporterade; 21 referenser (21/21 live-matchade mot 15 ägare); 11 historiska källvägar, varav tio har verifierad aktiv motsvarighet och en WeHeat-post saknar exakt mål. 36 rättelser sparades och API-återlästes. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` utan skrivregel- eller anglicismfynd. Hunspell-SV kompletterades med `Varmvattenhysteres`, `frånslag`, `Zigbee-flashläge` och `17TRACK`-former; testsviten 22/22 godkänd. Den samlade kanoniska TMX-filen validerar med 64 516 enheter efter live-avstämning mellan de två tidigare TMX-kopiorna. Nästa position 26 198; 51 657 återstår. Se `2026-11-30-reviewed-core-gap-0213-position-26078-26197.md` och JSON-underlagen.

# Home Assistant Core review status

Latest completed batch: 215 (positions 26,318–26,437). Next: 26,438. 51,443 Lokalise index positions remain. Batch 215 saved 47 changes with API read-back; all 20 live references matched. The canonical TMX validates at 64,597 units. The index was refreshed after this batch and now contains 77,880 keys (26 new tail keys). See `Lokalise/CORE-REVIEW-STATUS.md` and `Lokalise/2026-11-30-reviewed-core-gap-0215-position-26318-26437.md`.

## 2026-11-30 – batch 212 (position 25 958–26 077)

120 poster granskade mot Core `45570187c1096169efe67aad1dcf0890aef6f935`: 100 direkta källmatchningar, varav 83 tidigare orapporterade; 14 referenser (14/14 live-matchade mot 13 ägare); 6 historiska källvägar utan aktiv källa, varav två har verifierad aktuell motsvarighet. 29 rättelser sparades och API-återlästes. Fyra äldre emonCMS-poster behöver fortsatt källuppföljning. Tomma mål: 0; pluraler: 0; platshållaravvikelser: 0. `svlang` utan skrivregel- eller anglicismfynd. Hunspell-SV kompletterades med `rumsbörvärde` och `röstkön`; testsviten 22/22 godkänd. TMX formatvaliderad: 60 539 enheter. Nästa position 26 078; 51 777 återstår. Se `2026-11-30-reviewed-core-gap-0212-position-25958-26077.md` och JSON-underlagen.

# Home Assistant Core review status

Latest completed batch: 181 (positions 22,238–22,357). Next: 22,358. 55,493 index positions remain. See `Lokalise/CORE-REVIEW-STATUS.md` and `Lokalise/2026-11-30-reviewed-core-gap-0181-position-22238-22357.md`.

# Lokalise Core review status

Latest completed batch: 180 (positions 22,118–22,237). Next position: 22,238. 55,613 positions remain in the current index. Four changes were saved and read back. See `Lokalise/CORE-REVIEW-STATUS.md` and `Lokalise/2026-11-30-reviewed-core-gap-0180-position-22118-22237.md`.

# Home Assistant Core – aktuell granskningsstatus

Senast uppdaterad: 2026-11-29

Aktuell upstream-källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a` (`home-assistant/core`, `dev`).

Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`.

## Aktuell status

Aktuell Core-källa har 68 569 strängnycklar. Ett färskt Lokalise-index innehåller 77 746 poster, varav 77 726 aktiva. 68 366 aktuella Core-nycklar har engelsk källa och svensk måltext; 203 nycklar saknas helt i Lokalise. Tidigare försök att skapa/importera nycklar nekades med HTTP 403. De 75 tidigare tomma svenska målen med aktuell källsträng har nu granskats, sparats och lästs tillbaka via API. 32 andra poster saknar användbar källa och är markerade för metadataåtgärd. Tre engelska källtexter skiljer sig från upstream; 9 360 aktiva Lokalise-nycklar saknar motsvarande aktuell Core-nyckel. Referensinventeringen gav noll olösta referenser.

Kanonisk Home Assistant-TMX validerar med 48 069 poster. HTML-terminologirapporten innehåller **282 termposter**, med kommentar på varje rad. Aktuell fullständig lista och källdrift finns i `2026-11-29-current-core-source-key-coverage.md`; radgranskning av de 75 tomma målen finns i `2026-11-28-empty-targets-75-reviewed.md` med API-readback och TM-manifest.

Den tidigare delta-kön med 3 310 poster är avstämd (2 797 exakta historiska granskningar, 512 följdgranskningar, inga aktiva delta). Det betyder inte att de 203 saknade källnycklarna har importerats. HA Core-arbetet är inte klart.

## Senaste fortsättning · 2026-11-29

### Granskningslucka 46 · 2026-11-29

120 positioner (6158–6277): 48 direkta källmatchningar, 47 live-referenser och 25 historiska nycklar utan direkt källväg. Arton historiska nycklar mappades till elva aktiva nycklar; sju följs upp som historiska. Tjugotvå översättningsvärden sparades och API-återlästes. Referenser 47/47, platshållare 120/120, tomma mål 0, pluraler 0. Tidigare språkrapporter återanvändes för 21 nycklar. `svlang` gav inga skrivregelfel eller anglicismer; Hunspell-termerna uppdaterades och pushades till `codex/ha-core-terms-20261129` (`0ae3ebd`). TMX validerar med **47 881 poster**. Nästa indexposition: **6278**. Core-granskningen är inte klar. Se `2026-11-29-reviewed-core-gap-0046-position-06158-06277.md`, QA, manifest, referens- och aliasunderlag.

120 positioner (6278–6397): 64 direkta källmatchningar, 21 live-referenser och 35 historiska källvägar. Nitton äldre nycklar mappades till aktiva ägare; 16 följs upp historiskt. 25 översättningsvärden sparades och API-återlästes, inklusive två MQTT-referenser. Referenser 21/21, platshållare 120/120, tomma mål 0, pluraler 0. `svlang` gav inga skrivregelfel eller anglicismer; Hunspell-flaggor gäller platshållare och protokolltermer. TMX validerar med **47 984 poster**. Nästa indexposition: **6398**. Core-granskningen är inte klar. Se `2026-11-29-reviewed-core-gap-0047-position-06278-06397.md` och JSON-underlagen.

## Historisk batchlogg från äldre käll- och API-snapshot

### Senaste batch · 2026-11-28

Block **77 057–77 176**: 120/120 granskade (100 direkta och 20 referenser till 20 mål); inga tidigare granskningsspår. 33 tomma texter kompletterades; 50 Lokalise-ID:n sparades eller rättades, med fem ytterligare aliasvärden som ändrades via referensmål. Platshållare 120/120, inga pluralnycklar. `svlang`: inga skrivregel- eller anglicismträffar. Hunspell: tekniska identifierare/egennamn granskades och `apné-hypopné-index` lades till i ordböckerna; tester 19/19. TMX validerar med 41 849 enheter. Se `2026-11-28-reviewed-core-77057-77176.md` och JSON-underlagen.

### Senaste batch · 2026-11-28

Block **76 817–76 936**: 120/120 granskade (23 direkta och 97 referenser till 89 mål); 24 nycklar hade tidigare granskningsdata. Sjutton ändringar sparades och lästes tillbaka. Referenser 97/97, platshållare 120/120, pluralnycklar 0. `svlang` gav noll skrivregel- och anglicismträffar. Hunspell flaggade först `Programfas`; termen verifierades mot tidigare HA-användning, lades till båda ordböckerna och regressionstestet. Hunspell-testsvit 19/19. TMX validerar med 41 604 enheter. Se `2026-11-28-reviewed-core-76817-76936.md` och JSON-underlagen.

### Senaste batch · 2026-11-28

Block **76 697–76 816**: 120/120 granskade (109 direkta, 11 referenser), varav 81 hade tidigare dataregistreringar; 16 nycklar förekom i tidigare löpande rapporttext. Fyra ändringar sparades och lästes tillbaka. Referenser 11/11, platshållare 120/120, pluralnycklar 0. Termkontroll med svlang gav noll skrivregel- och anglicismträffar; Hunspell-SV och utökad ordlista flaggade inga måltermer. TMX validerar med 41 508 enheter. Se `2026-11-28-reviewed-core-76697-76816.md` och JSON-underlagen.

- Batch 55,577–55,696: 97 direkta strängar, 17 referenser och sex tidigare dokumenterade källvägar utan aktuell skalär text radgranskades. 35 rättelser sparades/lästes tillbaka, inklusive GitHub-referenssynkning och borttagning av sex obefogade UniFi-platshållare. Referenser 17/17 och platshållare 120/120. Manifest 114 poster. Nästa position 55 697; 21 960 återstår. Se `2026-11-27-reviewed-core-55577-55696.md` och JSON-underlagen.

- Batch 55,457–55,576: 76 direkta källsträngar, 43 referenser och en tidigare dokumenterad källväg utan aktuell skalär text radgranskades. Fem rättelser och en retroaktiv Fumis-rättning sparades/lästes tillbaka. Referenser 43/43; platshållare 120/120. TM-manifest 120 poster live-verifieras. Nästa position 55 577; 22 080 återstår. Se `2026-11-27-reviewed-core-55457-55576.md` och JSON-underlagen.


- Batch 55,337–55,456: 60 direkta strängar, 40 referenser och 20 tidigare dokumenterade rader utan aktuell skalär källväg radgranskades. Inga aktiva ändringar krävdes. Alla 40 referenser matchade; platshållare 120/120, inga pluraler. TM-manifest 100 aktiva poster. Victron Sustain/Sustain alt kvarstår som termuppföljning. Nästa position 55 457; 22 200 återstår. Se `2026-11-27-reviewed-core-55337-55456.md` och JSON-underlagen.

- Batch 55,097–55,216: 61 nya direkta strängar, 33 tidigare granskade direkta strängar, 20 referenser och sex historiska källvägar radgranskades. 30 rättelser sparades/lästes tillbaka; alla 20 referensmål matchade live. Platshållare 120/120, inga pluralnycklar. TM-manifest 114 aktuella poster; sex äldre icke-skalära källvägar dokumenterades separat. Nästa position 55,217; 22,440 återstår. Se `2026-11-27-reviewed-core-55097-55216.md` och JSON-underlagen.


- Batch 54 977–55 096: 69 nya direkta strängar granskade, 28 tidigare granskade direkta strängar återanvändes, 16 referenser matchade och sju historiska nycklar följdes upp. 23 ändringar och en referenssynkning sparades/lästes tillbaka. Platshållare 113/113 källaktuella strängar; en gammal Denon-parent med JSON-innehåll exkluderades ur TMX. Manifest 119 poster verifierat. TMX validerar med 35 752 enheter (35 521 Lokalise-ID, 231 historiska). Hunspell uppdaterades med Russound och laddeffekt; tester 19/19. Nästa position 55 097; 22 560 återstår. Se `2026-11-27-reviewed-core-54977-55096.md` och JSON-underlagen.

- Batch 54 857–54 976: 24 nya direkta strängar och 24 tidigare granskade direkta rader kontrollerades, 58 referenser matchade live och 14 historiska nycklar utan aktuell källväg återfanns i tidigare rapporter. Fem förbättringar sparades/lästes tillbaka. Platshållare 120/120; inga pluralnycklar. Manifest verifierat för 120 poster; TMX 35 753 poster. Nästa position 54 977; 22 680 återstår. Se `2026-11-27-reviewed-core-54857-54976.md` och JSON-underlagen.

- Batch 54 737–54 856: sex nya direkta strängar verifierade, 13 tidigare granskade direkta strängar återanvändes, 79 referenser matchade live och 22 tidigare rapporterade nycklar saknar aktuell källväg. Inga ändringar behövdes. Platshållare 120/120; inga pluraler. Manifest verifierat för 120 poster; TMX 35 753 poster. Nästa position 54 857; 22 800 återstår. Se `2026-11-27-reviewed-core-54737-54856.md` och JSON-underlagen.

- Batch 54 617–54 736: 43 nya direkta strängar granskade, 33 tidigare granskade direkta strängar återanvändes, 24 referenser matchade och 20 tidigare rapporterade nycklar saknar aktuell källväg. 23 ändringar och en aliasrättning sparades/lästes tillbaka. Platshållare 120/120; inga pluralnycklar. Manifest verifierat för 120 poster; Hunspell 19/19 tester (286 undertester); TMX 35 753 poster. Hunspell fick `foderautomat`, `utfodringsschema` och böjningar samt Tuya. Nästa position 54 737; 22 920 återstår. Se `2026-11-27-reviewed-core-54617-54736.md` och JSON-underlagen.

- Batch 54 497–54 616: 69 nya direkta strängar granskade; 14 tidigare granskade direkta rader återanvändes; 29 referenser matchade efter live-uppdaterad kontroll och åtta tidigare rapporterade nycklar saknar aktuell källväg. 22 ändringar i intervallet och 10 retroaktiva Yamaha/Music Assistant-synkningar sparades/lästes tillbaka. Platshållare 120/120, inga pluraler. Manifest verifierat för 130 poster. TMX 35 753 enheter. Två Yamaha-lägesnamn har öppna termuppföljningar. Nästa position 54 617; 23 040 återstår. Se `2026-11-27-reviewed-core-54497-54616.md` och JSON-underlagen.

- Batch 54 377–54 496: 50 nya direkta strängar granskade; 27 tidigare granskade direkta strängar återanvändes; 19 referenser matchade live och 24 tidigare rapporterade historiska nycklar saknar aktuell källväg. 28 ändringar i batchen och sju relaterade retroaktiva rättelser sparades/lästes tillbaka. Platshållare 120/120; inga pluraler. Live-manifest verifierat för 127 poster. TMX 35 753 enheter; kopior byteidentiska. Nästa position 54 497; 23 160 positioner återstår. Se `2026-11-27-reviewed-core-54377-54496.md` och JSON-underlagen.

- Batch 54 257–54 376: 46 new direct strings reviewed, 16 previously reviewed source-current strings revalidated, 25 references live-checked and 33 earlier-reported source-absent keys tracked. Fourteen edits were saved/read back. Placeholders 120/120; all 25 reference targets match. svlang writing rules passed; Hunspell flagged only code literals. TMX refreshed and validates with 35,753 entries; two Victron phase-compensation terms remain a terminology follow-up. Next position 54 377; 23,280 index positions remain. See `2026-11-27-reviewed-core-54257-54376.md` and JSON evidence.
- Batch 54 137–54 256: 28 nya direkta strängar, 16 tidigare granskade oförändrade rader, 32 referenser och 44 historiska nycklar utan aktuell källväg kontrollerades. Nio ändringar i intervallet och tio retroaktiva rättelser för Dynamic ESS sparades och lästes tillbaka. Alla referenser matchar; platshållare 120/120. Victrons svenska manual styrker produktnamnet Dynamic ESS och termen schema; HA-glossariet uppdaterades. Nästa position 54 257; 23 400 indexpositioner återstår. Se `2026-11-27-reviewed-core-54137-54256.md` och JSON-underlagen.
- Batch 54 017–54 136: 31 nya direkta strängar granskades, nio tidigare granskade oförändrade återanvändes, 74 referenser till 46 mål matchades live och sex historiska poster saknar aktuell källväg. 19 rättelser sparades/lästes tillbaka, varav nio retroaktiva; platshållare 120/120. `fasföljdslarm` lades till i Hunspell. Två Roborock-termer flaggades för kontextkontroll. Se `2026-11-27-reviewed-core-54017-54136.md`.
- Batch 53 897–54 016: 33 nya direkta strängar granskades, 14 tidigare granskade oförändrade återanvändes, 29 referenser kontrollerades live och 44 historiska poster saknar aktuell källväg. Sju ändringar sparades/lästes tillbaka; alla alias matchar, platshållare 120/120. Se `2026-11-27-reviewed-core-53897-54016.md`.
- Batch 53 777–53 896: 24 nya direkta strängar granskades; 54 tidigare granskade och oförändrade strängar återanvändes, 19 referenser kontrollerades live och 23 historiska nycklar saknar aktuell källväg. 13 rättelser sparades/lästes tillbaka; alla 19 referenser matchade, platshållare 120/120. Därefter synkades Victron-termerna `Dynamic ESS` och `schema` retroaktivt enligt tillverkarens svenska manual. Se `2026-11-27-reviewed-core-53777-53896.md`.
- Batch 53 657–53 776: 37 direkta strängar, 80 referenser och tre tidigare dokumenterade källfrånvarande nycklar granskades. 25 ändringar inom intervallet och 10 retroaktiva ändringar sparades/lästes tillbaka. Alla 80 alias matchar, platshållare 120/120; Hunspell fick `bulkfas` och `MPPT`. Se `2026-11-27-reviewed-core-53657-53776.md`.
- Batch 53 417–53 536: 38 direkta källsträngar, 56 direkta referensalias samt 25 äldre Lokalise-vägar som mappades till aktuella number/select-källor radgranskades; en valutaenhet ($) saknar egen aktuell källtext och uteslöts ur TM. 32 korrigeringar sparades och återlästes. Samtliga 59 referenser (inklusive tre i ommappade vägar) matchar live, platshållare 120/120 och 120 ID/textpar lästes tillbaka. Hunspell-sv fick `råstatus` efter verifierad falsk positiv; ingen ny release. TMX validerar med 35 750 enheter (35 519 Lokalise-ID, 231 historiska), 119 manifestposter kontrollerades semantiskt. Nästa position 53 537; 24 120 positioner återstår. Se `2026-11-27-reviewed-core-53417-53536.md` och JSON-underlagen.
- Batch 53 297–53 416: 40 direkta källnycklar, 74 alias och sex tidigare dokumenterade källfrånvarande poster radgranskades. 24 ändringar i intervallet och 18 retroaktiva korrigeringar sparades/lästes tillbaka (13 delade Victron-mål med synkade alias och fem tidigare dokumenterade sensornamn). Alla 74 alias, platshållare 114/114 och 132 manifestposter verifierades live; inga pluraler. `svlang skrivregler` utan fel; individuella strängkontroller gav 10/10 utan naturlighets- eller skrivregelflaggor. Hunspell-sv kompletterades med `BMS`, `bulkladdning` och `Bulkfas`; ingen ny release. `Battery Safe` behölls som produktnamn; `Sustain`/`Sustain alt` kräver termuppföljning. TMX validerar med 35 750 enheter (35 519 Lokalise-ID, 231 historiska). Nästa position 53 417; 24 240 positioner återstår. Se `2026-11-27-reviewed-core-53297-53416.md` och JSON-underlagen.
- Batch 53 177–53 296: 48 direkta källnycklar och 60 referensalias radgranskades; 12 tidigare dokumenterade poster saknar aktuell källväg. 20 ändringar i intervallet och fem retroaktiva delade Victron-mål sparades/lästes tillbaka; fem alias följde målen. Alla 60 alias, platshållare 108/108 och 113 manifestposter verifierades live; inga pluraler. `svlang skrivregler` utan fel, `svlang check` 9,8/10. En Fritz!Box-etikett om “High / 6 GHz” är markerad för kontextkontroll. TMX validerar med 35 750 enheter (35 519 Lokalise-ID, 231 historiska). Nästa position 53 297; 24 360 positioner återstår. Se `2026-11-27-reviewed-core-53177-53296.md` och JSON-underlagen.
- Batch 53 057–53 176: 84 direkta nycklar, 13 referensalias och 23 tidigare dokumenterade källfrånvarande nycklar radgranskades. 35 direkta rättelser samt två retroaktiva Forecast.Solar-ändringar och ett automatiskt synkat OpenDisplay-alias sparades/lästes tillbaka. Alla 13 alias, platshållare 97/97 och manifestidentitet/text för 102 poster verifierades live; inga pluralnycklar. SMHI `Mixed/ice` kräver fortsatt semantisk uppföljning. TMX validerar med 35 750 enheter (35 519 Lokalise-ID, 231 historiska). Nästa position 53 177; 24 480 positioner återstår. Se `2026-11-27-reviewed-core-53057-53176.md` och JSON-underlagen.
- Batch 50 657–50 776: 113 aktuella nycklar (80 direkta och 33 alias) samt sju tidigare dokumenterade källfrånvarande poster granskades. 16 rättelser sparades och lästes tillbaka via API. Alla 33 alias och platshållare för samtliga aktiva poster matchar; inga pluraler. TMX validerar med 34 908 enheter, varav 34 677 Lokalise-ID och 231 historiska; live-manifest verifierades för samtliga 113 poster via API. Nästa position 50 777; 26 880 indexpositioner återstår. Se `2026-11-27-reviewed-core-50657-50776.md` och JSON-underlagen.
- Batch 50 537–50 656: 115 aktuella nycklar (85 direkta och 30 alias) samt fem tidigare dokumenterade historiska poster granskades. 31 direkta rättelser och två Victron BLE-aliasrättelser sparades/lästes tillbaka. Alla alias och platshållare matchar; inga pluraler. TMX validerar med 34 803 enheter, varav 34 572 Lokalise-ID och 231 historiska; manifest verifieras via API. Hunspell-sv fick `Dubbelmono`, `surroundkanal` och `surroundkanaler`; 19/19 tester passerade, utan ny release idag. Nästa position 50 657; 27 000 positioner återstår. Se `2026-11-27-reviewed-core-53177-53296.md` och JSON-underlagen.
- Föregående batch 50 417–50 536: 95 aktuella nycklar (59 direkta och 36 alias) samt 25 tidigare dokumenterade historiska poster granskades; 14 rättelser sparades/lästes tillbaka. TMX validerar med 34 701 enheter.
- Föregående batch 50 297–50 416: 78 aktuella nycklar (45 direkta och 33 alias) samt 42 tidigare dokumenterade historiska poster granskades; nio rättelser sparades/lästes tillbaka. TMX validerar med 34 618 enheter.
- Föregående batch 50 177–50 296: 101 aktuella nycklar (75 direkta och 26 alias) samt 19 tidigare dokumenterade historiska poster granskades; 17 direkta rättelser och ett automatiskt synkat Spotify-alias uppdaterades. TMX validerar med 34 552 enheter.
- Föregående batch 50 057–50 176: 78 aktuella strängar (59 direkta och 19 alias) samt 42 tidigare dokumenterade historiska poster granskades; 19 rättelser sparades/lästes tillbaka. TMX validerar med 34 460 enheter.
- Föregående batch 49 817–49 936: 95 källaktuella strängar, 16 referensalias och 9 historiska poster granskades. 60 direkta textändringar och 4 aliasändringar sparades/återlästes. Alla referenser matchade efteråt; platshållare 120/120. TMX validerade med 34 285 enheter. Se `2026-11-26-reviewed-core-49817-49936.md`.

- Batch 49 817–49 936: 95 aktuella Core-strängar och 16 referensalias granskades; 9 redan dokumenterade historiska nycklar saknar aktuell källväg. 60 direkta textändringar och 4 aliasändringar sparades och återlästes från Lokalise. Alla 16 referenser matchar efteråt, platshållare 120/120 och inga pluralformer. Hunspell-sv fick rättelser för `kodtolkning` och `mätstatus`; 19 tester passerar. TMX validerar med 34 285 enheter. Nästa position: 49 937. Se `2026-11-26-reviewed-core-49817-49936.md` med JSON-underlag.

- Senast behandlade Lokalise-position: **55 096** av 77 656 indexpositioner (cirka 70,1 %); 77 636 poster är aktiva. Nästa position: **55 217**; efter markören återstår **22 440** positioner. Källrevision: `1d07105b760c73093145526a51758938e87cc658`.
- De äldre totalsiffrorna har inte omräknats efter nyare batcher och ska inte användas som aktuell kumulativ summering. Den kanoniska HA Core-TMX innehåller nu **35 753** enheter (35 522 Lokalise-ID och 231 historiska poster); de tre kopiorna är byteidentiska.
- Fullständiga rader, ändringsförslag, källvägar, referenser och live-ID:n finns i respektive daterade batchrapport; senaste rapport: `2026-11-27-reviewed-core-54977-55096.md` och fullständiga JSON-underlag.
- Batchen 29 131–29 250: 120/120 nycklar aktiva och källmatchande; **17** ändringar sparade och återlästa, **103** texter oförändrade. Nästa batch 29 251–29 370: 85 aktuella Core-nycklar granskade utan ändring och 35 källfrånvarande poster uteslutna. Batchen 29 371–29 490: 54 aktiva Core-nycklar, 2 ändringar, 52 oförändrade; 66 källfrånvarande. Batchen 29 491–29 610: 95 aktiva Core-nycklar, ett OpenAI-referensalias synkat, 94 oförändrade; 25 källfrånvarande. Batchen 30 617–30 736: 104 aktiva Core-nycklar, 31 ändringar och 73 oförändrade; 16 källfrånvarande. Batchen 30 737–30 856: 110 aktuella nycklar, varav två överlappande återverifierades; 33 nya ändringar och 75 oförändrade bland de 108 nya aktiva posterna; 10 källfrånvarande. 31/31 aliasmål matchar live efter synkning. Batchen 30 857–30 976: 115 aktuella nycklar, varav två tidigare granskade återverifierades; 6 ändringar och 107 oförändrade bland 113 nya aktiva poster; 5 källfrånvarande. 24/24 aliasmål matchar. Platshållare 115/115; inga pluraler. Batchen 30 977–31 096: 96 aktuella nycklar, varav 12 tidigare granskade återverifierades; 11 ändringar och 73 oförändrade bland de 84 nya aktiva posterna; 24 källfrånvarande. 23/23 aliasmål matchar. Platshållare 96/96; inga pluraler. Batchen 31 097–31 216: 120/120 aktuella nycklar, sju fanns i tidigare dokumentation; 35 förbättringar sparades och lästes tillbaka, 85 poster verifierades oförändrade. Sex tidigare TM-värden för ZHA-energifaser rättades. Inga alias, pluraler eller platshållaravvikelser. Batchen 31 217–31 336: 110 aktuella nycklar och 10 källfrånvarande; 14 förbättringar sparades och 96 mål verifierades oförändrade. 68/68 alias matchar live; platshållare 110/110; inga pluraler. Batchen 31 337–31 456: 110 aktuella nycklar, varav 14 återverifierade från tidigare rapporter; 41 korrigeringar och 65 oförändrade bland 106 nya aktiva. Tio redan kända historiska nycklar uteslöts. Alla 13 alias matchar live. Två Synology-referensmål korrigerades retroaktivt. Batchen 31 457–31 576: 108 aktuella nycklar, varav sju återverifierades från tidigare rapporter; 14 ändringar och 87 oförändrade bland 101 nya aktiva. Tolv tidigare rapporterade historiska nycklar uteslöts. Alla 17 alias matchar live; platshållare 108/108; inga pluraler.
- Liveverifiering för batchen bekräftade nyckelidentitet, engelsk källtext, svensk måltext och Lokalise-ID för 120/120 poster. Rapporten innehåller fullständiga nycklar och raderna med befintlig/föreslagen text.


### Senaste batch: 33 977–34 096

93 aktiva Core-nycklar och 27 historiska/källfrånvarande poster granskades. 25 mål sparades och lästes tillbaka, samt två NUT-temperaturalias uppdaterades efter ändring av delade mål. 68 aktiva texter verifierades utan ändring. Alla 45 referenser kontrollerades; 37 matchar direkt och åtta Whirlpool-alias följer dokumenterade TM-uppdateringar till framtida källpositioner. Platshållare 93/93, inga pluraler. 25 historiska poster var tidigare dokumenterade. Två exakta källvägar har flyttats och följs upp vid sina nya köpositioner. Rapport: `2026-11-26-reviewed-core-33977-34096.md` med JSON-underlag. Nästa position: **34 097**.

### Senaste batch: 34 097–34 216

102 aktuella Core-nycklar, 18 historiska poster. 29 måltexter sparades och lästes tillbaka; 73 aktiva texter behölls. Alla 27 aliasreferenser matchar, platshållare 102/102 och inga pluraler. 30 tidigare granskade rader återfanns. Åtta Whirlpool-mål plus matchande alias synkades retroaktivt i Lokalise och TMX. `sv-home-assistant-core-lokalise-verified-canonical-2026-11-26.tmx` validerar med 23 010 enheter. Matter EVSE-termer och NUT `Floating` är noterade för protokollkontroll. Se `2026-11-26-reviewed-core-34097-34216.md` och JSON-underlaget. Nästa position: **34 217**.

### Senaste batch: 34 217–34 336

110 aktuella Core-nycklar och 10 källfrånvarande poster radgranskades. 16 ändringar i intervallet sparades och lästes tillbaka, plus ett NUT-referenstarget utanför intervallet; 94 aktiva mål i intervallet verifierades oförändrade. Alla 36 referenser matchar live-mål. Platshållare 110/110; inga pluraler. 14 nycklar återfanns i tidigare rapporter. TMX validerar med 23 118 enheter och varje aktiv manifestpost matchar. Hunspell-sv fick tillägget `ineffekt` i båda ordböckerna och regressionerna; 19/19 tester passerade. Se `2026-11-26-reviewed-core-34217-34336.md` med JSON-underlag. Nästa position: **34 337**.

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

110 aktuella Core-nycklar och 10 källfrånvarande poster radgranskades. 16 ändringar i intervallet sparades och lästes tillbaka, plus ett NUT-referenstarget utanför intervallet; 94 aktiva mål i intervallet verifierades oförändrade. Alla 36 referenser matchar live-mål. Platshållare 110/110; inga pluraler. 14 nycklar återfanns i tidigare rapporter. TMX validerar med 23 118 enheter och varje aktiv manifestpost matchar. Hunspell-sv fick tillägget `ineffekt` i båda ordböckerna och regressionerna; 19/19 tester passerade. Se `2026-11-26-reviewed-core-34217-34336.md` med JSON-underlag. Nästa position: **34 337**.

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

120/120 rader matchar aktuell Core-källa. 57 texter sparades och lästes tillbaka; 63 befintliga mål granskades utan ändring. Inga historiska poster eller alias i batchen, inga pluralnycklar, platshållare 120/120. Tidigare förslag om Fluss, Velbus, Telegram Bot, klimat- och luftfuktarutlösare synkades efter kontroll av aktuell källtext. TMX-manifestet liveverifierades och kanonisk TMX validerar med 19 571 enheter. Hunspell avslöjade falska flaggningar för `börvärdet`-former, `hysteresband` och KLF200-sammansättningar; verktygets dictionaries och regressioner uppdaterades, 19/19 tester passerade. Ingen ny Hunspell-release gjordes efter samma dags release `v2026.11.25`. Nästa position: 28 891. Se `2026-11-25-reviewed-core-28771-28890.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 28891–29010

120/120 poster matchar aktuell Core-källa. 40 översättningar ändrades, sparades och återlästes via Lokalise API; 80 lämnades oförändrade efter granskning. Inga alias, källfrånvarande poster eller pluralnycklar. Platshållare 120/120; svlang utan skrivregelfel. Liveverifierat manifest och TMX validerar med 19 688 enheter (19 457 Lokalise-ID, 231 äldre ID). Tidigare dokumenterade förslag för ljus-, lås-, VELUX-, väder- och sirensträngar hanterades efter ny källkontroll. Verktygsgranskningen lade till VELUX i Hunspell-sv; 19/19 tester passerade, ingen andra release samma dag. Nästa position: 29 011. Se `2026-11-25-reviewed-core-28891-29010.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 29011–29130

120/120 poster matchar aktuell Core-källa. 23 översättningar sparades och lästes tillbaka; 97 befintliga mål granskades och behölls. Inga alias, historiska poster eller pluralnycklar. Platshållare 120/120, svlang utan skrivregelfel och Hunspell utan kvarvarande stavningsvarningar. TMX-manifestet liveverifierades; kanonisk TMX validerar med 19 800 enheter. Tidigare förslag för temperaturtrösklar och KNX generisk flyttalstyp följdes upp. Rättade `datapunktstyp` till `datapunkttyp`. Hunspell-sv fick stöd och regressioner för DPT, PM1/PM2/PM4/PM10 och VOC, plus ord från föregående batcher; 19/19 tester passerade, ingen andra release samma dag. Nästa position: 29 131. Se `2026-11-25-reviewed-core-29011-29130.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 31937–32056

114 av 120 poster matchar aktiv Core-källa; 36 översättningar korrigerades, sparades och återlästes via Lokalise API. 70 andra aktiva mål verifierades oförändrade och åtta tidigare granskade aktiva mål återverifierades. Sex historiska källsaknade poster dokumenterades och uteslöts ur aktiv Core-TM. Alla nio referensalias matchar live-målen. Platshållare 114/114; inga pluralnycklar. `svlang skrivregler` gav inga träffar. Hunspell-signaler gäller märken, namn och kodtermer; ingen ny ordlisteterm behövdes. TMX validerar med 21 188 enheter efter 104 nettotillägg och tio uppdateringar. Se `2026-11-25-reviewed-core-31937-32056.md` och JSON-underlagen. Nästa position: 32 057.


## Fortsatt radgranskning 2026-11-25 – position 32057–32176

120/120 poster matchar aktuell Core-källa. 17 översättningar korrigerades, sparades och återlästes via Lokalise API; 100 andra mål verifierades oförändrade, varav tre tidigare rapporterade återverifierades. Alla 75 aliasreferenser matchar sina källmål och svenska live-mål. Platshållare 120/120; inga pluralnycklar. `svlang skrivregler` gav inga träffar. Hunspell flaggar kvar produktnamn och identifierare utan behov av ordlisteändring. TMX validerar med 21 307 enheter. Nästa position: 32 177. Se `2026-11-25-reviewed-core-32057-32176.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32177–32296

90 av 120 poster matchar aktuell Core-källa och granskades. 11 texter korrigerades, sparades och lästes tillbaka via Lokalise API; 79 aktiva mål verifierades oförändrade. De övriga 30 historiska nycklarna saknar aktuell källtext och är dokumenterade men exkluderade ur Core-TM. Alla 65 aktiva alias matchar sina engelska och svenska live-mål. Platshållare 90/90; inga pluralnycklar. `svlang skrivregler` gav inga träffar; Hunspell-flaggor är produktnamn, identifierare och platshållare. TMX validerar med 21 397 enheter. Nästa position: 32 297. Se `2026-11-25-reviewed-core-32177-32296.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32297–32416

104 av 120 rader matchar aktiv Core-källa; 16 källsaknade historiska poster var redan dokumenterade och uteslöts ur aktiv Core-TM. 32 aktiva mål korrigerades, sparades och lästes tillbaka; 72 verifierades oförändrade, varav sex tidigare granskade mål återverifierades. 40 aliasreferenser matchar källmål och svenska live-mål. Tre delade Habitica-texter och deras alias synkades. Platshållare 104/104; inga pluraler. `svlang skrivregler` gav inga träffar; Hunspell-flaggor gäller främst produktnamn, identifierare och platshållare. TMX validerar med 21 498 enheter. Nästa position: 32 417. Se `2026-11-25-reviewed-core-32297-32416.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32417–32536

116 av 120 rader matchar aktiv Core-källa; fyra historiska källsaknade poster var redan dokumenterade och lämnades utanför Core-TM. 33 aktiva måländringar sparades och lästes tillbaka; 83 verifierades oförändrade, varav en tidigare granskad. Alla 15 aliasreferenser matchar live. Platshållare 116/116; inga pluraler. `svlang skrivregler` gav inga träffar. Hunspell hade saknat korrekta ZHA-sammansättningar `eco-läge` och `hysteresläge`; båda ordböckerna och regressionstestet uppdaterades, 19/19 tester passerade. Ingen ny release gjordes samma dag. TMX validerar med 21 614 enheter. Två produktkontextfall (`Reverse` och Govee-effekten `Crossing`/scenetiketterna) är markerade för uppföljning i batchrapporten. Nästa position: 32 897. Se `2026-11-25-reviewed-core-32417-32536.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32537–32656

86 av 120 poster matchar aktiv Core-källa; 34 historiska poster utan aktuell källtext dokumenterades och uteslöts ur aktuell Core-TM. 23 aktiva mål ändrades, sparades och återlästes; 63 verifierades oförändrade. Två tidigare granskade aktiva mål återverifierades. Alla 15 referensalias matchar live. Platshållare 86/86; inga pluralnycklar. Korrigeringarna omfattar SmartThings-programfaser, maskinstatus och gasmätarens fält. SmartThings-dokumentationen verifierade gasmätarens värmevärde, mättidpunkt och normalstatus för kolmonoxiddetektorn ([Capabilities Reference](https://developer.smartthings.com/docs/devices/capabilities/capabilities-reference)). TMX validerar med 21 881 enheter (21 650 Lokalise-ID och 231 historiska). Nästa position: 32 897. Se `2026-11-25-reviewed-core-32537-32656.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32657–32776

113 av 120 poster matchar aktiv Core-källa; sju historiska poster saknar aktiv källtext och är uteslutna ur Core-TM. 39 tidigare rapporterade aktiva nycklar återverifierades; 17 mål ändrades, sparades och lästes tillbaka; 96 aktiva mål verifierades utan ändring. Av 31 referensalias matchar 28 delade live-mål. Tre kontextuella avvikelser granskades: rökdetektorns `clear` och `detected` behöver egna svenska uttryck trots delade CO-referenser, och lägesvärdet `stop` är substantivet ”Stopp” i stället för åtgärdsreferensens ”Stoppa”. Platshållare 113/113; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell-flaggor gäller främst produkt-/modellnamn. TMX validerar med 21 881 enheter (21 650 Lokalise-ID, 231 historiska). Validerarens tillåtna TM-statusar utökades med `revalidated-prior-review` och regressionstest lades till; 4/4 tester passerade. Robottillståndet `after`, robotläget `reserve` och torktumlarens `internal_care` behöver produktkontext för finöversättning. Nästa position: 32 897. Se `2026-11-25-reviewed-core-32657-32776.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32777–32896

109 av 120 poster matchar aktiv Core-källa; elva historiska poster saknar aktuell källtext och uteslöts ur Core-TM. Inga aktiva nycklar behövde granskas dubbelt. 32 översättningar ändrades, sparades och lästes tillbaka; 77 aktiva mål verifierades oförändrade. Alla 51 källreferenser matchar live efter att Habiticas frekvensfält och deras gemensamma mål uppdaterades synkroniserat. Platshållare 109/109; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell-verktyget flaggade det korrekta svenska `uppgiftsalias` och dess former; båda ordlistorna och regressionerna uppdaterades, 19/19 tester passerade. Balboa-terminologi kontrollerades mot tillverkarens dokumentation för pumpfyllning vid start och felkoden `Hot fault`. TMX validerar med 21 881 enheter (21 650 Lokalise-ID, 231 historiska). Nästa position: 32 897. Se `2026-11-25-reviewed-core-32777-32896.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32897–33016

118 av 120 poster matchar aktuell Core-källa; två historiska poster utan aktuell källväg uteslöts ur Core-TM. 15 aktiva nycklar återverifierades från äldre rapporter; 34 måländringar sparades och lästes tillbaka och 84 mål verifierades utan ändring. Två tidigare korrigerade IronOS-översättningar förbättrades ytterligare. Alla 54 källreferenser matchar live efter synkning av Habiticas checklist- och påminnelsemål med alias. Platshållare 118/118; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell saknade de korrekta svenska sammansättningarna `checklistpunkt` och `lödspets`; båda ordlistorna och regressionerna uppdaterades, 19/19 tester passerade. TMX validerar med 21 984 enheter (21 753 Lokalise-ID, 231 historiska). Nästa position: 33 017. Se `2026-11-25-reviewed-core-32897-33016.md` och JSON-underlagen.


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

120/120 positioner radgranskades; 117 poster matchar aktuell Core-källa (23 direkta och 94 referenser), tre poster saknar aktuell källväg och matchar exakt 2026-11-24-snapshoten. 35 ändringar i intervallet sparades och lästes tillbaka; 82 aktiva texter verifierades oförändrade. Samtliga 94 referenser matchar live efter synkning. Dessutom rättades 27 delade Husqvarna-mål retroaktivt och lästes tillbaka. Lokalise verifierade 144 TM-manifestposter (117 aktuella + 27 retroaktiva). Kanonisk TMX validerar med 28 288 enheter. `svlang` fann inga skrivregelfel; Hunspell-sv fick verifierade Automower-termer och produktnamn, 19/19 tester passerade. Nästa position: **39 977**; 37 620 aktiva poster återstår efter markören. Rapport och komplett radräkning: `2026-11-26-reviewed-core-39857-39976.md`. Granskningen fortsätter.


### Terminologikorrigering: Husqvarna GeoFence

Efter kontroll av Husqvarnas svenska dokumentation korrigerades fyra tidigare sparade händelse-/sensortexter: två feltexter för GeoFence och två för området utanför GeoFence. Textändringarna återlästes från Lokalise och skrevs retroaktivt över i den kanoniska HA Core-TM. Se `2026-11-26-husqvarna-geofence-terminology-correction.md`. swedish-foss-terminology har nu två kontextbundna Husqvarna-termer, och Hunspell-sv känner igen egennamnet GeoFence. Ingen ny verktygsrelease gjordes.


### Senaste batch: 39 977–40 096

119 aktuella nycklar (67 direkta källmatchningar och 52 referenser) samt en äldre nyckel granskades rad för rad. 33 slutliga textändringar sparades och återlästes; 86 aktiva mål verifierades utan slutlig textändring. Två förkonditioneringsetiketter återställdes till den tydligare ursprungliga formuleringen efter termkontroll. Alla 52 referenser matchar sina 32 mål live. Den historiska raden matchar exakt exporten 2026-11-24 och uteslöts ur TM. Alla 119 manifestposter API-verifierades; TMX validerar med 28 404 enheter. svlang 0 skrivregelfel; Hunspell-sv 19/19 tester; swedish-foss-terminology 20/20 tester. Teslas svenska dokumentation bekräftar ”förkonditionering”; termen lades till projektordlistan. Nästa position: **40 097**; 37 501 aktiva poster återstår efter markören. Rapport: `2026-11-26-reviewed-core-39977-40096.md`.

Terminologiverifiering av Husqvarna GeoFence ledde till en separat retroaktiv korrigering av fyra tidigare texter; Lokalise, TMX och verktygsordlistorna har synkats. Se `2026-11-26-husqvarna-geofence-terminology-correction.md`.


### Senaste batch: 40 097–40 216

113 aktuella nycklar (81 direkta och 32 referenser) samt sju källfrånvarande äldre poster granskades rad för rad. De sju äldre raderna matchar exakt 2026-11-24-snapshoten och uteslöts ur aktuell TM. 34 slutliga ändringar i intervallet sparades och återlästes; 79 aktiva texter verifierades utan slutlig ändring. Alla 32 referenser matchar live efter synkning. Ett tidigare oansenligt 1-Wire-alias (`Sensed {id}`) rättades retroaktivt till `Ingångskanal {id}` efter kontroll av dess fullständiga nyckel och Home Assistants beskrivning av insignalskanalen. Totalt 114 TM-manifestposter (113 aktuella + 1 retroaktiv) verifierades mot Lokalise. Kanonisk TMX validerar med 28 517 enheter och spegelkopian är byteidentisk. `svlang`: inga skrivregelfel; Hunspell-sv 19/19 tester; swedish-foss-terminology 20/20 tester. Termbanken fick nio HA-termer, bland annat kontextbundna Fyta-gränsvärden, RMS-mätvärden och 1-Wire-kanaler. Nästa position: **40 217**; 37 388 aktiva poster återstår efter markören. Rapport: `2026-11-26-reviewed-core-40097-40216.md`.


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

120 positioner granskades: 83 aktuella direkta strängar, 30 referenser och sju historiska nycklar utan aktuell källväg; samtliga sju var tidigare dokumenterade. Fyra ändringar sparades och API-lästes tillbaka. Ett historiskt Fressnapf-telefonexempel synkades retroaktivt till +46 och verifierades i Lokalise. Alla 30 referenser matchar nu mål. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell-luckor för `torrent`-böjningar och `Airobot` rättades; 19/19 tester passerar. TMX validerar med 33 065 poster (32 834 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **46 337**; **31 204 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-46217-46336.md` och JSON-underlagen.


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

120 positioner granskades: 108 aktuella direkta strängar, 10 referenser och två historiska nycklar utan aktuell källväg; båda historiska nycklarna var tidigare dokumenterade. De direkta texterna behölls. Alla 10 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med NRGkick-/uHoo-termer och `fasförskjutningsfel`; 19/19 tester passerade utan ny release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 417**; **30 124 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47297-47416.md` och JSON-underlagen.


### Batch: 47 417–47 536

120 positioner granskades: 88 direkta aktuella strängar, 20 referenser och 12 historiska nycklar utan aktuell källväg; samtliga historiska nycklar fanns tidigare dokumenterade. En länktext om Device Database ändrades i Lokalise och API-lästes tillbaka. Alla 20 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Cloudflare-, Prana- och S3-termer; 19/19 tester passerade utan ny release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 537**; **30 004 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47417-47536.md` och JSON-underlagen.


### Batch: 47 537–47 656

120 positioner granskades: 94 direkta strängar, 23 referenser och tre tidigare dokumenterade historiska poster utan aktuell källväg. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick det återkommande svenska HVAC-ordet `förbikoppling`; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 657**; **29 884 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47537-47656.md` och JSON-underlagen.


### Batch: 47 657–47 776

120 positioner granskades: 70 direkta strängar, 25 referenser och 25 historiska poster utan aktuell källväg; alla historiska poster fanns tidigare dokumenterade. Tre Portainer-strängar korrigerades och API-lästes tillbaka. Alla 25 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick BTHome-sammansättningar; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 777**; **29 764 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47657-47776.md` och JSON-underlagen.


### Batch: 47 777–47 896

120 positioner granskades: 41 direkta strängar, 56 referenser och 23 tidigare dokumenterade historiska poster. En tidigare osparad WaterFurnace-förbättring, ”Looptemperatur” → ”Slingtemperatur”, sparades och API-lästes tillbaka. Alla 56 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick produkt- och tekniksammansättningar; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 897**; **29 644 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47777-47896.md` och JSON-underlagen.


### Batch: 47 897–48 016

120 positioner granskades: 91 direkta strängar, 16 referenser och 13 tidigare dokumenterade historiska poster. Två strängar korrigerades och API-lästes tillbaka, däribland en tidigare osparad WaterFurnace-term. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick Ghost-, SmartTub- och SocialWeb-former; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 017**; **29 524 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47897-48016.md` och JSON-underlagen.


### Batch: 48 017–48 136

120 aktuella Core-poster granskades: 63 direkta strängar och 57 referenser. Inga översättningar behövde ändras; samtliga referenser matchar. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med IntelliClima-, Globalping- och PTZ/SIP-termer; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 137**; **29 404 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48017-48136.md` och JSON-underlagen.


### Batch: 48 137–48 256

120 positioner granskades: 74 direkta strängar, 33 referenser och 13 tidigare dokumenterade historiska poster. Sex strängar korrigerades och API-lästes tillbaka. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Homevolt/Victron-fas- och låsplatstermer; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 257**; **29 284 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48137-48256.md` och JSON-underlagen.


### Batch: 48 257–48 376

120 positioner granskades: 78 direkta strängar, 33 referenser och nio tidigare dokumenterade historiska poster. Två översättningar korrigerades och API-lästes tillbaka, bland annat SmartThings Speed Booster till ”Kortare disktid”. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Immich, Splunk, AQI/MIME och relaterade termer; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 377**; **29 164 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48257-48376.md` och JSON-underlagen.


### Batch: 48 377–48 496

120 positioner granskades: 65 direkta strängar, 36 referenser och 19 historiska poster som redan fanns dokumenterade. Två översättningar korrigerades och API-lästes tillbaka, inklusive officiell svensk Microsoft Entra-terminologi. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick Entra-, IDrive e2-, appregistrerings- och relaterade termer; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 497**; **29 044 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48377-48496.md` och JSON-underlagen.


### Batch: 48 497–48 616

120 positioner granskades: 84 direkta strängar, 17 referenser och 19 tidigare dokumenterade historiska poster. Fem äldre referensmål uppdaterades retroaktivt; efter API-readback matchar alla 17 referenser. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick Mastodon-termer; 19/19 tester passerade utan release. TMX validerar med 33 306 poster (33 075 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 617**; **28 924 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48497-48616.md` och JSON-underlagen.


### Senaste batch: 48 617–48 736

120 positioner granskades: 84 direkta strängar, 25 referenser och 11 historiska poster som redan fanns dokumenterade. Sex MTA-strängar korrigerades; två Mastodon-mål uppdaterades retroaktivt så att samtliga referenser matchar. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Advantage Air, Daikin, Hypontech, Indevolt, MTA och Mealie-termer; 19/19 tester passerade utan release. TMX validerar med 33 308 poster (33 077 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 737**; **28 804 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48617-48736.md` och JSON-underlagen.


### Batch: 48,737–48,856

120 positioner jämfördes med aktuell Core-källtext och tidigare rapporter: 91 aktuella strängar och 25 referenser, samt 4 historiska poster utan aktuell källväg. Alla 4 historiska poster var dokumenterade sedan tidigare. Alla 25 referensmål matchar engelsk källtext och svensk live-översättning. 7 ändringar sparades och återlästes från Lokalise: - `component::indevolt::entity::sensor::bypass_input_energy::name`: **Bypass-ingångsenergi** → **Ingångsenergi via förbikoppling**. Ersätter oöversatt teknisk term med begriplig svensk benämning; energimätaren avser energi som går in via bypass-funktionen. - `component::indevolt::entity::sensor::bypass_power::name`: **Bypass-effekt** → **Effekt via förbikoppling**. Ersätter oöversatt teknisk term och beskriver effekten genom förbikopplingsvägen. - `component::indevolt::entity::sensor::energy_mode::state::outdoor_portable`: **Bärbar utomhus** → **Portabelt utomhusläge**. Översätter samtliga led och uttrycker att detta är ett läge för portabel användning utomhus; svensk sammansättning är etablerad. - `component::indevolt::entity::sensor::off_grid_output_energy::name`: **Off-grid utgångsenergi** → **Utgångsenergi vid fristående drift**. Tar bort kvarlämnad engelska och återger off-grid som fristående drift. - `component::teltonika::entity::sensor::band::name`: **{modem_name} Band** → **Frekvensband för {modem_name}**. Översätter Band till frekvensband och använder svensk ordföljd; modemnamnsplatshållaren bevaras. - `component::teltonika::entity::sensor::connection_type::name`: **{modem_name} Anslutningstyp** → **Anslutningstyp för {modem_name}**. Använder svensk ordföljd för dynamiskt modemnamn. - `component::teltonika::entity::sensor::operator::name`: **{modem_name} Operatör** → **Operatör för {modem_name}**. Översätter Operator och använder svensk ordföljd för modemnamnet. - Övriga 109 aktuella strängar behölls efter radgranskning. - Platshållare: 120/120 matchar. Pluralnycklar: 0. - `svlang skrivregler --enable-interpunktion`: inga skrivregelfel. Hunspell flaggade bara `name` i modem-platshållarsammanhang; lokala ord var godkända i både huvud- och utökat lexikon. - Verktygsträffarna användes som stöd. Ingen ordboksändring behövdes. Ingen release skapades. - Inga olösta referensmål eller osäkra korrigeringar kvarstår. Se `2026-11-26-reviewed-core-48737-48856.md` och dess JSON-underlag.

### Batch: 48,857–48,976

120 positioner granskades: 111 aktuella Core-nycklar och nio historiska poster utan aktuell källväg; alla nio fanns i tidigare dokumentation. 18 referenser matchar både engelsk källa och svensk referensmål. Alla 120 platshållaruppsättningar matchar; inga pluralnycklar. 4 ändringar sparades och återlästes från Lokalise. De två delade Ness Alarm-aliasen var redan synkade till `common::config_flow::error::cannot_connect` vid livekontrollen: - `component::ness_alarm::issues::deprecated_yaml_import_issue_cannot_connect::description`: **Konfigurering av {integration_title} via YAML är föråldrad och kommer att tas bort i en framtida version. Ett anslutningsfel uppstod när din konfiguration importerades. Korrigera din YAML-konfiguration och starta om Home Assistant, eller ta bort {domain} -nyckeln från din konfiguration och konfigurera integrationen via användargränssnittet.** → **Konfigurering av {integration_title} via YAML är föråldrad och kommer att tas bort i en framtida version. Ett anslutningsfel uppstod när konfigurationen importerades. Korrigera YAML-konfigurationen och starta om Home Assistant, eller ta bort nyckeln {domain} från konfigurationen och konfigurera integrationen via användargränssnittet.**. Rättar det oavsiktliga mellanrummet före -nyckeln och återger remove the {domain} key korrekt; nyckel är inte en del av domännamnet. - `component::ness_alarm::issues::deprecated_yaml_import_issue_unknown::description`: **Konfigurationen av {integration_title} via YAML är föråldrad och kommer att tas bort i en framtida version. Ett okänt fel uppstod när din konfiguration importerades. Korrigera din YAML-konfiguration och starta om Home Assistant, eller ta bort {domain}-nyckeln från din konfiguration och konfigurera integrationen via användargränssnittet.** → **Konfigurering av {integration_title} via YAML är föråldrad och kommer att tas bort i en framtida version. Ett okänt fel uppstod när konfigurationen importerades. Korrigera YAML-konfigurationen och starta om Home Assistant, eller ta bort nyckeln {domain} från konfigurationen och konfigurera integrationen via användargränssnittet.**. Gör formuleringen parallell med anslutningsfelsmeddelandet och tydliggör att {domain} är en nyckel i konfigurationen. - `component::duckdns::issues::deprecated_call_without_config_entry::description`: **Att anropa åtgärden `duckdns.set_txt` utan att ange en konfigurationspost är utfasad. Fältet `config_entry_id` kommer att vara obligatoriskt i en framtida version. Uppdatera dina automatiseringar och skript så att de istället inkluderar parametern `config_entry_id`.** → **Det är föråldrat att anropa åtgärden `duckdns.set_txt` utan att ange en konfigurationspost. Fältet `config_entry_id` kommer att krävas i en framtida version. Uppdatera dina automatiseringar och skript så att de inkluderar parametern `config_entry_id`.**. Flyttar utfasad från grammatisk bestämning av anropet till idiomatisk svensk sats; tar bort det överflödiga “i stället” eftersom källan säger include. - `component::duckdns::issues::deprecated_call_without_config_entry::title`: **Upptäckte föråldrad användning av åtgärd utan konfigurationspost** → **Föråldrat anrop av åtgärd utan konfigurationspost upptäckt**. Ger naturligare ordföljd och behåller innebörden att en åtgärd anropats utan konfigurationspost. - Övriga 107 aktuella strängar behölls efter granskning. - `svlang skrivregler --enable-interpunktion`: inga skrivregel- eller anglicismträffar. Hunspell flaggade endast `domain`, `entity`, `entry`, `title` och delar av källkodidentifieraren `duckdns.set_txt`; inga stavfel i svensk löptext. - Inga verktygsändringar behövdes i detta intervall. Ingen release skapades. - Inga olösta referenser eller osäkra förslag återstår. Se `2026-11-26-reviewed-core-48857-48976.md` och dess JSON-underlag.

### Batch: 48,977–49,096

120 positioner granskades: 111 aktuella Core-nycklar och nio historiska poster utan aktuell källväg; alla nio var redan dokumenterade. Alla 31 referenser matchar engelsk källa och svensk referensmål. Platshållare 120/120; inga pluralnycklar. En ändring blev ny i intervallet och sparades/återlästes från Lokalise; fem andra förbättringsförslag i detta intervall hade redan sparats av en parallell granskning och bekräftades i färska API-läsningar (deras ändringsrader och tidigare rapport ligger kvar oförändrade): - `component::influxdb::config::step::configure_v2::data_description::bucket`: **Namnet på lagringsbucketen.** → **Namnet på lagringshinken.**. Förklarar InfluxDB:s tekniska bucket som lagringshink i hjälpttext i stället för att lämna den oöversatt. - `component::energy::issues::entity_unexpected_unit_volume_flow_rate::description`: verifierades med den redan sparade texten **Följande entiteter har inte någon av de förväntade måttenheterna ({flow_rate_units}):**. Källan använder samma listplatshållare och pluralformen i listan var redan med. - `component::trane::entity::switch::hold::name`: redan sparad text **Manuell låsning** verifierades. Källkodens `hold`-brytare håller ett manuellt börvärde i stället för att följa schemat. - `component::indevolt::entity::number::inverter_input_limit::name`: redan sparad text **Gräns för växelriktarens ineffekt** verifierades. - `component::tessie::entity::sensor::charge_state_charge_port_latch::state::disengaged` och `...::engaged`: redan sparade texter **Olåst** respektive **Låst** verifierades mot laddportslåsets status, inte kabelns elektriska anslutning. - Övriga 105 aktiva strängar verifierades oförändrade. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell: inga svenska stavningsfel efter att kodidentifieraren i placeholdern maskats. - Inga ändringar behövdes i verktygen och ingen release skapades. - Inga osäkra förslag eller olösta referenser återstår. Se `2026-11-26-reviewed-core-48977-49096.md` och dess JSON-underlag.

### Batch: 49,097–49,216

120 positioner granskades: 106 aktuella Core-nycklar (64 direkta strängar och 42 referenser) samt 14 historiska poster utan aktuell källväg; alla 14 var redan dokumenterade. Alla referensmål matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. 4 korrigeringar sparades och återlästes från Lokalise: - `component::myneomitis::entity::select::pilote::state::comfort`: **Comfort** → **Komfort**. Översätter lägesnamnet till etablerad svensk term; övriga lägesnamn Eco/Boost är produktetiketter och lämnas oförändrade. - `component::myneomitis::entity::select::pilote::state::comfort_plus`: **Comfort +** → **Komfort +**. Översätter komfortläget och behåller plustecknet som del av lägesnamnet. - `component::myneomitis::entity::select::ufh::state::cooling`: **Kyler** → **Kylning**. Det här är ett tillstånds-/lägesnamn i en väljare, så svenskt substantiv passar bättre än verbformen Kyler. - `component::myneomitis::entity::select::ufh::state::heating`: **Värmer** → **Uppvärmning**. Det här är ett tillstånds-/lägesnamn i en väljare, så svenskt substantiv passar bättre än verbformen Värmer. - Övriga 102 aktuella strängar behölls efter radgranskning. Bland dem fanns 27 nycklar dokumenterade sedan tidigare, vilka återkontrollerades mot aktuell källa och livevärde. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell: inga stavningsanmärkningar. - Inga verktygsändringar behövdes och ingen release skapades. - Inga olösta referenser eller osäkra översättningsförslag kvarstår. Se `2026-11-26-reviewed-core-49097-49216.md` och dess JSON-underlag.

### Batch: 49,217–49,336

120 positioner granskades: 119 aktuella Core-nycklar (73 direkta strängar och 46 referenser) samt en historisk post utan aktuell källväg; den var redan dokumenterad. Alla referenser matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. 3 korrigeringar sparades och återlästes från Lokalise: - `component::trane::entity::climate::zone::state_attributes::fan_mode::state::circulate`: **Cirkulera** → **Cirkulation**. Fläktläget Circulate är en valbar driftfunktion; substantivet passar bättre än imperativformen Cirkulera. - `component::intelliclima::entity::select::fan_mode::state::alternate`: **Alternerande** → **Växlande**. Naturligare svensk benämning på fläktriktningen i väljaren. - `component::intelliclima::entity::select::fan_mode::state::reverse`: **Omvänd** → **Bakåt**. Återger omvänd rotationsriktning parallellt med Forward → Framåt. - Övriga 116 aktiva strängar verifierades efter radgranskning; 17 fanns i tidigare dokumentation och återkontrollerades. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell: inga stavningsanmärkningar. - Inga verktygsändringar behövdes och ingen release skapades. - Inga olösta referenser eller osäkra förslag återstår. Se `2026-11-26-reviewed-core-49217-49336.md` och dess JSON-underlag.

### Batch: 49,337–49,456

120 positioner granskades: 112 aktuella Core-nycklar (86 direkta strängar och 26 referenser) samt åtta historiska poster utan aktuell källväg; alla åtta fanns dokumenterade sedan tidigare. Alla referenser matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. 9 korrigeringar sparades och återlästes från Lokalise: - `component::bsblan::entity::button::sync_time::name`: **Synka tiden** → **Synkronisera tiden**. Använder standardformen för knappens åtgärdsnamn i Home Assistant. - `component::compit::entity::binary_sensor::airing::name`: **Luftning** → **Vädring**. Källan är en binärsensor av fönsterklass, så termen avser vädring snarare än luftning som HVAC-funktion. - `component::compit::entity::sensor::actual_buffer_temp::name`: **Faktisk bufferttemperatur** → **Uppmätt bufferttemperatur**. Mätvärdesnamn blir tydligare och naturligare med Uppmätt; skiljer faktisk temperatur från börvärde. - `component::compit::entity::sensor::actual_dhw_temp::name`: **Faktisk varmvattentemperatur** → **Uppmätt varmvattentemperatur**. Mätvärdesnamn blir tydligare och naturligare med Uppmätt; DHW betyder varmvatten. - `component::compit::entity::sensor::actual_hc_temperature_zone::name`: **Faktisk temperatur för värmekretsen {zone}** → **Uppmätt temperatur för värmekrets {zone}**. Gör sensornamnet idiomatiskt och bevarar zonens platshållare. - `component::compit::entity::sensor::actual_upper_source_temp::name`: **Faktisk övre källtemperatur** → **Uppmätt övre källtemperatur**. Byter den onaturliga sensorbeskrivningen Faktisk mot Uppmätt. - `component::openai_conversation::config_subentries::stt::entry_type`: **Tal-till-text** → **Taligenkänning**. Synkar med etablerad HA-term för Speech-to-text, som redan används för en annan STT-entitet i källans svenska TM. - `component::openai_conversation::config_subentries::stt::initiate_flow::reconfigure`: **Konfigurera om tjänst för tal-till-text** → **Konfigurera om tjänsten för taligenkänning**. Använder samma etablerade term och naturlig svensk nominalfras. - `component::openai_conversation::config_subentries::stt::initiate_flow::user`: **Lägg till tjänst för tal-till-text** → **Lägg till tjänst för taligenkänning**. Använder samma etablerade term konsekvent i hela STT-konfigurationsflödet. - Övriga 103 aktuella strängar behölls efter radgranskning. 31 aktuella nycklar fanns i tidigare dokumentation och återkontrollerades mot aktuell källa och Lokalise. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell flaggade endast `zone` ur en platshållare; ingen stavningsanmärkning i svensk löptext. - Inga verktygsändringar behövdes och ingen release skapades. - Inga olösta referenser eller osäkra förslag återstår. Se `2026-11-26-reviewed-core-49337-49456.md` och dess JSON-underlag.

### Batch: 49,457–49,576

120 positioner granskades: 115 aktuella Core-nycklar (101 direkta strängar och 14 referenser) samt fem historiska poster utan aktuell källväg; alla fem fanns dokumenterade sedan tidigare. Alla 14 referenser matchar engelsk källa och svensk måltext efter synkning. Platshållare 120/120; inga pluralnycklar. 10 korrigeringar sparades och återlästes från Lokalise: - `component::compit::entity::sensor::buffer_set_temperature::name`: **Inställd bufferttemperatur** → **Börvärde för bufferttemperatur**. Namn på ett inställt temperaturbörvärde; ”buffer set temperature” avser målvärde. - `component::compit::entity::sensor::co2_percent::name`: **CO2-procent** → **CO2-halt**. I källkoden har sensorn procentenhet och representerar koncentration; svensk term är halt. ASCII-formen behåller samma CO2-notation som källtexten och Home Assistant-gränssnittet. - `component::compit::entity::sensor::ventilation_alarm::state::damaged_exhaust_sensor`: **Skadad frånflödessensor** → **Skadad frånluftssensor**. Ventilationsfackterm; exhaust är frånluft, inte frånflöde. - `component::compit::entity::sensor::ventilation_alarm::state::damaged_supply_sensor`: **Skadad tillflödessensor** → **Skadad tilluftssensor**. Ventilationsfackterm; supply air är tilluft. - `component::roborock::entity::binary_sensor::detergent_empty::state::off`: **Tillgänglig** → **Tillgängligt**. Available beskriver här tvättmedel: tillgängligt medel. - `component::roborock::entity::binary_sensor::softener_empty::state::off`: **Tillgänglig** → **Tillgängligt**. Available beskriver här sköljmedel: tillgängligt medel. - `component::roborock::entity::select::drying_mode::state::quick`: **Snabb** → **Snabbtorkning**. Kort program för torkning; ”Quick” är tvetydigt som fristående alternativ. - `component::roborock::entity::binary_sensor::detergent_empty::state::on`: **Tomt** → **Tom**. Alias måste följa gemensam måltext common::state::empty. - `component::roborock::entity::binary_sensor::softener_empty::state::on`: **Tomt** → **Tom**. Alias måste följa gemensam måltext common::state::empty. - `component::compit::entity::sensor::charging_power::name`: **Laddningseffekt** → **Laddningsström**. I sensor.py är mätaren klassad som ström, med enheten milliampere; inte effekt. - Övriga aktuella strängar behölls efter radgranskning. Tidigare dokumenterade aktiva nycklar återkontrollerades mot aktuell källa och Lokalise. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell flaggade endast platshållare och tekniska termer och produktnamn, ingen stavningsanmärkning i svensk löptext. - Inga verktygsändringar behövdes och ingen release skapades. - Osäker referenstolkning: Roborock `Quick`-läge kontextualiserades till `Snabbtorkning`; enumdefinitionen ligger i ett externt bibliotek och kunde inte verifieras i checkouten. Se `2026-11-26-reviewed-core-49457-49576.md` och dess JSON-underlag.

### Batch: 49,577–49,696

120 positioner granskades: 117 aktuella Core-nycklar (112 direkta strängar och fem referenser) samt tre historiska poster utan aktuell källväg; alla tre fanns dokumenterade sedan tidigare. Alla fem referenser matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. En av de historiska posterna är helt tom i Lokalise och saknar aktuell källsträng. 19 korrigeringar sparades och återlästes från Lokalise: - `component::roborock::entity::select::program::state::air_refresh`: **Luftförnyelse** → **Luftuppfräschning**. Roborock-programmet Air Refresh återställer fräschören i kläder med luft; Luftförnyelse betyder i stället luftväxling. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::anti_allergen`: **Antiallergen** → **Antiallergiprogram**. Programnamn i tvättmaskinen; Antiallergiprogram uttrycker programmets funktion idiomatiskt. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::exo_40_60`: **Exo 40/60** → **Eco 40–60**. Roborocks officiella programlista kallar tvättprogrammet Eco 40-60; Exo är en källstavning som inte stämmer med produktnamnet. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::quick`: **Snabb** → **Snabbtvätt**. Wash program; Quick avser snabbtvätt. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::sanitize`: **Sanera** → **Desinfektion**. Tvättprogrammet Sanitize desinficerar textilier; sanera används främst om områden eller miljöer. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::silk`: **Silke** → **Siden**. Tvättprogram för sidenplagg; siden är den svenska beteckningen på silkestyg. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::zha::entity::number::closed_limit_lift::name`: **Lyftets stängda gränsläge** → **Gräns för lyft i stängt läge**. Gör gränsvärdets funktion och fönsterskyddets läge tydligare. - `component::zha::entity::number::closed_limit_tilt::name`: **Vinklingens stängda gränsläge** → **Gräns för vinkling i stängt läge**. Gör gränsvärdets funktion och fönsterskyddets läge tydligare. - `component::zha::entity::number::minimum_on_level::name`: **Lägsta på-nivå** → **Minsta ljusnivå vid påslagning**. Zigbee-attributet anger den minsta ljusnivå som sätts när lampan slås på; ”på-nivå” är oklart på svenska. Källa: [Zigbee2MQTT, Ubisys D1](https://www.zigbee2mqtt.io/devices/D1.html). - `component::zha::entity::number::open_limit_lift::name`: **Lyftets öppna gränsläge** → **Gräns för lyft i öppet läge**. Gör gränsvärdets funktion och fönsterskyddets läge tydligare. - `component::zha::entity::number::open_limit_tilt::name`: **Vinklingens öppna gränsläge** → **Gräns för vinkling i öppet läge**. Gör gränsvärdets funktion och fönsterskyddets läge tydligare. - `component::zha::entity::number::pir_o_to_u_delay::name`: **Fördröjning från upptaget till ledigt** → **Fördröjning från närvaro till frånvaro**. PIR-sensorns occupancy-status översätts tydligare som närvaro/frånvaro. - `component::zha::entity::number::pir_u_to_o_delay::name`: **Fördröjning från ledigt till upptaget** → **Fördröjning från frånvaro till närvaro**. PIR-sensorns occupancy-status översätts tydligare som frånvaro/närvaro. - `component::zha::entity::number::tilt_turn_time_close_to_open::name`: **Tid för vinkling (stängd till öppen)** → **Vinklingstid från stängt till öppet**. Kortare och naturligare parameteretikett; riktningen behålls. - `component::zha::entity::number::tilt_turn_time_open_to_close::name`: **Tid för vinkling (öppen till stängd)** → **Vinklingstid från öppet till stängt**. Kortare och naturligare parameteretikett; riktningen behålls. - `component::zha::entity::number::travel_time_close_to_open::name`: **Rörelsetid (stängd till öppen)** → **Rörelsetid från stängt till öppet**. Gör tidsintervallets riktning idiomatisk och tydlig. - `component::zha::entity::number::travel_time_open_to_close::name`: **Rörelsetid (öppen till stängd)** → **Rörelsetid från öppet till stängt**. Gör tidsintervallets riktning idiomatisk och tydlig. - `component::zha::entity::select::window_covering_type::name`: **Typ av fönstertäckning** → **Typ av fönsterskydd**. Fönsterskydd är en naturligare svensk samlingsbeteckning för jalusier, persienner och liknande täckningar. - `component::zha::entity::select::phase_control::name`: **Faskontroll** → **Fasstyrning**. Home Assistant-minnet har ”Fasstyrning för dimmer” för samma tekniska term; i den generiska etiketten används kortformen Fasstyrning. - Övriga 98 aktuella strängar behölls efter radgranskning. 18 aktuella nycklar fanns i tidigare dokumentation och återkontrollerades mot aktuell källa och Lokalise. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Efter verktygsuppdateringen flaggade Hunspell endast `Auto` och identifierarna/platshållarna `entity`, `entry`; inga svenska målord flaggades. - Roborock-programnamnen jämfördes med tillverkarens officiella [programlista](https://global.roborock.com/pages/washer-dryer-compare). Hunspell fick fyra verifierade ord/termer (`Duntvätt`, `vinklingstid`, `dimningsnivå`, `Fasstyrning`); 19/19 regressionstester passerade. Paketet släpptes inte på nytt eftersom dagens release redan gjorts. - Två osäkra poster kräver kontextuppföljning: `component::roborock::entity::select::program::state::heavy` (”Tung”; kan avse Heavy Duty) och `component::zha::entity::number::turnaround_guard_time` (”Vändningstid för vakt”; möjlig betydelse ”Väntetid vid riktningsbyte”). Se `2026-11-26-reviewed-core-49577-49696.md` och dess JSON-underlag.

### Batch: 49,697–49,816

120 positioner granskades: 104 aktuella Core-nycklar (81 direkta strängar och 23 referenser) samt 16 historiska poster utan aktuell källväg; alla 16 fanns dokumenterade sedan tidigare. Alla referenser matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. 15 korrigeringar sparades och återlästes från Lokalise: - `component::volvo::selector::service_param_image::options::exterior_back`: **Utsida, bak** → **Utvändig vy bakifrån**. Volvo services.py mappar detta till bildvinkel rear; etiketten beskriver vyn, inte karossdelen. - `component::volvo::selector::service_param_image::options::exterior_back_left`: **Utsida, vänster bak** → **Utvändig vy snett bakifrån från vänster**. Källkoden mappar till threeQuartersRearLeft. - `component::volvo::selector::service_param_image::options::exterior_back_right`: **Utsida, höger bak** → **Utvändig vy snett bakifrån från höger**. Källkoden mappar till motsatt bakre trekvartsvy. - `component::volvo::selector::service_param_image::options::exterior_front`: **Utsida, fram** → **Utvändig vy framifrån**. Volvo services.py mappar detta till bildvinkel front. - `component::volvo::selector::service_param_image::options::exterior_front_left`: **Utsida, vänster fram** → **Utvändig vy snett framifrån från vänster**. Källkoden mappar till threeQuartersFrontLeft. - `component::volvo::selector::service_param_image::options::exterior_front_right`: **Utsida, höger fram** → **Utvändig vy snett framifrån från höger**. Källkoden mappar till motsatt främre trekvartsvy. - `component::volvo::selector::service_param_image::options::exterior_side_left`: **Utsida, vänster sida** → **Utvändig vy från vänster**. Källkoden mappar detta till bildvinkeln left. - `component::volvo::selector::service_param_image::options::exterior_side_right`: **Utsida, höger sida** → **Utvändig vy från höger**. Källkoden mappar detta till bildvinkeln right. - `component::volvo::services::get_image_url::description`: **Hämtar URL:en för en eller flera fordonsspecifika bilder.** → **Hämtar URL:en till en eller flera bilder av fordonet.** Naturligare svenskt uttryck för länkar till bilbilder. - `component::volvo::services::get_image_url::fields::entry::description`: **Den post som bilderna för fordonet ska hämtas för.** → **Konfigurationsposten som bilderna ska hämtas för.**. Entry är Home Assistant-konfigurationsposten som identifierar Volvo-kontot. - `component::sonarr::services::get_wanted::name`: **Hämta saknade** → **Hämta saknade avsnitt**. Sonarr-tjänsten hämtar saknade/efterfrågade avsnitt; objektet bör anges i tjänstenamnet. - `component::anthropic::config_subentries::conversation::step::model::data::code_execution`: **Exekvering av kod** → **Kodkörning**. Etablerat och kort svenskt namn för möjligheten att låta modellen köra kod. - `component::anthropic::config_subentries::conversation::step::model::data_description::code_execution`: **Tillåt modellen att exekvera kod i en säker sandlådemiljö, vilket gör det möjligt att analysera data och utföra komplexa beräkningar.** → **Tillåt modellen att köra kod i en säker sandlådemiljö så att den kan analysera data och utföra komplexa beräkningar.**. ”Köra kod” är idiomatisk svenska; meningen blir rakare utan nominalfrasen ”vilket gör det möjligt”. - `component::hassio::exceptions::mount_reload_invalid_device::message`: **Enheten är inte en monteringspunkt för supervisor** → **Enheten är inte en monteringspunkt för Supervisor**. Supervisor är produktnamnet för Home Assistant-komponenten och skrivs med versal. - `component::hassio::services::mount_reload::name`: **Ladda om nätverkslagring** → **Ladda om monteringspunkten för nätverkslagring**. Källan anger att det är mount-punkten som laddas om, inte lagringsmediet generellt. - Övriga 89 aktuella strängar behölls efter radgranskning. 24 positioner hade tidigare dokumenterats och återkontrollerades mot aktuell Core-källa och Lokalise. - `svlang skrivregler --enable-interpunktion`: inga fel. Svengelska-kontrollen gav en falsk positiv träff på `backups` i ett bokstavligt kodexempel; inga engelska ord i svensk löptext. Hunspell flaggade endast identifierare/platshållare och enhetsbeteckningar. - Hunspell fick stöd för verifierade HA-ord och produktnamn (`Duntvätt`, `vinklingstid`, `dimningsnivå`, `Fasstyrning`, `Fully`, `Sonarr`, `Sonarr-post`, `Powerfox`, `Powerfox-tjänsten`). 19/19 tester passerade; ingen andra paketrelease samma dag. - Osäker term som kräver produktkontext: `component::smarttub::entity::sensor::blowout_cycle::name`; nuvarande `Utblåsningscykel` behålls tills SmartTub dokumenterar vad cykeln avser. Se `2026-11-26-reviewed-core-49697-49816.md` och dess JSON-underlag.

### Batch: 49,817–49,936

Alla 120 positioner radgranskades mot aktuell Core-källa och Lokalise. 95 strängar har direkt källtext och 16 är referensalias; samtliga 111 aktuella poster behölls i minnesmanifestet. Nio källfrånvarande poster var redan dokumenterade och uteslöts ur aktuellt TM. Alla 16 alias matchar sina engelska källor och svenska mål efter uppdatering. Platshållare stämmer för 120/120 positioner; inga pluralformer förekommer. **60 direkta måltexter och 4 referens-/retroaktiva mål uppdaterades i Lokalise, totalt 64 ändringar. Alla lästes tillbaka från API:t.** Övriga 35 aktuella direkttexter behölls efter granskning. Se `2026-11-26-reviewed-core-49817-49936.md` och dess JSON-underlag.

### Batch: 49,937–50,056

Alla 120 positioner matchade aktuell Core-källa. Samtliga 120 måltexter radgranskades; **99 ändringar sparades och återlästes från Lokalise**, och 21 befintliga översättningar behölls. Åtta poster hade dokumenterats tidigare och återkontrollerades mot källrevisionen och livevärdena. Inga aliasreferenser, saknade källor eller pluralformer förekom. Platshållare matchar för 120/120. Se `2026-11-27-reviewed-core-49937-50056.md` och dess JSON-underlag.

### Batch: 50,057–50,176

120 Lokalise-positioner granskades. 78 nycklar finns i aktuell Core-källa (59 direktöversatta och 19 aliasreferenser); 42 källfrånvarande poster har alla tidigare dokumenterats och uteslöts från aktuell TM. Alla 19 alias kontrollerades mot måltext och målöversättning. Platshållare: 78/78 matchar. Inga pluralnycklar. 19 ändringar sparades och lästes tillbaka via API; 59 befintliga mål verifierades live och behölls. Se `2026-11-27-reviewed-core-50057-50176.md` och dess JSON-underlag.

### Batch: 50,177–50,296

120 positioner granskades. 101 nycklar matchar aktuell Core-källa (75 direkta strängar och 26 alias); 19 källfrånvarande nycklar är alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 26 alias kontrollerades mot måltext och målöversättning. Platshållare matchar för 101/101 aktuella poster; inga pluralnycklar. 17 direkta rättelser sparades och lästes tillbaka via API. En referensöversättning uppdaterades automatiskt när dess mål ändrades, och återlästes. Totalt 18 mål ändrades; 83 översättningar behölls efter livegranskning. Se `2026-11-27-reviewed-core-50177-50296.md` och dess JSON-underlag.

### Batch: 50,297–50,416

120 Lokalise-positioner granskades. 78 nycklar matchar aktuell Core-källa (45 direkta och 33 alias); 42 källfrånvarande nycklar var dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 33 alias kontrollerades mot måltext och målöversättning. Platshållare matchar för 78/78 aktuella poster; inga pluralnycklar. Nio rättelser sparades och lästes tillbaka via API; 69 befintliga mål behölls efter granskning. Se `2026-11-27-reviewed-core-50297-50416.md` och dess JSON-underlag.

### Batch: 50,417–50,536

120 positioner granskades. 95 nycklar matchar aktuell Core-källa (59 direkta och 36 alias); 25 källfrånvarande nycklar har alla dokumenterats tidigare och uteslöts ur aktuell TM. Alla 36 alias kontrollerades mot måltext och målöversättning. Platshållare matchar för 95/95 aktuella poster; inga pluralnycklar. 14 rättelser sparades och lästes tillbaka via API; 81 befintliga mål behölls efter granskning. Se `2026-11-27-reviewed-core-50417-50536.md` och dess JSON-underlag.

### Batch: 50,537–50,656

120 positioner granskades. 115 nycklar matchar aktuell Core-källa (85 direkta och 30 alias); fem källfrånvarande nycklar är dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 30 alias kontrollerades mot måltext och målöversättning. Två Victron BLE-alias rättades så att de åter matchar sina larmmål. Platshållare matchar för 115/115 aktuella poster; inga pluralnycklar. 31 direkta rättelser och två aliasrättelser sparades och lästes tillbaka via API; 82 aktiva mål behölls efter granskning. Se `2026-11-27-reviewed-core-53177-53296.md` och dess JSON-underlag.

### Batch: 50,657–50,776

120 positioner granskades. 113 nycklar matchar aktuell Core-källa (80 direkta och 33 alias); sju källfrånvarande nycklar är tidigare dokumenterade och uteslöts ur aktuell TM. Alla 33 alias kontrollerades mot måltext och målöversättning och matchar. Platshållare matchar för samtliga 113 aktuella poster; inga pluralnycklar. 16 rättelser sparades i Lokalise och lästes tillbaka via API; övriga aktuella mål verifierades utan ändring. Se `2026-11-27-reviewed-core-50657-50776.md` och dess JSON-underlag.

### Batch: 50,777–50,896

120 positioner granskades. 118 nycklar matchar aktuell Core-källa (77 direkta och 41 referensalias); två källfrånvarande nycklar var tidigare rapporterade och uteslöts ur aktuell TM. Alla 41 alias kontrollerades före och efter synkning; samtliga matchar efteråt. Platshållare matchar för samtliga 118 aktuella poster; inga pluralnycklar. Sju ändringar sparades och lästes tillbaka via Lokalise API: fyra direkta och tre synkade alias. 23 poster fanns i tidigare rapporter; de jämfördes med live-data så avvikelser kunde upptäckas. Se `2026-11-27-reviewed-core-50777-50896.md` och dess JSON-underlag.

### Batch: 50,897–51,016

120 positioner granskades. 92 nycklar matchar aktuell Core-källa (74 direkta och 18 referensalias); 28 källfrånvarande nycklar var samtliga rapporterade sedan tidigare och uteslöts ur aktuell TM. Alla 18 alias och platshållare för samtliga 92 aktuella poster matchar; inga pluralnycklar. 13 ändringar sparades och lästes tillbaka via API. 45 poster fanns i tidigare rapporter och jämfördes med aktuell källtext och live-översättning. Se `2026-11-27-reviewed-core-50897-51016.md` och dess JSON-underlag.

### Batch: 51,017–51,136

120 positioner granskades. 85 nycklar matchar aktuell Core-källa (68 direkta och 17 referensalias); 35 källfrånvarande nycklar var alla tidigare rapporterade och uteslöts ur aktuell TM. Alla 17 alias, platshållare för samtliga 85 aktuella poster och nyckelidentiteter verifierades live; inga pluralnycklar. 12 rättelser sparades och lästes tillbaka via Lokalise API. 41 poster fanns i tidigare rapporter och jämfördes mot aktuell källa och live-data. Se `2026-11-27-reviewed-core-51017-51136.md` och dess JSON-underlag.

### Batch: 51,137–51,256

120 positioner granskades. 105 nycklar matchar aktuell Core-källa (54 direkta och 51 referensalias); 15 källfrånvarande nycklar var alla tidigare rapporterade och uteslöts ur aktuell TM. Alla 51 alias, platshållare för samtliga 105 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. 16 rättelser sparades och lästes tillbaka via Lokalise API. 26 poster fanns i tidigare rapporter och jämfördes med aktuell källa och live-översättning. Se `2026-11-27-reviewed-core-51137-51256.md` och dess JSON-underlag.

### Batch: 51,257–51,376

120 positioner granskades. 37 nycklar matchar aktuell Core-källa (25 direkta och 12 referensalias); 83 källfrånvarande nycklar var alla rapporterade sedan tidigare och uteslöts ur aktuell TM. Alla 12 alias, platshållare för samtliga 37 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Två rättelser sparades och lästes tillbaka via Lokalise API. 89 poster fanns i tidigare rapporter och jämfördes mot aktuell källa och live-text. Se `2026-11-27-reviewed-core-51257-51376.md` och dess JSON-underlag.

### Batch: 51,377–51,496

120 positioner granskades. 36 nycklar matchar aktuell Core-källa (28 direkta och 8 referensalias); 84 källfrånvarande nycklar var alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 8 alias, platshållare för samtliga 36 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. En språklig rättelse sparades och lästes tillbaka via Lokalise API. Air-quality-termer kontrollerades mot tidigare rapporter och verifierade TM-värden för att undvika dubbelarbete. Se `2026-11-27-reviewed-core-51377-51496.md` och dess JSON-underlag.

### Batch: 51,497–51,616

120 positioner granskades. 47 nycklar matchar aktuell Core-källa (36 direkta och 11 referensalias); 73 källfrånvarande nycklar var alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 11 alias, platshållare för samtliga 47 aktiva poster och manifestidentiteter verifierades live. Inga pluralnycklar eller textändringar behövdes. Tidigare rapporter och TM kontrollerades för att undvika dubbelarbete. Se `2026-11-27-reviewed-core-51497-51616.md` och dess JSON-underlag.

### Batch: 51,617–51,736

120 positioner granskades. 38 nycklar matchar aktuell Core-källa (30 direkta och 8 referensalias); 82 källfrånvarande nycklar var alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 8 alias, platshållare för samtliga 38 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Fyra Proxmox-etiketter rättades och lästes tillbaka via Lokalise API. Proxmox-koden bekräftar att dessa sensorer mäter kumulativa bytevärden. Övriga air-quality-, vattenvärmar- och illuminance-termer behölls efter kontextkontroll. Se `2026-11-27-reviewed-core-51617-51736.md` och dess JSON-underlag.

### Batch: 51,737–51,856

120 positioner granskades. 70 nycklar matchar aktuell Core-källa (57 direkta och 13 referensalias); 50 källfrånvarande nycklar var alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 13 alias, platshållare för samtliga 70 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. 13 rättelser sparades och lästes tillbaka via Lokalise API. Solarman-fälten jämfördes med tidigare godkända rapporter och integrationskällan; `act` rättades retroaktivt till `aktiv` i åtta energietiketter. Två andra riktade energinamn (positiv/omvänd) kräver kontroll av enhetens semantik innan eventuell ändring. Se `2026-11-27-reviewed-core-51737-51856.md` och dess JSON-underlag.

### Batch: 51,857–51,976

120 positioner granskades. 86 nycklar matchar aktuell Core-källa (54 direkta och 32 referensalias); 34 källfrånvarande nycklar var alla dokumenterade tidigare och uteslöts ur aktuell TM. Alla 32 alias, platshållare för samtliga 86 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Sex direkta rättelser (däribland två delade Proxmox-mål) och två referensalias uppdaterades och lästes tillbaka via Lokalise API. Se `2026-11-27-reviewed-core-51857-51976.md` och dess JSON-underlag.

### Batch: 51,977–52,096

120 positioner granskades. 103 nycklar matchar aktuell Core-källa (65 direkta och 38 referensalias); 17 källfrånvarande nycklar var dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 38 alias, platshållare för samtliga 103 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Fyra direkta ZHA-etiketter rättades samt Home Assistants ”Power on” från felaktiga ”Av” till ”Slå på” i gemensam nyckel, LG-alias och händelsetext. Alla sju Lokalise-poster lästes tillbaka. De två retroaktiva posterna utanför intervallet ingår i TM-manifestet. Se `2026-11-27-reviewed-core-51977-52096.md` och dess JSON-underlag.

### Batch: 52,097–52,216

120 positioner granskades. 45 nycklar matchar aktuell Core-källa (30 direkta och 15 referensalias); 75 källfrånvarande nycklar var dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 15 alias, platshållare för samtliga 45 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Tre rättelser sparades och lästes tillbaka via Lokalise API. Tidigare rapporter kontrollerades för att undvika dubbelarbete. Se `2026-11-27-reviewed-core-52097-52216.md` och dess JSON-underlag.

### Batch: 52,217–52,336

120 positioner granskades. 73 nycklar matchar aktuell Core-källa (64 direkta och 9 referensalias); 47 källfrånvarande nycklar var tidigare dokumenterade och uteslöts ur aktuell TM. Alla 9 alias, platshållare för samtliga 73 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Sex rättelser sparades och lästes tillbaka via Lokalise API. Se `2026-11-27-reviewed-core-52217-52336.md` och dess JSON-underlag.

### Batch: 52,337–52,456

120 positioner granskades. 118 nycklar matchar aktuell Core-källa (87 direkta och 31 referensalias); två källfrånvarande nycklar var dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 31 alias, platshållare för samtliga 118 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Tretton Chess.com-strängar rättades och lästes tillbaka. Telegrams gemensamma parse-mode-text ändrades och synkades till alla sju alias; samtliga åtta poster lästes tillbaka. De sju retroaktiva målen utanför intervallet ingår i TM-manifestet. Se `2026-11-27-reviewed-core-52337-52456.md` och dess JSON-underlag.

### Batch: 52,457–52,576

120 positioner granskades: 47 direkta nycklar, 32 referensalias och 41 nycklar utan motsvarande aktuell källtext. Samtliga 41 frånvarande nycklar förekommer i tidigare rapporter. De 32 aliasen verifierades mot live-mål i Lokalise; engelska och svenska matchar i alla fall. Platshållarkontroll passerade för alla 79 aktuella poster. Inga pluralformer fanns i batchen. 49 poster fanns i tidigare rapporter och kontrollerades mot aktuell källrevision och live-text. Inga ändringar behövde skickas till Lokalise i denna batch. Se `2026-11-27-reviewed-core-52457-52576.md` och dess JSON-underlag.

## Aktuell status – 2026-11-27

Senaste granskade position: **52,576** av 77 656. Nästa position: **52,577**; **25,080 positioner återstår**. 77 636 aktiva nycklar i totalomfånget; arbete fortsätter. Home Assistant Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`.


### Senaste batch: 52 577–52 696

120 positioner granskades: 14 direkta nycklar, 44 alias och 62 tidigare rapporterade, källfrånvarande nycklar. Fyra Growatt-feltexter rättades och API-lästes tillbaka; två är retroaktiva korrigeringar av redan granskade fel. Alla 44 alias och platshållare för 58 aktuella nycklar verifierades. `svlang` gav inga skrivregelfel och 10/10 naturlighetspoäng för de nya formuleringarna; Hunspell markerade bara tidsformaten. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska).

## Aktuell status – 2026-11-27

Senaste granskade position: **52 696** av 77 656. Nästa position: **52 697**; **24 960 positioner återstår**. 77 636 aktiva nycklar i totalomfånget. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 52 697–52 816

120 positioner granskades: 50 direkta strängar, 19 alias och 51 tidigare dokumenterade, källfrånvarande nycklar. Tretton språkliga och grammatiska korrigeringar sparades och API-lästes tillbaka, bland annat retroaktiva rättelser av batteri-/luftfuktartermer och ett borttagningsmeddelande. Alla 19 alias och platshållare för 69 aktuella poster matchar. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska). Se `2026-11-27-reviewed-core-52697-52816.md`.

## Aktuell status – 2026-11-27

Senaste granskade position: **52 816** av 77 656. Nästa position: **52 817**; **24 840 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Senaste batch: 52 697–52 816

120 positioner granskades: 50 direkta strängar, 19 alias och 51 tidigare dokumenterade, källfrånvarande nycklar. Tretton korrigeringar sparades och API-lästes tillbaka. Alla 19 alias och platshållare för 69 aktuella poster matchar. Den gamla förinstallerade `svlang`-versionen gav falsklarm; lokal aktuell version installerades och användes i slutkontrollen. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska).

## Aktuell status – 2026-11-27

Senaste granskade position: **52 816** av 77 656. Nästa position: **52 817**; **24 840 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 52 817–52 936

120 positioner granskades: 64 direkta nycklar, 16 alias och 40 tidigare dokumenterade källfrånvarande nycklar. Tretton översättningar korrigerades och lästes tillbaka via Lokalise API, inklusive Anthropic-undantag, tidsstämpelstext och artikelbruk i tillståndsetiketter. Alla 16 alias och platshållare för 80 aktuella poster verifierades. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska).

## Aktuell status – 2026-11-27

Senaste granskade position: **52 936** av 77 656. Nästa position: **52 937**; **24 720 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 52 937–53 056

120 positioner granskades: 86 direkta nycklar, 21 alias och 13 tidigare dokumenterade källfrånvarande nycklar. 31 översättningar rättades och API-lästes tillbaka, bland annat trasig länkmarkup i BMW-feltext och flera HTML5-/shell-/Evohome-termer. Alla 21 alias och platshållare för 107 aktuella nycklar matchar. Hunspell kompletterades med godkända svenska teknikord och testerna passerade 19/19; `svlang` gav 10/10. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska).

## Aktuell status – 2026-11-27

Senaste granskade position: **53 416** av 77 656. Nästa position: **53 417**; **24 240 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.
- Batch 54 137–54 256: 28 nya direkta strängar, 16 tidigare granskade oförändrade rader, 32 referenser och 44 historiska nycklar utan aktuell källväg kontrollerades. Nio ändringar i intervallet och tio retroaktiva rättelser för Dynamic ESS sparades och lästes tillbaka. Alla referenser matchar; platshållare 120/120. Victrons svenska manual styrker produktnamnet Dynamic ESS och termen schema; HA-glossariet uppdaterades. Nästa position 54 257; 23 400 indexpositioner återstår. Se `2026-11-27-reviewed-core-54137-54256.md` och JSON-underlagen.
- Batch 54 017–54 136: 31 nya direkta strängar granskades, nio tidigare granskade oförändrade återanvändes, 74 referenser till 46 mål matchades live och sex historiska poster saknar aktuell källväg. 19 rättelser sparades/lästes tillbaka, varav nio retroaktiva; platshållare 120/120. `fasföljdslarm` lades till i Hunspell. Två Roborock-termer flaggades för kontextkontroll. Se `2026-11-27-reviewed-core-54017-54136.md`.
- Batch 53 897–54 016: 33 nya direkta strängar granskades, 14 tidigare granskade oförändrade återanvändes, 29 referenser kontrollerades live och 44 historiska poster saknar aktuell källväg. Sju ändringar sparades/lästes tillbaka; alla alias matchar, platshållare 120/120. Se `2026-11-27-reviewed-core-53897-54016.md`.
- Batch 53 777–53 896: 24 nya direkta strängar granskades; 54 tidigare granskade och oförändrade strängar återanvändes, 19 referenser kontrollerades live och 23 historiska nycklar saknar aktuell källväg. 13 rättelser sparades/lästes tillbaka; alla 19 referenser matchade, platshållare 120/120. Därefter synkades Victron-termerna `Dynamic ESS` och `schema` retroaktivt enligt tillverkarens svenska manual. Se `2026-11-27-reviewed-core-53777-53896.md`.
- Batch 53 657–53 776: 37 direkta strängar, 80 referenser och tre tidigare dokumenterade källfrånvarande nycklar granskades. 25 ändringar inom intervallet och 10 retroaktiva ändringar sparades/lästes tillbaka. Alla 80 alias matchar, platshållare 120/120; Hunspell fick `bulkfas` och `MPPT`. Se `2026-11-27-reviewed-core-53657-53776.md`.
- Batch 53 417–53 536: 38 direkta källsträngar, 56 direkta referensalias samt 25 äldre Lokalise-vägar som mappades till aktuella number/select-källor radgranskades; en valutaenhet ($) saknar egen aktuell källtext och uteslöts ur TM. 32 korrigeringar sparades och återlästes. Samtliga 59 referenser (inklusive tre i ommappade vägar) matchar live, platshållare 120/120 och 120 ID/textpar lästes tillbaka. Hunspell-sv fick `råstatus` efter verifierad falsk positiv; ingen ny release. TMX validerar med 35 750 enheter (35 519 Lokalise-ID, 231 historiska), 119 manifestposter kontrollerades semantiskt. Nästa position 53 537; 24 120 positioner återstår. Se `2026-11-27-reviewed-core-53417-53536.md` och JSON-underlagen.
- Batch 53 297–53 416: 40 direkta källnycklar, 74 alias och sex tidigare dokumenterade källfrånvarande poster radgranskades. 24 ändringar i intervallet och 18 retroaktiva korrigeringar sparades/lästes tillbaka (13 delade Victron-mål med synkade alias och fem tidigare dokumenterade sensornamn). Alla 74 alias, platshållare 114/114 och 132 manifestposter verifierades live; inga pluraler. `svlang skrivregler` utan fel; individuella strängkontroller gav 10/10 utan naturlighets- eller skrivregelflaggor. Hunspell-sv kompletterades med `BMS`, `bulkladdning` och `Bulkfas`; ingen ny release. `Battery Safe` behölls som produktnamn; `Sustain`/`Sustain alt` kräver termuppföljning. TMX validerar med 35 750 enheter (35 519 Lokalise-ID, 231 historiska). Nästa position 53 417; 24 240 positioner återstår. Se `2026-11-27-reviewed-core-53297-53416.md` och JSON-underlagen.
- Batch 53 177–53 296: 48 direkta källnycklar och 60 referensalias radgranskades; 12 tidigare dokumenterade poster saknar aktuell källväg. 20 ändringar i intervallet och fem retroaktiva delade Victron-mål sparades/lästes tillbaka; fem alias följde målen. Alla 60 alias, platshållare 108/108 och 113 manifestposter verifierades live; inga pluraler. `svlang skrivregler` utan fel, `svlang check` 9,8/10. En Fritz!Box-etikett om “High / 6 GHz” är markerad för kontextkontroll. TMX validerar med 35 750 enheter (35 519 Lokalise-ID, 231 historiska). Nästa position 53 297; 24 360 positioner återstår. Se `2026-11-27-reviewed-core-53177-53296.md` och JSON-underlagen.
- Batch 53 057–53 176: 84 direkta nycklar, 13 referensalias och 23 tidigare dokumenterade källfrånvarande nycklar radgranskades. 35 direkta rättelser samt två retroaktiva Forecast.Solar-ändringar och ett automatiskt synkat OpenDisplay-alias sparades/lästes tillbaka. Alla 13 alias, platshållare 97/97 och manifestidentitet/text för 102 poster verifierades live; inga pluralnycklar. SMHI `Mixed/ice` kräver fortsatt semantisk uppföljning. TMX validerar med 35 750 enheter (35 519 Lokalise-ID, 231 historiska). Nästa position 53 177; 24 480 positioner återstår. Se `2026-11-27-reviewed-core-53057-53176.md` och JSON-underlagen.
- Batch 50 657–50 776: 113 aktuella nycklar (80 direkta och 33 alias) samt sju tidigare dokumenterade källfrånvarande poster granskades. 16 rättelser sparades och lästes tillbaka via API. Alla 33 alias och platshållare för samtliga aktiva poster matchar; inga pluraler. TMX validerar med 34 908 enheter, varav 34 677 Lokalise-ID och 231 historiska; live-manifest verifierades för samtliga 113 poster via API. Nästa position 50 777; 26 880 indexpositioner återstår. Se `2026-11-27-reviewed-core-50657-50776.md` och JSON-underlagen.
- Batch 50 537–50 656: 115 aktuella nycklar (85 direkta och 30 alias) samt fem tidigare dokumenterade historiska poster granskades. 31 direkta rättelser och två Victron BLE-aliasrättelser sparades/lästes tillbaka. Alla alias och platshållare matchar; inga pluraler. TMX validerar med 34 803 enheter, varav 34 572 Lokalise-ID och 231 historiska; manifest verifieras via API. Hunspell-sv fick `Dubbelmono`, `surroundkanal` och `surroundkanaler`; 19/19 tester passerade, utan ny release idag. Nästa position 50 657; 27 000 positioner återstår. Se `2026-11-27-reviewed-core-53177-53296.md` och JSON-underlagen.
- Föregående batch 50 417–50 536: 95 aktuella nycklar (59 direkta och 36 alias) samt 25 tidigare dokumenterade historiska poster granskades; 14 rättelser sparades/lästes tillbaka. TMX validerar med 34 701 enheter.
- Föregående batch 50 297–50 416: 78 aktuella nycklar (45 direkta och 33 alias) samt 42 tidigare dokumenterade historiska poster granskades; nio rättelser sparades/lästes tillbaka. TMX validerar med 34 618 enheter.
- Föregående batch 50 177–50 296: 101 aktuella nycklar (75 direkta och 26 alias) samt 19 tidigare dokumenterade historiska poster granskades; 17 direkta rättelser och ett automatiskt synkat Spotify-alias uppdaterades. TMX validerar med 34 552 enheter.
- Föregående batch 50 057–50 176: 78 aktuella strängar (59 direkta och 19 alias) samt 42 tidigare dokumenterade historiska poster granskades; 19 rättelser sparades/lästes tillbaka. TMX validerar med 34 460 enheter.
- Föregående batch 49 817–49 936: 95 källaktuella strängar, 16 referensalias och 9 historiska poster granskades. 60 direkta textändringar och 4 aliasändringar sparades/återlästes. Alla referenser matchade efteråt; platshållare 120/120. TMX validerade med 34 285 enheter. Se `2026-11-26-reviewed-core-49817-49936.md`.

- Batch 49 817–49 936: 95 aktuella Core-strängar och 16 referensalias granskades; 9 redan dokumenterade historiska nycklar saknar aktuell källväg. 60 direkta textändringar och 4 aliasändringar sparades och återlästes från Lokalise. Alla 16 referenser matchar efteråt, platshållare 120/120 och inga pluralformer. Hunspell-sv fick rättelser för `kodtolkning` och `mätstatus`; 19 tester passerar. TMX validerar med 34 285 enheter. Nästa position: 49 937. Se `2026-11-26-reviewed-core-49817-49936.md` med JSON-underlag.

- Senast behandlade Lokalise-position: **54 256** av 77 656 indexpositioner (cirka 69,9 %); 77 636 poster är aktiva. Nästa position: **54 257**; efter markören återstår **23 400** positioner enligt den löpande positionsräkningen. Källrevision: `1d07105b760c73093145526a51758938e87cc658`.
- De äldre totalsiffrorna har inte omräknats efter nyare batcher och ska inte användas som aktuell kumulativ summering. Den kanoniska HA Core-TMX innehåller nu **35 753** enheter (35 522 poster med Lokalise-ID och 231 historiska poster).
- Fullständiga rader, ändringsförslag, källvägar, referenser och live-ID:n finns i respektive daterade batchrapport; senaste rapport: `2026-11-27-reviewed-core-54137-54256.md` och fullständiga JSON-underlag.
- Batchen 29 131–29 250: 120/120 nycklar aktiva och källmatchande; **17** ändringar sparade och återlästa, **103** texter oförändrade. Nästa batch 29 251–29 370: 85 aktuella Core-nycklar granskade utan ändring och 35 källfrånvarande poster uteslutna. Batchen 29 371–29 490: 54 aktiva Core-nycklar, 2 ändringar, 52 oförändrade; 66 källfrånvarande. Batchen 29 491–29 610: 95 aktiva Core-nycklar, ett OpenAI-referensalias synkat, 94 oförändrade; 25 källfrånvarande. Batchen 30 617–30 736: 104 aktiva Core-nycklar, 31 ändringar och 73 oförändrade; 16 källfrånvarande. Batchen 30 737–30 856: 110 aktuella nycklar, varav två överlappande återverifierades; 33 nya ändringar och 75 oförändrade bland de 108 nya aktiva posterna; 10 källfrånvarande. 31/31 aliasmål matchar live efter synkning. Batchen 30 857–30 976: 115 aktuella nycklar, varav två tidigare granskade återverifierades; 6 ändringar och 107 oförändrade bland 113 nya aktiva poster; 5 källfrånvarande. 24/24 aliasmål matchar. Platshållare 115/115; inga pluraler. Batchen 30 977–31 096: 96 aktuella nycklar, varav 12 tidigare granskade återverifierades; 11 ändringar och 73 oförändrade bland de 84 nya aktiva posterna; 24 källfrånvarande. 23/23 aliasmål matchar. Platshållare 96/96; inga pluraler. Batchen 31 097–31 216: 120/120 aktuella nycklar, sju fanns i tidigare dokumentation; 35 förbättringar sparades och lästes tillbaka, 85 poster verifierades oförändrade. Sex tidigare TM-värden för ZHA-energifaser rättades. Inga alias, pluraler eller platshållaravvikelser. Batchen 31 217–31 336: 110 aktuella nycklar och 10 källfrånvarande; 14 förbättringar sparades och 96 mål verifierades oförändrade. 68/68 alias matchar live; platshållare 110/110; inga pluraler. Batchen 31 337–31 456: 110 aktuella nycklar, varav 14 återverifierade från tidigare rapporter; 41 korrigeringar och 65 oförändrade bland 106 nya aktiva. Tio redan kända historiska nycklar uteslöts. Alla 13 alias matchar live. Två Synology-referensmål korrigerades retroaktivt. Batchen 31 457–31 576: 108 aktuella nycklar, varav sju återverifierades från tidigare rapporter; 14 ändringar och 87 oförändrade bland 101 nya aktiva. Tolv tidigare rapporterade historiska nycklar uteslöts. Alla 17 alias matchar live; platshållare 108/108; inga pluraler.
- Liveverifiering för batchen bekräftade nyckelidentitet, engelsk källtext, svensk måltext och Lokalise-ID för 120/120 poster. Rapporten innehåller fullständiga nycklar och raderna med befintlig/föreslagen text.


### Senaste batch: 33 977–34 096

93 aktiva Core-nycklar och 27 historiska/källfrånvarande poster granskades. 25 mål sparades och lästes tillbaka, samt två NUT-temperaturalias uppdaterades efter ändring av delade mål. 68 aktiva texter verifierades utan ändring. Alla 45 referenser kontrollerades; 37 matchar direkt och åtta Whirlpool-alias följer dokumenterade TM-uppdateringar till framtida källpositioner. Platshållare 93/93, inga pluraler. 25 historiska poster var tidigare dokumenterade. Två exakta källvägar har flyttats och följs upp vid sina nya köpositioner. Rapport: `2026-11-26-reviewed-core-33977-34096.md` med JSON-underlag. Nästa position: **34 097**.

### Senaste batch: 34 097–34 216

102 aktuella Core-nycklar, 18 historiska poster. 29 måltexter sparades och lästes tillbaka; 73 aktiva texter behölls. Alla 27 aliasreferenser matchar, platshållare 102/102 och inga pluraler. 30 tidigare granskade rader återfanns. Åtta Whirlpool-mål plus matchande alias synkades retroaktivt i Lokalise och TMX. `sv-home-assistant-core-lokalise-verified-canonical-2026-11-26.tmx` validerar med 23 010 enheter. Matter EVSE-termer och NUT `Floating` är noterade för protokollkontroll. Se `2026-11-26-reviewed-core-34097-34216.md` och JSON-underlaget. Nästa position: **34 217**.

### Senaste batch: 34 217–34 336

110 aktuella Core-nycklar och 10 källfrånvarande poster radgranskades. 16 ändringar i intervallet sparades och lästes tillbaka, plus ett NUT-referenstarget utanför intervallet; 94 aktiva mål i intervallet verifierades oförändrade. Alla 36 referenser matchar live-mål. Platshållare 110/110; inga pluraler. 14 nycklar återfanns i tidigare rapporter. TMX validerar med 23 118 enheter och varje aktiv manifestpost matchar. Hunspell-sv fick tillägget `ineffekt` i båda ordböckerna och regressionerna; 19/19 tester passerade. Se `2026-11-26-reviewed-core-34217-34336.md` med JSON-underlag. Nästa position: **34 337**.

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

110 aktuella Core-nycklar och 10 källfrånvarande poster radgranskades. 16 ändringar i intervallet sparades och lästes tillbaka, plus ett NUT-referenstarget utanför intervallet; 94 aktiva mål i intervallet verifierades oförändrade. Alla 36 referenser matchar live-mål. Platshållare 110/110; inga pluraler. 14 nycklar återfanns i tidigare rapporter. TMX validerar med 23 118 enheter och varje aktiv manifestpost matchar. Hunspell-sv fick tillägget `ineffekt` i båda ordböckerna och regressionerna; 19/19 tester passerade. Se `2026-11-26-reviewed-core-34217-34336.md` med JSON-underlag. Nästa position: **34 337**.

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

120/120 rader matchar aktuell Core-källa. 57 texter sparades och lästes tillbaka; 63 befintliga mål granskades utan ändring. Inga historiska poster eller alias i batchen, inga pluralnycklar, platshållare 120/120. Tidigare förslag om Fluss, Velbus, Telegram Bot, klimat- och luftfuktarutlösare synkades efter kontroll av aktuell källtext. TMX-manifestet liveverifierades och kanonisk TMX validerar med 19 571 enheter. Hunspell avslöjade falska flaggningar för `börvärdet`-former, `hysteresband` och KLF200-sammansättningar; verktygets dictionaries och regressioner uppdaterades, 19/19 tester passerade. Ingen ny Hunspell-release gjordes efter samma dags release `v2026.11.25`. Nästa position: 28 891. Se `2026-11-25-reviewed-core-28771-28890.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 28891–29010

120/120 poster matchar aktuell Core-källa. 40 översättningar ändrades, sparades och återlästes via Lokalise API; 80 lämnades oförändrade efter granskning. Inga alias, källfrånvarande poster eller pluralnycklar. Platshållare 120/120; svlang utan skrivregelfel. Liveverifierat manifest och TMX validerar med 19 688 enheter (19 457 Lokalise-ID, 231 äldre ID). Tidigare dokumenterade förslag för ljus-, lås-, VELUX-, väder- och sirensträngar hanterades efter ny källkontroll. Verktygsgranskningen lade till VELUX i Hunspell-sv; 19/19 tester passerade, ingen andra release samma dag. Nästa position: 29 011. Se `2026-11-25-reviewed-core-28891-29010.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 29011–29130

120/120 poster matchar aktuell Core-källa. 23 översättningar sparades och lästes tillbaka; 97 befintliga mål granskades och behölls. Inga alias, historiska poster eller pluralnycklar. Platshållare 120/120, svlang utan skrivregelfel och Hunspell utan kvarvarande stavningsvarningar. TMX-manifestet liveverifierades; kanonisk TMX validerar med 19 800 enheter. Tidigare förslag för temperaturtrösklar och KNX generisk flyttalstyp följdes upp. Rättade `datapunktstyp` till `datapunkttyp`. Hunspell-sv fick stöd och regressioner för DPT, PM1/PM2/PM4/PM10 och VOC, plus ord från föregående batcher; 19/19 tester passerade, ingen andra release samma dag. Nästa position: 29 131. Se `2026-11-25-reviewed-core-29011-29130.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 31937–32056

114 av 120 poster matchar aktiv Core-källa; 36 översättningar korrigerades, sparades och återlästes via Lokalise API. 70 andra aktiva mål verifierades oförändrade och åtta tidigare granskade aktiva mål återverifierades. Sex historiska källsaknade poster dokumenterades och uteslöts ur aktiv Core-TM. Alla nio referensalias matchar live-målen. Platshållare 114/114; inga pluralnycklar. `svlang skrivregler` gav inga träffar. Hunspell-signaler gäller märken, namn och kodtermer; ingen ny ordlisteterm behövdes. TMX validerar med 21 188 enheter efter 104 nettotillägg och tio uppdateringar. Se `2026-11-25-reviewed-core-31937-32056.md` och JSON-underlagen. Nästa position: 32 057.


## Fortsatt radgranskning 2026-11-25 – position 32057–32176

120/120 poster matchar aktuell Core-källa. 17 översättningar korrigerades, sparades och återlästes via Lokalise API; 100 andra mål verifierades oförändrade, varav tre tidigare rapporterade återverifierades. Alla 75 aliasreferenser matchar sina källmål och svenska live-mål. Platshållare 120/120; inga pluralnycklar. `svlang skrivregler` gav inga träffar. Hunspell flaggar kvar produktnamn och identifierare utan behov av ordlisteändring. TMX validerar med 21 307 enheter. Nästa position: 32 177. Se `2026-11-25-reviewed-core-32057-32176.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32177–32296

90 av 120 poster matchar aktuell Core-källa och granskades. 11 texter korrigerades, sparades och lästes tillbaka via Lokalise API; 79 aktiva mål verifierades oförändrade. De övriga 30 historiska nycklarna saknar aktuell källtext och är dokumenterade men exkluderade ur Core-TM. Alla 65 aktiva alias matchar sina engelska och svenska live-mål. Platshållare 90/90; inga pluralnycklar. `svlang skrivregler` gav inga träffar; Hunspell-flaggor är produktnamn, identifierare och platshållare. TMX validerar med 21 397 enheter. Nästa position: 32 297. Se `2026-11-25-reviewed-core-32177-32296.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32297–32416

104 av 120 rader matchar aktiv Core-källa; 16 källsaknade historiska poster var redan dokumenterade och uteslöts ur aktiv Core-TM. 32 aktiva mål korrigerades, sparades och lästes tillbaka; 72 verifierades oförändrade, varav sex tidigare granskade mål återverifierades. 40 aliasreferenser matchar källmål och svenska live-mål. Tre delade Habitica-texter och deras alias synkades. Platshållare 104/104; inga pluraler. `svlang skrivregler` gav inga träffar; Hunspell-flaggor gäller främst produktnamn, identifierare och platshållare. TMX validerar med 21 498 enheter. Nästa position: 32 417. Se `2026-11-25-reviewed-core-32297-32416.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32417–32536

116 av 120 rader matchar aktiv Core-källa; fyra historiska källsaknade poster var redan dokumenterade och lämnades utanför Core-TM. 33 aktiva måländringar sparades och lästes tillbaka; 83 verifierades oförändrade, varav en tidigare granskad. Alla 15 aliasreferenser matchar live. Platshållare 116/116; inga pluraler. `svlang skrivregler` gav inga träffar. Hunspell hade saknat korrekta ZHA-sammansättningar `eco-läge` och `hysteresläge`; båda ordböckerna och regressionstestet uppdaterades, 19/19 tester passerade. Ingen ny release gjordes samma dag. TMX validerar med 21 614 enheter. Två produktkontextfall (`Reverse` och Govee-effekten `Crossing`/scenetiketterna) är markerade för uppföljning i batchrapporten. Nästa position: 32 897. Se `2026-11-25-reviewed-core-32417-32536.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32537–32656

86 av 120 poster matchar aktiv Core-källa; 34 historiska poster utan aktuell källtext dokumenterades och uteslöts ur aktuell Core-TM. 23 aktiva mål ändrades, sparades och återlästes; 63 verifierades oförändrade. Två tidigare granskade aktiva mål återverifierades. Alla 15 referensalias matchar live. Platshållare 86/86; inga pluralnycklar. Korrigeringarna omfattar SmartThings-programfaser, maskinstatus och gasmätarens fält. SmartThings-dokumentationen verifierade gasmätarens värmevärde, mättidpunkt och normalstatus för kolmonoxiddetektorn ([Capabilities Reference](https://developer.smartthings.com/docs/devices/capabilities/capabilities-reference)). TMX validerar med 21 881 enheter (21 650 Lokalise-ID och 231 historiska). Nästa position: 32 897. Se `2026-11-25-reviewed-core-32537-32656.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32657–32776

113 av 120 poster matchar aktiv Core-källa; sju historiska poster saknar aktiv källtext och är uteslutna ur Core-TM. 39 tidigare rapporterade aktiva nycklar återverifierades; 17 mål ändrades, sparades och lästes tillbaka; 96 aktiva mål verifierades utan ändring. Av 31 referensalias matchar 28 delade live-mål. Tre kontextuella avvikelser granskades: rökdetektorns `clear` och `detected` behöver egna svenska uttryck trots delade CO-referenser, och lägesvärdet `stop` är substantivet ”Stopp” i stället för åtgärdsreferensens ”Stoppa”. Platshållare 113/113; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell-flaggor gäller främst produkt-/modellnamn. TMX validerar med 21 881 enheter (21 650 Lokalise-ID, 231 historiska). Validerarens tillåtna TM-statusar utökades med `revalidated-prior-review` och regressionstest lades till; 4/4 tester passerade. Robottillståndet `after`, robotläget `reserve` och torktumlarens `internal_care` behöver produktkontext för finöversättning. Nästa position: 32 897. Se `2026-11-25-reviewed-core-32657-32776.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32777–32896

109 av 120 poster matchar aktiv Core-källa; elva historiska poster saknar aktuell källtext och uteslöts ur Core-TM. Inga aktiva nycklar behövde granskas dubbelt. 32 översättningar ändrades, sparades och lästes tillbaka; 77 aktiva mål verifierades oförändrade. Alla 51 källreferenser matchar live efter att Habiticas frekvensfält och deras gemensamma mål uppdaterades synkroniserat. Platshållare 109/109; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell-verktyget flaggade det korrekta svenska `uppgiftsalias` och dess former; båda ordlistorna och regressionerna uppdaterades, 19/19 tester passerade. Balboa-terminologi kontrollerades mot tillverkarens dokumentation för pumpfyllning vid start och felkoden `Hot fault`. TMX validerar med 21 881 enheter (21 650 Lokalise-ID, 231 historiska). Nästa position: 32 897. Se `2026-11-25-reviewed-core-32777-32896.md` och JSON-underlagen.


## Fortsatt radgranskning 2026-11-25 – position 32897–33016

118 av 120 poster matchar aktuell Core-källa; två historiska poster utan aktuell källväg uteslöts ur Core-TM. 15 aktiva nycklar återverifierades från äldre rapporter; 34 måländringar sparades och lästes tillbaka och 84 mål verifierades utan ändring. Två tidigare korrigerade IronOS-översättningar förbättrades ytterligare. Alla 54 källreferenser matchar live efter synkning av Habiticas checklist- och påminnelsemål med alias. Platshållare 118/118; inga pluralnycklar. `svlang skrivregler` utan träffar. Hunspell saknade de korrekta svenska sammansättningarna `checklistpunkt` och `lödspets`; båda ordlistorna och regressionerna uppdaterades, 19/19 tester passerade. TMX validerar med 21 984 enheter (21 753 Lokalise-ID, 231 historiska). Nästa position: 33 017. Se `2026-11-25-reviewed-core-32897-33016.md` och JSON-underlagen.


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

120/120 positioner radgranskades; 117 poster matchar aktuell Core-källa (23 direkta och 94 referenser), tre poster saknar aktuell källväg och matchar exakt 2026-11-24-snapshoten. 35 ändringar i intervallet sparades och lästes tillbaka; 82 aktiva texter verifierades oförändrade. Samtliga 94 referenser matchar live efter synkning. Dessutom rättades 27 delade Husqvarna-mål retroaktivt och lästes tillbaka. Lokalise verifierade 144 TM-manifestposter (117 aktuella + 27 retroaktiva). Kanonisk TMX validerar med 28 288 enheter. `svlang` fann inga skrivregelfel; Hunspell-sv fick verifierade Automower-termer och produktnamn, 19/19 tester passerade. Nästa position: **39 977**; 37 620 aktiva poster återstår efter markören. Rapport och komplett radräkning: `2026-11-26-reviewed-core-39857-39976.md`. Granskningen fortsätter.


### Terminologikorrigering: Husqvarna GeoFence

Efter kontroll av Husqvarnas svenska dokumentation korrigerades fyra tidigare sparade händelse-/sensortexter: två feltexter för GeoFence och två för området utanför GeoFence. Textändringarna återlästes från Lokalise och skrevs retroaktivt över i den kanoniska HA Core-TM. Se `2026-11-26-husqvarna-geofence-terminology-correction.md`. swedish-foss-terminology har nu två kontextbundna Husqvarna-termer, och Hunspell-sv känner igen egennamnet GeoFence. Ingen ny verktygsrelease gjordes.


### Senaste batch: 39 977–40 096

119 aktuella nycklar (67 direkta källmatchningar och 52 referenser) samt en äldre nyckel granskades rad för rad. 33 slutliga textändringar sparades och återlästes; 86 aktiva mål verifierades utan slutlig textändring. Två förkonditioneringsetiketter återställdes till den tydligare ursprungliga formuleringen efter termkontroll. Alla 52 referenser matchar sina 32 mål live. Den historiska raden matchar exakt exporten 2026-11-24 och uteslöts ur TM. Alla 119 manifestposter API-verifierades; TMX validerar med 28 404 enheter. svlang 0 skrivregelfel; Hunspell-sv 19/19 tester; swedish-foss-terminology 20/20 tester. Teslas svenska dokumentation bekräftar ”förkonditionering”; termen lades till projektordlistan. Nästa position: **40 097**; 37 501 aktiva poster återstår efter markören. Rapport: `2026-11-26-reviewed-core-39977-40096.md`.

Terminologiverifiering av Husqvarna GeoFence ledde till en separat retroaktiv korrigering av fyra tidigare texter; Lokalise, TMX och verktygsordlistorna har synkats. Se `2026-11-26-husqvarna-geofence-terminology-correction.md`.


### Senaste batch: 40 097–40 216

113 aktuella nycklar (81 direkta och 32 referenser) samt sju källfrånvarande äldre poster granskades rad för rad. De sju äldre raderna matchar exakt 2026-11-24-snapshoten och uteslöts ur aktuell TM. 34 slutliga ändringar i intervallet sparades och återlästes; 79 aktiva texter verifierades utan slutlig ändring. Alla 32 referenser matchar live efter synkning. Ett tidigare oansenligt 1-Wire-alias (`Sensed {id}`) rättades retroaktivt till `Ingångskanal {id}` efter kontroll av dess fullständiga nyckel och Home Assistants beskrivning av insignalskanalen. Totalt 114 TM-manifestposter (113 aktuella + 1 retroaktiv) verifierades mot Lokalise. Kanonisk TMX validerar med 28 517 enheter och spegelkopian är byteidentisk. `svlang`: inga skrivregelfel; Hunspell-sv 19/19 tester; swedish-foss-terminology 20/20 tester. Termbanken fick nio HA-termer, bland annat kontextbundna Fyta-gränsvärden, RMS-mätvärden och 1-Wire-kanaler. Nästa position: **40 217**; 37 388 aktiva poster återstår efter markören. Rapport: `2026-11-26-reviewed-core-40097-40216.md`.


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

120 positioner granskades: 83 aktuella direkta strängar, 30 referenser och sju historiska nycklar utan aktuell källväg; samtliga sju var tidigare dokumenterade. Fyra ändringar sparades och API-lästes tillbaka. Ett historiskt Fressnapf-telefonexempel synkades retroaktivt till +46 och verifierades i Lokalise. Alla 30 referenser matchar nu mål. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell-luckor för `torrent`-böjningar och `Airobot` rättades; 19/19 tester passerar. TMX validerar med 33 065 poster (32 834 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **46 337**; **31 204 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-46217-46336.md` och JSON-underlagen.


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

120 positioner granskades: 108 aktuella direkta strängar, 10 referenser och två historiska nycklar utan aktuell källväg; båda historiska nycklarna var tidigare dokumenterade. De direkta texterna behölls. Alla 10 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med NRGkick-/uHoo-termer och `fasförskjutningsfel`; 19/19 tester passerade utan ny release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 417**; **30 124 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47297-47416.md` och JSON-underlagen.


### Batch: 47 417–47 536

120 positioner granskades: 88 direkta aktuella strängar, 20 referenser och 12 historiska nycklar utan aktuell källväg; samtliga historiska nycklar fanns tidigare dokumenterade. En länktext om Device Database ändrades i Lokalise och API-lästes tillbaka. Alla 20 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Cloudflare-, Prana- och S3-termer; 19/19 tester passerade utan ny release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 537**; **30 004 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47417-47536.md` och JSON-underlagen.


### Batch: 47 537–47 656

120 positioner granskades: 94 direkta strängar, 23 referenser och tre tidigare dokumenterade historiska poster utan aktuell källväg. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick det återkommande svenska HVAC-ordet `förbikoppling`; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 657**; **29 884 positioner** återstår enligt positionsräkningen. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47537-47656.md` och JSON-underlagen.


### Batch: 47 657–47 776

120 positioner granskades: 70 direkta strängar, 25 referenser och 25 historiska poster utan aktuell källväg; alla historiska poster fanns tidigare dokumenterade. Tre Portainer-strängar korrigerades och API-lästes tillbaka. Alla 25 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick BTHome-sammansättningar; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 777**; **29 764 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47657-47776.md` och JSON-underlagen.


### Batch: 47 777–47 896

120 positioner granskades: 41 direkta strängar, 56 referenser och 23 tidigare dokumenterade historiska poster. En tidigare osparad WaterFurnace-förbättring, ”Looptemperatur” → ”Slingtemperatur”, sparades och API-lästes tillbaka. Alla 56 referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick produkt- och tekniksammansättningar; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **47 897**; **29 644 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47777-47896.md` och JSON-underlagen.


### Batch: 47 897–48 016

120 positioner granskades: 91 direkta strängar, 16 referenser och 13 tidigare dokumenterade historiska poster. Två strängar korrigerades och API-lästes tillbaka, däribland en tidigare osparad WaterFurnace-term. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick Ghost-, SmartTub- och SocialWeb-former; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 017**; **29 524 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-47897-48016.md` och JSON-underlagen.


### Batch: 48 017–48 136

120 aktuella Core-poster granskades: 63 direkta strängar och 57 referenser. Inga översättningar behövde ändras; samtliga referenser matchar. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med IntelliClima-, Globalping- och PTZ/SIP-termer; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 137**; **29 404 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48017-48136.md` och JSON-underlagen.


### Batch: 48 137–48 256

120 positioner granskades: 74 direkta strängar, 33 referenser och 13 tidigare dokumenterade historiska poster. Sex strängar korrigerades och API-lästes tillbaka. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Homevolt/Victron-fas- och låsplatstermer; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 257**; **29 284 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48137-48256.md` och JSON-underlagen.


### Batch: 48 257–48 376

120 positioner granskades: 78 direkta strängar, 33 referenser och nio tidigare dokumenterade historiska poster. Två översättningar korrigerades och API-lästes tillbaka, bland annat SmartThings Speed Booster till ”Kortare disktid”. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Immich, Splunk, AQI/MIME och relaterade termer; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 377**; **29 164 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48257-48376.md` och JSON-underlagen.


### Batch: 48 377–48 496

120 positioner granskades: 65 direkta strängar, 36 referenser och 19 historiska poster som redan fanns dokumenterade. Två översättningar korrigerades och API-lästes tillbaka, inklusive officiell svensk Microsoft Entra-terminologi. Alla referenser matchar; platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick Entra-, IDrive e2-, appregistrerings- och relaterade termer; 19/19 tester passerade utan release. TMX validerar med 33 305 poster (33 074 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 497**; **29 044 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48377-48496.md` och JSON-underlagen.


### Batch: 48 497–48 616

120 positioner granskades: 84 direkta strängar, 17 referenser och 19 tidigare dokumenterade historiska poster. Fem äldre referensmål uppdaterades retroaktivt; efter API-readback matchar alla 17 referenser. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell fick Mastodon-termer; 19/19 tester passerade utan release. TMX validerar med 33 306 poster (33 075 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 617**; **28 924 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48497-48616.md` och JSON-underlagen.


### Senaste batch: 48 617–48 736

120 positioner granskades: 84 direkta strängar, 25 referenser och 11 historiska poster som redan fanns dokumenterade. Sex MTA-strängar korrigerades; två Mastodon-mål uppdaterades retroaktivt så att samtliga referenser matchar. Platshållare 120/120; inga pluralnycklar; `svlang` utan skrivregelfel. Hunspell kompletterades med Advantage Air, Daikin, Hypontech, Indevolt, MTA och Mealie-termer; 19/19 tester passerade utan release. TMX validerar med 33 308 poster (33 077 Lokalise-ID, 231 historiska); speglarna är byteidentiska. Nästa position **48 737**; **28 804 positioner** återstår. Granskningen fortsätter. Se `2026-11-26-reviewed-core-48617-48736.md` och JSON-underlagen.


### Batch: 48,737–48,856

120 positioner jämfördes med aktuell Core-källtext och tidigare rapporter: 91 aktuella strängar och 25 referenser, samt 4 historiska poster utan aktuell källväg. Alla 4 historiska poster var dokumenterade sedan tidigare. Alla 25 referensmål matchar engelsk källtext och svensk live-översättning. 7 ändringar sparades och återlästes från Lokalise: - `component::indevolt::entity::sensor::bypass_input_energy::name`: **Bypass-ingångsenergi** → **Ingångsenergi via förbikoppling**. Ersätter oöversatt teknisk term med begriplig svensk benämning; energimätaren avser energi som går in via bypass-funktionen. - `component::indevolt::entity::sensor::bypass_power::name`: **Bypass-effekt** → **Effekt via förbikoppling**. Ersätter oöversatt teknisk term och beskriver effekten genom förbikopplingsvägen. - `component::indevolt::entity::sensor::energy_mode::state::outdoor_portable`: **Bärbar utomhus** → **Portabelt utomhusläge**. Översätter samtliga led och uttrycker att detta är ett läge för portabel användning utomhus; svensk sammansättning är etablerad. - `component::indevolt::entity::sensor::off_grid_output_energy::name`: **Off-grid utgångsenergi** → **Utgångsenergi vid fristående drift**. Tar bort kvarlämnad engelska och återger off-grid som fristående drift. - `component::teltonika::entity::sensor::band::name`: **{modem_name} Band** → **Frekvensband för {modem_name}**. Översätter Band till frekvensband och använder svensk ordföljd; modemnamnsplatshållaren bevaras. - `component::teltonika::entity::sensor::connection_type::name`: **{modem_name} Anslutningstyp** → **Anslutningstyp för {modem_name}**. Använder svensk ordföljd för dynamiskt modemnamn. - `component::teltonika::entity::sensor::operator::name`: **{modem_name} Operatör** → **Operatör för {modem_name}**. Översätter Operator och använder svensk ordföljd för modemnamnet. - Övriga 109 aktuella strängar behölls efter radgranskning. - Platshållare: 120/120 matchar. Pluralnycklar: 0. - `svlang skrivregler --enable-interpunktion`: inga skrivregelfel. Hunspell flaggade bara `name` i modem-platshållarsammanhang; lokala ord var godkända i både huvud- och utökat lexikon. - Verktygsträffarna användes som stöd. Ingen ordboksändring behövdes. Ingen release skapades. - Inga olösta referensmål eller osäkra korrigeringar kvarstår. Se `2026-11-26-reviewed-core-48737-48856.md` och dess JSON-underlag.

### Batch: 48,857–48,976

120 positioner granskades: 111 aktuella Core-nycklar och nio historiska poster utan aktuell källväg; alla nio fanns i tidigare dokumentation. 18 referenser matchar både engelsk källa och svensk referensmål. Alla 120 platshållaruppsättningar matchar; inga pluralnycklar. 4 ändringar sparades och återlästes från Lokalise. De två delade Ness Alarm-aliasen var redan synkade till `common::config_flow::error::cannot_connect` vid livekontrollen: - `component::ness_alarm::issues::deprecated_yaml_import_issue_cannot_connect::description`: **Konfigurering av {integration_title} via YAML är föråldrad och kommer att tas bort i en framtida version. Ett anslutningsfel uppstod när din konfiguration importerades. Korrigera din YAML-konfiguration och starta om Home Assistant, eller ta bort {domain} -nyckeln från din konfiguration och konfigurera integrationen via användargränssnittet.** → **Konfigurering av {integration_title} via YAML är föråldrad och kommer att tas bort i en framtida version. Ett anslutningsfel uppstod när konfigurationen importerades. Korrigera YAML-konfigurationen och starta om Home Assistant, eller ta bort nyckeln {domain} från konfigurationen och konfigurera integrationen via användargränssnittet.**. Rättar det oavsiktliga mellanrummet före -nyckeln och återger remove the {domain} key korrekt; nyckel är inte en del av domännamnet. - `component::ness_alarm::issues::deprecated_yaml_import_issue_unknown::description`: **Konfigurationen av {integration_title} via YAML är föråldrad och kommer att tas bort i en framtida version. Ett okänt fel uppstod när din konfiguration importerades. Korrigera din YAML-konfiguration och starta om Home Assistant, eller ta bort {domain}-nyckeln från din konfiguration och konfigurera integrationen via användargränssnittet.** → **Konfigurering av {integration_title} via YAML är föråldrad och kommer att tas bort i en framtida version. Ett okänt fel uppstod när konfigurationen importerades. Korrigera YAML-konfigurationen och starta om Home Assistant, eller ta bort nyckeln {domain} från konfigurationen och konfigurera integrationen via användargränssnittet.**. Gör formuleringen parallell med anslutningsfelsmeddelandet och tydliggör att {domain} är en nyckel i konfigurationen. - `component::duckdns::issues::deprecated_call_without_config_entry::description`: **Att anropa åtgärden `duckdns.set_txt` utan att ange en konfigurationspost är utfasad. Fältet `config_entry_id` kommer att vara obligatoriskt i en framtida version. Uppdatera dina automatiseringar och skript så att de istället inkluderar parametern `config_entry_id`.** → **Det är föråldrat att anropa åtgärden `duckdns.set_txt` utan att ange en konfigurationspost. Fältet `config_entry_id` kommer att krävas i en framtida version. Uppdatera dina automatiseringar och skript så att de inkluderar parametern `config_entry_id`.**. Flyttar utfasad från grammatisk bestämning av anropet till idiomatisk svensk sats; tar bort det överflödiga “i stället” eftersom källan säger include. - `component::duckdns::issues::deprecated_call_without_config_entry::title`: **Upptäckte föråldrad användning av åtgärd utan konfigurationspost** → **Föråldrat anrop av åtgärd utan konfigurationspost upptäckt**. Ger naturligare ordföljd och behåller innebörden att en åtgärd anropats utan konfigurationspost. - Övriga 107 aktuella strängar behölls efter granskning. - `svlang skrivregler --enable-interpunktion`: inga skrivregel- eller anglicismträffar. Hunspell flaggade endast `domain`, `entity`, `entry`, `title` och delar av källkodidentifieraren `duckdns.set_txt`; inga stavfel i svensk löptext. - Inga verktygsändringar behövdes i detta intervall. Ingen release skapades. - Inga olösta referenser eller osäkra förslag återstår. Se `2026-11-26-reviewed-core-48857-48976.md` och dess JSON-underlag.

### Batch: 48,977–49,096

120 positioner granskades: 111 aktuella Core-nycklar och nio historiska poster utan aktuell källväg; alla nio var redan dokumenterade. Alla 31 referenser matchar engelsk källa och svensk referensmål. Platshållare 120/120; inga pluralnycklar. En ändring blev ny i intervallet och sparades/återlästes från Lokalise; fem andra förbättringsförslag i detta intervall hade redan sparats av en parallell granskning och bekräftades i färska API-läsningar (deras ändringsrader och tidigare rapport ligger kvar oförändrade): - `component::influxdb::config::step::configure_v2::data_description::bucket`: **Namnet på lagringsbucketen.** → **Namnet på lagringshinken.**. Förklarar InfluxDB:s tekniska bucket som lagringshink i hjälpttext i stället för att lämna den oöversatt. - `component::energy::issues::entity_unexpected_unit_volume_flow_rate::description`: verifierades med den redan sparade texten **Följande entiteter har inte någon av de förväntade måttenheterna ({flow_rate_units}):**. Källan använder samma listplatshållare och pluralformen i listan var redan med. - `component::trane::entity::switch::hold::name`: redan sparad text **Manuell låsning** verifierades. Källkodens `hold`-brytare håller ett manuellt börvärde i stället för att följa schemat. - `component::indevolt::entity::number::inverter_input_limit::name`: redan sparad text **Gräns för växelriktarens ineffekt** verifierades. - `component::tessie::entity::sensor::charge_state_charge_port_latch::state::disengaged` och `...::engaged`: redan sparade texter **Olåst** respektive **Låst** verifierades mot laddportslåsets status, inte kabelns elektriska anslutning. - Övriga 105 aktiva strängar verifierades oförändrade. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell: inga svenska stavningsfel efter att kodidentifieraren i placeholdern maskats. - Inga ändringar behövdes i verktygen och ingen release skapades. - Inga osäkra förslag eller olösta referenser återstår. Se `2026-11-26-reviewed-core-48977-49096.md` och dess JSON-underlag.

### Batch: 49,097–49,216

120 positioner granskades: 106 aktuella Core-nycklar (64 direkta strängar och 42 referenser) samt 14 historiska poster utan aktuell källväg; alla 14 var redan dokumenterade. Alla referensmål matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. 4 korrigeringar sparades och återlästes från Lokalise: - `component::myneomitis::entity::select::pilote::state::comfort`: **Comfort** → **Komfort**. Översätter lägesnamnet till etablerad svensk term; övriga lägesnamn Eco/Boost är produktetiketter och lämnas oförändrade. - `component::myneomitis::entity::select::pilote::state::comfort_plus`: **Comfort +** → **Komfort +**. Översätter komfortläget och behåller plustecknet som del av lägesnamnet. - `component::myneomitis::entity::select::ufh::state::cooling`: **Kyler** → **Kylning**. Det här är ett tillstånds-/lägesnamn i en väljare, så svenskt substantiv passar bättre än verbformen Kyler. - `component::myneomitis::entity::select::ufh::state::heating`: **Värmer** → **Uppvärmning**. Det här är ett tillstånds-/lägesnamn i en väljare, så svenskt substantiv passar bättre än verbformen Värmer. - Övriga 102 aktuella strängar behölls efter radgranskning. Bland dem fanns 27 nycklar dokumenterade sedan tidigare, vilka återkontrollerades mot aktuell källa och livevärde. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell: inga stavningsanmärkningar. - Inga verktygsändringar behövdes och ingen release skapades. - Inga olösta referenser eller osäkra översättningsförslag kvarstår. Se `2026-11-26-reviewed-core-49097-49216.md` och dess JSON-underlag.

### Batch: 49,217–49,336

120 positioner granskades: 119 aktuella Core-nycklar (73 direkta strängar och 46 referenser) samt en historisk post utan aktuell källväg; den var redan dokumenterad. Alla referenser matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. 3 korrigeringar sparades och återlästes från Lokalise: - `component::trane::entity::climate::zone::state_attributes::fan_mode::state::circulate`: **Cirkulera** → **Cirkulation**. Fläktläget Circulate är en valbar driftfunktion; substantivet passar bättre än imperativformen Cirkulera. - `component::intelliclima::entity::select::fan_mode::state::alternate`: **Alternerande** → **Växlande**. Naturligare svensk benämning på fläktriktningen i väljaren. - `component::intelliclima::entity::select::fan_mode::state::reverse`: **Omvänd** → **Bakåt**. Återger omvänd rotationsriktning parallellt med Forward → Framåt. - Övriga 116 aktiva strängar verifierades efter radgranskning; 17 fanns i tidigare dokumentation och återkontrollerades. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell: inga stavningsanmärkningar. - Inga verktygsändringar behövdes och ingen release skapades. - Inga olösta referenser eller osäkra förslag återstår. Se `2026-11-26-reviewed-core-49217-49336.md` och dess JSON-underlag.

### Batch: 49,337–49,456

120 positioner granskades: 112 aktuella Core-nycklar (86 direkta strängar och 26 referenser) samt åtta historiska poster utan aktuell källväg; alla åtta fanns dokumenterade sedan tidigare. Alla referenser matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. 9 korrigeringar sparades och återlästes från Lokalise: - `component::bsblan::entity::button::sync_time::name`: **Synka tiden** → **Synkronisera tiden**. Använder standardformen för knappens åtgärdsnamn i Home Assistant. - `component::compit::entity::binary_sensor::airing::name`: **Luftning** → **Vädring**. Källan är en binärsensor av fönsterklass, så termen avser vädring snarare än luftning som HVAC-funktion. - `component::compit::entity::sensor::actual_buffer_temp::name`: **Faktisk bufferttemperatur** → **Uppmätt bufferttemperatur**. Mätvärdesnamn blir tydligare och naturligare med Uppmätt; skiljer faktisk temperatur från börvärde. - `component::compit::entity::sensor::actual_dhw_temp::name`: **Faktisk varmvattentemperatur** → **Uppmätt varmvattentemperatur**. Mätvärdesnamn blir tydligare och naturligare med Uppmätt; DHW betyder varmvatten. - `component::compit::entity::sensor::actual_hc_temperature_zone::name`: **Faktisk temperatur för värmekretsen {zone}** → **Uppmätt temperatur för värmekrets {zone}**. Gör sensornamnet idiomatiskt och bevarar zonens platshållare. - `component::compit::entity::sensor::actual_upper_source_temp::name`: **Faktisk övre källtemperatur** → **Uppmätt övre källtemperatur**. Byter den onaturliga sensorbeskrivningen Faktisk mot Uppmätt. - `component::openai_conversation::config_subentries::stt::entry_type`: **Tal-till-text** → **Taligenkänning**. Synkar med etablerad HA-term för Speech-to-text, som redan används för en annan STT-entitet i källans svenska TM. - `component::openai_conversation::config_subentries::stt::initiate_flow::reconfigure`: **Konfigurera om tjänst för tal-till-text** → **Konfigurera om tjänsten för taligenkänning**. Använder samma etablerade term och naturlig svensk nominalfras. - `component::openai_conversation::config_subentries::stt::initiate_flow::user`: **Lägg till tjänst för tal-till-text** → **Lägg till tjänst för taligenkänning**. Använder samma etablerade term konsekvent i hela STT-konfigurationsflödet. - Övriga 103 aktuella strängar behölls efter radgranskning. 31 aktuella nycklar fanns i tidigare dokumentation och återkontrollerades mot aktuell källa och Lokalise. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell flaggade endast `zone` ur en platshållare; ingen stavningsanmärkning i svensk löptext. - Inga verktygsändringar behövdes och ingen release skapades. - Inga olösta referenser eller osäkra förslag återstår. Se `2026-11-26-reviewed-core-49337-49456.md` och dess JSON-underlag.

### Batch: 49,457–49,576

120 positioner granskades: 115 aktuella Core-nycklar (101 direkta strängar och 14 referenser) samt fem historiska poster utan aktuell källväg; alla fem fanns dokumenterade sedan tidigare. Alla 14 referenser matchar engelsk källa och svensk måltext efter synkning. Platshållare 120/120; inga pluralnycklar. 10 korrigeringar sparades och återlästes från Lokalise: - `component::compit::entity::sensor::buffer_set_temperature::name`: **Inställd bufferttemperatur** → **Börvärde för bufferttemperatur**. Namn på ett inställt temperaturbörvärde; ”buffer set temperature” avser målvärde. - `component::compit::entity::sensor::co2_percent::name`: **CO2-procent** → **CO2-halt**. I källkoden har sensorn procentenhet och representerar koncentration; svensk term är halt. ASCII-formen behåller samma CO2-notation som källtexten och Home Assistant-gränssnittet. - `component::compit::entity::sensor::ventilation_alarm::state::damaged_exhaust_sensor`: **Skadad frånflödessensor** → **Skadad frånluftssensor**. Ventilationsfackterm; exhaust är frånluft, inte frånflöde. - `component::compit::entity::sensor::ventilation_alarm::state::damaged_supply_sensor`: **Skadad tillflödessensor** → **Skadad tilluftssensor**. Ventilationsfackterm; supply air är tilluft. - `component::roborock::entity::binary_sensor::detergent_empty::state::off`: **Tillgänglig** → **Tillgängligt**. Available beskriver här tvättmedel: tillgängligt medel. - `component::roborock::entity::binary_sensor::softener_empty::state::off`: **Tillgänglig** → **Tillgängligt**. Available beskriver här sköljmedel: tillgängligt medel. - `component::roborock::entity::select::drying_mode::state::quick`: **Snabb** → **Snabbtorkning**. Kort program för torkning; ”Quick” är tvetydigt som fristående alternativ. - `component::roborock::entity::binary_sensor::detergent_empty::state::on`: **Tomt** → **Tom**. Alias måste följa gemensam måltext common::state::empty. - `component::roborock::entity::binary_sensor::softener_empty::state::on`: **Tomt** → **Tom**. Alias måste följa gemensam måltext common::state::empty. - `component::compit::entity::sensor::charging_power::name`: **Laddningseffekt** → **Laddningsström**. I sensor.py är mätaren klassad som ström, med enheten milliampere; inte effekt. - Övriga aktuella strängar behölls efter radgranskning. Tidigare dokumenterade aktiva nycklar återkontrollerades mot aktuell källa och Lokalise. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Hunspell flaggade endast platshållare och tekniska termer och produktnamn, ingen stavningsanmärkning i svensk löptext. - Inga verktygsändringar behövdes och ingen release skapades. - Osäker referenstolkning: Roborock `Quick`-läge kontextualiserades till `Snabbtorkning`; enumdefinitionen ligger i ett externt bibliotek och kunde inte verifieras i checkouten. Se `2026-11-26-reviewed-core-49457-49576.md` och dess JSON-underlag.

### Batch: 49,577–49,696

120 positioner granskades: 117 aktuella Core-nycklar (112 direkta strängar och fem referenser) samt tre historiska poster utan aktuell källväg; alla tre fanns dokumenterade sedan tidigare. Alla fem referenser matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. En av de historiska posterna är helt tom i Lokalise och saknar aktuell källsträng. 19 korrigeringar sparades och återlästes från Lokalise: - `component::roborock::entity::select::program::state::air_refresh`: **Luftförnyelse** → **Luftuppfräschning**. Roborock-programmet Air Refresh återställer fräschören i kläder med luft; Luftförnyelse betyder i stället luftväxling. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::anti_allergen`: **Antiallergen** → **Antiallergiprogram**. Programnamn i tvättmaskinen; Antiallergiprogram uttrycker programmets funktion idiomatiskt. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::exo_40_60`: **Exo 40/60** → **Eco 40–60**. Roborocks officiella programlista kallar tvättprogrammet Eco 40-60; Exo är en källstavning som inte stämmer med produktnamnet. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::quick`: **Snabb** → **Snabbtvätt**. Wash program; Quick avser snabbtvätt. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::sanitize`: **Sanera** → **Desinfektion**. Tvättprogrammet Sanitize desinficerar textilier; sanera används främst om områden eller miljöer. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::roborock::entity::select::program::state::silk`: **Silke** → **Siden**. Tvättprogram för sidenplagg; siden är den svenska beteckningen på silkestyg. Källa: https://global.roborock.com/pages/washer-dryer-compare - `component::zha::entity::number::closed_limit_lift::name`: **Lyftets stängda gränsläge** → **Gräns för lyft i stängt läge**. Gör gränsvärdets funktion och fönsterskyddets läge tydligare. - `component::zha::entity::number::closed_limit_tilt::name`: **Vinklingens stängda gränsläge** → **Gräns för vinkling i stängt läge**. Gör gränsvärdets funktion och fönsterskyddets läge tydligare. - `component::zha::entity::number::minimum_on_level::name`: **Lägsta på-nivå** → **Minsta ljusnivå vid påslagning**. Zigbee-attributet anger den minsta ljusnivå som sätts när lampan slås på; ”på-nivå” är oklart på svenska. Källa: [Zigbee2MQTT, Ubisys D1](https://www.zigbee2mqtt.io/devices/D1.html). - `component::zha::entity::number::open_limit_lift::name`: **Lyftets öppna gränsläge** → **Gräns för lyft i öppet läge**. Gör gränsvärdets funktion och fönsterskyddets läge tydligare. - `component::zha::entity::number::open_limit_tilt::name`: **Vinklingens öppna gränsläge** → **Gräns för vinkling i öppet läge**. Gör gränsvärdets funktion och fönsterskyddets läge tydligare. - `component::zha::entity::number::pir_o_to_u_delay::name`: **Fördröjning från upptaget till ledigt** → **Fördröjning från närvaro till frånvaro**. PIR-sensorns occupancy-status översätts tydligare som närvaro/frånvaro. - `component::zha::entity::number::pir_u_to_o_delay::name`: **Fördröjning från ledigt till upptaget** → **Fördröjning från frånvaro till närvaro**. PIR-sensorns occupancy-status översätts tydligare som frånvaro/närvaro. - `component::zha::entity::number::tilt_turn_time_close_to_open::name`: **Tid för vinkling (stängd till öppen)** → **Vinklingstid från stängt till öppet**. Kortare och naturligare parameteretikett; riktningen behålls. - `component::zha::entity::number::tilt_turn_time_open_to_close::name`: **Tid för vinkling (öppen till stängd)** → **Vinklingstid från öppet till stängt**. Kortare och naturligare parameteretikett; riktningen behålls. - `component::zha::entity::number::travel_time_close_to_open::name`: **Rörelsetid (stängd till öppen)** → **Rörelsetid från stängt till öppet**. Gör tidsintervallets riktning idiomatisk och tydlig. - `component::zha::entity::number::travel_time_open_to_close::name`: **Rörelsetid (öppen till stängd)** → **Rörelsetid från öppet till stängt**. Gör tidsintervallets riktning idiomatisk och tydlig. - `component::zha::entity::select::window_covering_type::name`: **Typ av fönstertäckning** → **Typ av fönsterskydd**. Fönsterskydd är en naturligare svensk samlingsbeteckning för jalusier, persienner och liknande täckningar. - `component::zha::entity::select::phase_control::name`: **Faskontroll** → **Fasstyrning**. Home Assistant-minnet har ”Fasstyrning för dimmer” för samma tekniska term; i den generiska etiketten används kortformen Fasstyrning. - Övriga 98 aktuella strängar behölls efter radgranskning. 18 aktuella nycklar fanns i tidigare dokumentation och återkontrollerades mot aktuell källa och Lokalise. - `svlang skrivregler --enable-interpunktion` och svengelska: inga träffar. Efter verktygsuppdateringen flaggade Hunspell endast `Auto` och identifierarna/platshållarna `entity`, `entry`; inga svenska målord flaggades. - Roborock-programnamnen jämfördes med tillverkarens officiella [programlista](https://global.roborock.com/pages/washer-dryer-compare). Hunspell fick fyra verifierade ord/termer (`Duntvätt`, `vinklingstid`, `dimningsnivå`, `Fasstyrning`); 19/19 regressionstester passerade. Paketet släpptes inte på nytt eftersom dagens release redan gjorts. - Två osäkra poster kräver kontextuppföljning: `component::roborock::entity::select::program::state::heavy` (”Tung”; kan avse Heavy Duty) och `component::zha::entity::number::turnaround_guard_time` (”Vändningstid för vakt”; möjlig betydelse ”Väntetid vid riktningsbyte”). Se `2026-11-26-reviewed-core-49577-49696.md` och dess JSON-underlag.

### Batch: 49,697–49,816

120 positioner granskades: 104 aktuella Core-nycklar (81 direkta strängar och 23 referenser) samt 16 historiska poster utan aktuell källväg; alla 16 fanns dokumenterade sedan tidigare. Alla referenser matchar engelsk källa och svensk måltext. Platshållare 120/120; inga pluralnycklar. 15 korrigeringar sparades och återlästes från Lokalise: - `component::volvo::selector::service_param_image::options::exterior_back`: **Utsida, bak** → **Utvändig vy bakifrån**. Volvo services.py mappar detta till bildvinkel rear; etiketten beskriver vyn, inte karossdelen. - `component::volvo::selector::service_param_image::options::exterior_back_left`: **Utsida, vänster bak** → **Utvändig vy snett bakifrån från vänster**. Källkoden mappar till threeQuartersRearLeft. - `component::volvo::selector::service_param_image::options::exterior_back_right`: **Utsida, höger bak** → **Utvändig vy snett bakifrån från höger**. Källkoden mappar till motsatt bakre trekvartsvy. - `component::volvo::selector::service_param_image::options::exterior_front`: **Utsida, fram** → **Utvändig vy framifrån**. Volvo services.py mappar detta till bildvinkel front. - `component::volvo::selector::service_param_image::options::exterior_front_left`: **Utsida, vänster fram** → **Utvändig vy snett framifrån från vänster**. Källkoden mappar till threeQuartersFrontLeft. - `component::volvo::selector::service_param_image::options::exterior_front_right`: **Utsida, höger fram** → **Utvändig vy snett framifrån från höger**. Källkoden mappar till motsatt främre trekvartsvy. - `component::volvo::selector::service_param_image::options::exterior_side_left`: **Utsida, vänster sida** → **Utvändig vy från vänster**. Källkoden mappar detta till bildvinkeln left. - `component::volvo::selector::service_param_image::options::exterior_side_right`: **Utsida, höger sida** → **Utvändig vy från höger**. Källkoden mappar detta till bildvinkeln right. - `component::volvo::services::get_image_url::description`: **Hämtar URL:en för en eller flera fordonsspecifika bilder.** → **Hämtar URL:en till en eller flera bilder av fordonet.** Naturligare svenskt uttryck för länkar till bilbilder. - `component::volvo::services::get_image_url::fields::entry::description`: **Den post som bilderna för fordonet ska hämtas för.** → **Konfigurationsposten som bilderna ska hämtas för.**. Entry är Home Assistant-konfigurationsposten som identifierar Volvo-kontot. - `component::sonarr::services::get_wanted::name`: **Hämta saknade** → **Hämta saknade avsnitt**. Sonarr-tjänsten hämtar saknade/efterfrågade avsnitt; objektet bör anges i tjänstenamnet. - `component::anthropic::config_subentries::conversation::step::model::data::code_execution`: **Exekvering av kod** → **Kodkörning**. Etablerat och kort svenskt namn för möjligheten att låta modellen köra kod. - `component::anthropic::config_subentries::conversation::step::model::data_description::code_execution`: **Tillåt modellen att exekvera kod i en säker sandlådemiljö, vilket gör det möjligt att analysera data och utföra komplexa beräkningar.** → **Tillåt modellen att köra kod i en säker sandlådemiljö så att den kan analysera data och utföra komplexa beräkningar.**. ”Köra kod” är idiomatisk svenska; meningen blir rakare utan nominalfrasen ”vilket gör det möjligt”. - `component::hassio::exceptions::mount_reload_invalid_device::message`: **Enheten är inte en monteringspunkt för supervisor** → **Enheten är inte en monteringspunkt för Supervisor**. Supervisor är produktnamnet för Home Assistant-komponenten och skrivs med versal. - `component::hassio::services::mount_reload::name`: **Ladda om nätverkslagring** → **Ladda om monteringspunkten för nätverkslagring**. Källan anger att det är mount-punkten som laddas om, inte lagringsmediet generellt. - Övriga 89 aktuella strängar behölls efter radgranskning. 24 positioner hade tidigare dokumenterats och återkontrollerades mot aktuell Core-källa och Lokalise. - `svlang skrivregler --enable-interpunktion`: inga fel. Svengelska-kontrollen gav en falsk positiv träff på `backups` i ett bokstavligt kodexempel; inga engelska ord i svensk löptext. Hunspell flaggade endast identifierare/platshållare och enhetsbeteckningar. - Hunspell fick stöd för verifierade HA-ord och produktnamn (`Duntvätt`, `vinklingstid`, `dimningsnivå`, `Fasstyrning`, `Fully`, `Sonarr`, `Sonarr-post`, `Powerfox`, `Powerfox-tjänsten`). 19/19 tester passerade; ingen andra paketrelease samma dag. - Osäker term som kräver produktkontext: `component::smarttub::entity::sensor::blowout_cycle::name`; nuvarande `Utblåsningscykel` behålls tills SmartTub dokumenterar vad cykeln avser. Se `2026-11-26-reviewed-core-49697-49816.md` och dess JSON-underlag.

### Batch: 49,817–49,936

Alla 120 positioner radgranskades mot aktuell Core-källa och Lokalise. 95 strängar har direkt källtext och 16 är referensalias; samtliga 111 aktuella poster behölls i minnesmanifestet. Nio källfrånvarande poster var redan dokumenterade och uteslöts ur aktuellt TM. Alla 16 alias matchar sina engelska källor och svenska mål efter uppdatering. Platshållare stämmer för 120/120 positioner; inga pluralformer förekommer. **60 direkta måltexter och 4 referens-/retroaktiva mål uppdaterades i Lokalise, totalt 64 ändringar. Alla lästes tillbaka från API:t.** Övriga 35 aktuella direkttexter behölls efter granskning. Se `2026-11-26-reviewed-core-49817-49936.md` och dess JSON-underlag.

### Batch: 49,937–50,056

Alla 120 positioner matchade aktuell Core-källa. Samtliga 120 måltexter radgranskades; **99 ändringar sparades och återlästes från Lokalise**, och 21 befintliga översättningar behölls. Åtta poster hade dokumenterats tidigare och återkontrollerades mot källrevisionen och livevärdena. Inga aliasreferenser, saknade källor eller pluralformer förekom. Platshållare matchar för 120/120. Se `2026-11-27-reviewed-core-49937-50056.md` och dess JSON-underlag.

### Batch: 50,057–50,176

120 Lokalise-positioner granskades. 78 nycklar finns i aktuell Core-källa (59 direktöversatta och 19 aliasreferenser); 42 källfrånvarande poster har alla tidigare dokumenterats och uteslöts från aktuell TM. Alla 19 alias kontrollerades mot måltext och målöversättning. Platshållare: 78/78 matchar. Inga pluralnycklar. 19 ändringar sparades och lästes tillbaka via API; 59 befintliga mål verifierades live och behölls. Se `2026-11-27-reviewed-core-50057-50176.md` och dess JSON-underlag.

### Batch: 50,177–50,296

120 positioner granskades. 101 nycklar matchar aktuell Core-källa (75 direkta strängar och 26 alias); 19 källfrånvarande nycklar är alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 26 alias kontrollerades mot måltext och målöversättning. Platshållare matchar för 101/101 aktuella poster; inga pluralnycklar. 17 direkta rättelser sparades och lästes tillbaka via API. En referensöversättning uppdaterades automatiskt när dess mål ändrades, och återlästes. Totalt 18 mål ändrades; 83 översättningar behölls efter livegranskning. Se `2026-11-27-reviewed-core-50177-50296.md` och dess JSON-underlag.

### Batch: 50,297–50,416

120 Lokalise-positioner granskades. 78 nycklar matchar aktuell Core-källa (45 direkta och 33 alias); 42 källfrånvarande nycklar var dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 33 alias kontrollerades mot måltext och målöversättning. Platshållare matchar för 78/78 aktuella poster; inga pluralnycklar. Nio rättelser sparades och lästes tillbaka via API; 69 befintliga mål behölls efter granskning. Se `2026-11-27-reviewed-core-50297-50416.md` och dess JSON-underlag.

### Batch: 50,417–50,536

120 positioner granskades. 95 nycklar matchar aktuell Core-källa (59 direkta och 36 alias); 25 källfrånvarande nycklar har alla dokumenterats tidigare och uteslöts ur aktuell TM. Alla 36 alias kontrollerades mot måltext och målöversättning. Platshållare matchar för 95/95 aktuella poster; inga pluralnycklar. 14 rättelser sparades och lästes tillbaka via API; 81 befintliga mål behölls efter granskning. Se `2026-11-27-reviewed-core-50417-50536.md` och dess JSON-underlag.

### Batch: 50,537–50,656

120 positioner granskades. 115 nycklar matchar aktuell Core-källa (85 direkta och 30 alias); fem källfrånvarande nycklar är dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 30 alias kontrollerades mot måltext och målöversättning. Två Victron BLE-alias rättades så att de åter matchar sina larmmål. Platshållare matchar för 115/115 aktuella poster; inga pluralnycklar. 31 direkta rättelser och två aliasrättelser sparades och lästes tillbaka via API; 82 aktiva mål behölls efter granskning. Se `2026-11-27-reviewed-core-53177-53296.md` och dess JSON-underlag.

### Batch: 50,657–50,776

120 positioner granskades. 113 nycklar matchar aktuell Core-källa (80 direkta och 33 alias); sju källfrånvarande nycklar är tidigare dokumenterade och uteslöts ur aktuell TM. Alla 33 alias kontrollerades mot måltext och målöversättning och matchar. Platshållare matchar för samtliga 113 aktuella poster; inga pluralnycklar. 16 rättelser sparades i Lokalise och lästes tillbaka via API; övriga aktuella mål verifierades utan ändring. Se `2026-11-27-reviewed-core-50657-50776.md` och dess JSON-underlag.

### Batch: 50,777–50,896

120 positioner granskades. 118 nycklar matchar aktuell Core-källa (77 direkta och 41 referensalias); två källfrånvarande nycklar var tidigare rapporterade och uteslöts ur aktuell TM. Alla 41 alias kontrollerades före och efter synkning; samtliga matchar efteråt. Platshållare matchar för samtliga 118 aktuella poster; inga pluralnycklar. Sju ändringar sparades och lästes tillbaka via Lokalise API: fyra direkta och tre synkade alias. 23 poster fanns i tidigare rapporter; de jämfördes med live-data så avvikelser kunde upptäckas. Se `2026-11-27-reviewed-core-50777-50896.md` och dess JSON-underlag.

### Batch: 50,897–51,016

120 positioner granskades. 92 nycklar matchar aktuell Core-källa (74 direkta och 18 referensalias); 28 källfrånvarande nycklar var samtliga rapporterade sedan tidigare och uteslöts ur aktuell TM. Alla 18 alias och platshållare för samtliga 92 aktuella poster matchar; inga pluralnycklar. 13 ändringar sparades och lästes tillbaka via API. 45 poster fanns i tidigare rapporter och jämfördes med aktuell källtext och live-översättning. Se `2026-11-27-reviewed-core-50897-51016.md` och dess JSON-underlag.

### Batch: 51,017–51,136

120 positioner granskades. 85 nycklar matchar aktuell Core-källa (68 direkta och 17 referensalias); 35 källfrånvarande nycklar var alla tidigare rapporterade och uteslöts ur aktuell TM. Alla 17 alias, platshållare för samtliga 85 aktuella poster och nyckelidentiteter verifierades live; inga pluralnycklar. 12 rättelser sparades och lästes tillbaka via Lokalise API. 41 poster fanns i tidigare rapporter och jämfördes mot aktuell källa och live-data. Se `2026-11-27-reviewed-core-51017-51136.md` och dess JSON-underlag.

### Batch: 51,137–51,256

120 positioner granskades. 105 nycklar matchar aktuell Core-källa (54 direkta och 51 referensalias); 15 källfrånvarande nycklar var alla tidigare rapporterade och uteslöts ur aktuell TM. Alla 51 alias, platshållare för samtliga 105 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. 16 rättelser sparades och lästes tillbaka via Lokalise API. 26 poster fanns i tidigare rapporter och jämfördes med aktuell källa och live-översättning. Se `2026-11-27-reviewed-core-51137-51256.md` och dess JSON-underlag.

### Batch: 51,257–51,376

120 positioner granskades. 37 nycklar matchar aktuell Core-källa (25 direkta och 12 referensalias); 83 källfrånvarande nycklar var alla rapporterade sedan tidigare och uteslöts ur aktuell TM. Alla 12 alias, platshållare för samtliga 37 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Två rättelser sparades och lästes tillbaka via Lokalise API. 89 poster fanns i tidigare rapporter och jämfördes mot aktuell källa och live-text. Se `2026-11-27-reviewed-core-51257-51376.md` och dess JSON-underlag.

### Batch: 51,377–51,496

120 positioner granskades. 36 nycklar matchar aktuell Core-källa (28 direkta och 8 referensalias); 84 källfrånvarande nycklar var alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 8 alias, platshållare för samtliga 36 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. En språklig rättelse sparades och lästes tillbaka via Lokalise API. Air-quality-termer kontrollerades mot tidigare rapporter och verifierade TM-värden för att undvika dubbelarbete. Se `2026-11-27-reviewed-core-51377-51496.md` och dess JSON-underlag.

### Batch: 51,497–51,616

120 positioner granskades. 47 nycklar matchar aktuell Core-källa (36 direkta och 11 referensalias); 73 källfrånvarande nycklar var alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 11 alias, platshållare för samtliga 47 aktiva poster och manifestidentiteter verifierades live. Inga pluralnycklar eller textändringar behövdes. Tidigare rapporter och TM kontrollerades för att undvika dubbelarbete. Se `2026-11-27-reviewed-core-51497-51616.md` och dess JSON-underlag.

### Batch: 51,617–51,736

120 positioner granskades. 38 nycklar matchar aktuell Core-källa (30 direkta och 8 referensalias); 82 källfrånvarande nycklar var alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 8 alias, platshållare för samtliga 38 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Fyra Proxmox-etiketter rättades och lästes tillbaka via Lokalise API. Proxmox-koden bekräftar att dessa sensorer mäter kumulativa bytevärden. Övriga air-quality-, vattenvärmar- och illuminance-termer behölls efter kontextkontroll. Se `2026-11-27-reviewed-core-51617-51736.md` och dess JSON-underlag.

### Batch: 51,737–51,856

120 positioner granskades. 70 nycklar matchar aktuell Core-källa (57 direkta och 13 referensalias); 50 källfrånvarande nycklar var alla dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 13 alias, platshållare för samtliga 70 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. 13 rättelser sparades och lästes tillbaka via Lokalise API. Solarman-fälten jämfördes med tidigare godkända rapporter och integrationskällan; `act` rättades retroaktivt till `aktiv` i åtta energietiketter. Två andra riktade energinamn (positiv/omvänd) kräver kontroll av enhetens semantik innan eventuell ändring. Se `2026-11-27-reviewed-core-51737-51856.md` och dess JSON-underlag.

### Batch: 51,857–51,976

120 positioner granskades. 86 nycklar matchar aktuell Core-källa (54 direkta och 32 referensalias); 34 källfrånvarande nycklar var alla dokumenterade tidigare och uteslöts ur aktuell TM. Alla 32 alias, platshållare för samtliga 86 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Sex direkta rättelser (däribland två delade Proxmox-mål) och två referensalias uppdaterades och lästes tillbaka via Lokalise API. Se `2026-11-27-reviewed-core-51857-51976.md` och dess JSON-underlag.

### Batch: 51,977–52,096

120 positioner granskades. 103 nycklar matchar aktuell Core-källa (65 direkta och 38 referensalias); 17 källfrånvarande nycklar var dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 38 alias, platshållare för samtliga 103 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Fyra direkta ZHA-etiketter rättades samt Home Assistants ”Power on” från felaktiga ”Av” till ”Slå på” i gemensam nyckel, LG-alias och händelsetext. Alla sju Lokalise-poster lästes tillbaka. De två retroaktiva posterna utanför intervallet ingår i TM-manifestet. Se `2026-11-27-reviewed-core-51977-52096.md` och dess JSON-underlag.

### Batch: 52,097–52,216

120 positioner granskades. 45 nycklar matchar aktuell Core-källa (30 direkta och 15 referensalias); 75 källfrånvarande nycklar var dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 15 alias, platshållare för samtliga 45 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Tre rättelser sparades och lästes tillbaka via Lokalise API. Tidigare rapporter kontrollerades för att undvika dubbelarbete. Se `2026-11-27-reviewed-core-52097-52216.md` och dess JSON-underlag.

### Batch: 52,217–52,336

120 positioner granskades. 73 nycklar matchar aktuell Core-källa (64 direkta och 9 referensalias); 47 källfrånvarande nycklar var tidigare dokumenterade och uteslöts ur aktuell TM. Alla 9 alias, platshållare för samtliga 73 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Sex rättelser sparades och lästes tillbaka via Lokalise API. Se `2026-11-27-reviewed-core-52217-52336.md` och dess JSON-underlag.

### Batch: 52,337–52,456

120 positioner granskades. 118 nycklar matchar aktuell Core-källa (87 direkta och 31 referensalias); två källfrånvarande nycklar var dokumenterade sedan tidigare och uteslöts ur aktuell TM. Alla 31 alias, platshållare för samtliga 118 aktiva poster och manifestidentiteter verifierades live; inga pluralnycklar. Tretton Chess.com-strängar rättades och lästes tillbaka. Telegrams gemensamma parse-mode-text ändrades och synkades till alla sju alias; samtliga åtta poster lästes tillbaka. De sju retroaktiva målen utanför intervallet ingår i TM-manifestet. Se `2026-11-27-reviewed-core-52337-52456.md` och dess JSON-underlag.

### Batch: 52,457–52,576

120 positioner granskades: 47 direkta nycklar, 32 referensalias och 41 nycklar utan motsvarande aktuell källtext. Samtliga 41 frånvarande nycklar förekommer i tidigare rapporter. De 32 aliasen verifierades mot live-mål i Lokalise; engelska och svenska matchar i alla fall. Platshållarkontroll passerade för alla 79 aktuella poster. Inga pluralformer fanns i batchen. 49 poster fanns i tidigare rapporter och kontrollerades mot aktuell källrevision och live-text. Inga ändringar behövde skickas till Lokalise i denna batch. Se `2026-11-27-reviewed-core-52457-52576.md` och dess JSON-underlag.

## Aktuell status – 2026-11-27

Senaste granskade position: **52,576** av 77 656. Nästa position: **52,577**; **25,080 positioner återstår**. 77 636 aktiva nycklar i totalomfånget; arbete fortsätter. Home Assistant Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`.


### Senaste batch: 52 577–52 696

120 positioner granskades: 14 direkta nycklar, 44 alias och 62 tidigare rapporterade, källfrånvarande nycklar. Fyra Growatt-feltexter rättades och API-lästes tillbaka; två är retroaktiva korrigeringar av redan granskade fel. Alla 44 alias och platshållare för 58 aktuella nycklar verifierades. `svlang` gav inga skrivregelfel och 10/10 naturlighetspoäng för de nya formuleringarna; Hunspell markerade bara tidsformaten. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska).

## Aktuell status – 2026-11-27

Senaste granskade position: **52 696** av 77 656. Nästa position: **52 697**; **24 960 positioner återstår**. 77 636 aktiva nycklar i totalomfånget. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 52 697–52 816

120 positioner granskades: 50 direkta strängar, 19 alias och 51 tidigare dokumenterade, källfrånvarande nycklar. Tretton språkliga och grammatiska korrigeringar sparades och API-lästes tillbaka, bland annat retroaktiva rättelser av batteri-/luftfuktartermer och ett borttagningsmeddelande. Alla 19 alias och platshållare för 69 aktuella poster matchar. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska). Se `2026-11-27-reviewed-core-52697-52816.md`.

## Aktuell status – 2026-11-27

Senaste granskade position: **52 816** av 77 656. Nästa position: **52 817**; **24 840 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Senaste batch: 52 697–52 816

120 positioner granskades: 50 direkta strängar, 19 alias och 51 tidigare dokumenterade, källfrånvarande nycklar. Tretton korrigeringar sparades och API-lästes tillbaka. Alla 19 alias och platshållare för 69 aktuella poster matchar. Den gamla förinstallerade `svlang`-versionen gav falsklarm; lokal aktuell version installerades och användes i slutkontrollen. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska).

## Aktuell status – 2026-11-27

Senaste granskade position: **52 816** av 77 656. Nästa position: **52 817**; **24 840 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 52 817–52 936

120 positioner granskades: 64 direkta nycklar, 16 alias och 40 tidigare dokumenterade källfrånvarande nycklar. Tretton översättningar korrigerades och lästes tillbaka via Lokalise API, inklusive Anthropic-undantag, tidsstämpelstext och artikelbruk i tillståndsetiketter. Alla 16 alias och platshållare för 80 aktuella poster verifierades. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska).

## Aktuell status – 2026-11-27

Senaste granskade position: **52 936** av 77 656. Nästa position: **52 937**; **24 720 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 52 937–53 056

120 positioner granskades: 86 direkta nycklar, 21 alias och 13 tidigare dokumenterade källfrånvarande nycklar. 31 översättningar rättades och API-lästes tillbaka, bland annat trasig länkmarkup i BMW-feltext och flera HTML5-/shell-/Evohome-termer. Alla 21 alias och platshållare för 107 aktuella nycklar matchar. Hunspell kompletterades med godkända svenska teknikord och testerna passerade 19/19; `svlang` gav 10/10. TMX validerar med 35 748 poster (35 517 Lokalise-ID, 231 historiska).

## Aktuell status – 2026-11-27

Senaste granskade position: **53 416** av 77 656. Nästa position: **53 417**; **24 240 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

Kompletterande granskning utanför den löpande ordningen: position 46 937–47 056; 17 rättelser och 47 retroaktiva OAuth2-alias sparades/lästes tillbaka. Se `2026-11-27-supplemental-reviewed-core-46937-47056.md`. Den sekventiella markören påverkas inte.


## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **55 696** av 77 656. Nästa position: **55 697**; **21 960 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

### Batch: 55 697–55 816

120 positioner radgranskades: 50 aktuella direkta strängar, 14 referenser och 56 historiska nycklar vars källväg saknas i aktuell Core. Alla 56 historiska poster fanns i tidigare rapporter. 15 rättelser i intervallet och en retroaktiv rättelse sparades och lästes tillbaka i Lokalise; alla 14 referensmål matchar. Platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel; Hunspell-flaggorna bedömdes manuellt och motiverade ingen ordlisteändring. TMX validerar med 35 753 poster (35 522 Lokalise-ID, 231 historiska), speglarna är byteidentiska.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **55 816** av 77 656. Nästa position: **55 817**; **21 840 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

### Batch: 55 817–55 936

120 positioner radgranskades: 78 direkta aktuella strängar, 33 referenser (19 unika mål) och nio tidigare dokumenterade källfrånvarande nycklar. 14 rättelser sparades och API-lästes tillbaka. Alla referensmål matchar; platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel. FUMIS-termer kontrollerades mot tillverkarens fellista. TMX validerar med 35 753 poster (35 522 Lokalise-ID, 231 historiska); live-verifiering mot Lokalise passerade för samtliga 111 aktuella manifestposter.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **55 936** av 77 656. Nästa position: **55 937**; **21 720 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

### Batch: 55 937–56 056

120 positioner radgranskades: 53 direkta aktuella strängar, 59 referenser (29 unika mål) och åtta tidigare dokumenterade källfrånvarande nycklar. 25 rättelser sparades och API-lästes tillbaka. Alla referensmål matchar; platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel; Hunspell-flaggor var produktnamn, platshållare eller tekniska förkortningar. TMX validerar med 35 753 poster (35 522 Lokalise-ID, 231 historiska). Liveverifiering passerade för samtliga 112 aktuella manifestposter.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **56 056** av 77 656. Nästa position: **56 057**; **21 600 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

### Batch: 56 057–56 176

120 positioner radgranskades: 74 direkta aktuella strängar, 34 referenser (17 unika mål) och tolv tidigare dokumenterade källfrånvarande nycklar. 29 rättelser sparades och API-lästes tillbaka. Alla referensmål matchar; platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel. Home Assistants PTDevices- och Overkiz-dokumentation samt V2C:s produktinformation användes för kontextkontroller. TMX validerar med 35 753 poster (35 522 Lokalise-ID, 231 historiska). Liveverifiering passerade för samtliga 108 aktuella manifestposter.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **56 176** av 77 656. Nästa position: **56 177**; **21 480 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

### Batch: 56 177–56 296

120 positioner radgranskades: 69 direkta aktuella strängar, 25 referenser (19 unika mål) och 26 tidigare dokumenterade källfrånvarande nycklar. 11 rättelser sparades och API-lästes tillbaka; de delade Grand Lyon-målen uppdaterades och referenserna verifierades mot dem. Platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel. Hunspell saknade den verifierade DNS-termen `DNS-resolver`; fyra former lades till i båda ordlistorna och regressionerna. Tester passerade 19/19; ingen ny release gjordes eftersom dagens release redan skapats. TMX validerar med 35 753 poster (35 522 Lokalise-ID, 231 historiska), liveverifiering passerade för 94/94 aktuella poster.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **56 296** av 77 656. Nästa position: **56 297**; **21 360 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 56 297–56 416

120 positioner radgranskades: 81 direkta aktuella strängar, 28 referenser (20 unika mål) och elva tidigare dokumenterade nycklar utan aktuell källväg. Alla referensägare matchar målens engelska och svenska texter. Elva rättelser sparades i Lokalise och lästes tillbaka via API. Platshållare 120/120; inga pluralnycklar. `svlang` hittade inga skrivregelfel; Hunspell flaggade endast `nickname` och `topic` i testfilen, båda avsiktliga källtermer/platshållare. Den generiska Tuya-etiketten för `coil_freeze` står kvar som osäker uppföljning eftersom källan inte anger vilken typ av HVAC-spole som avses. TMX validerar med 35 753 poster; live-manifestverifiering passerade 109/109.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **56 416** av 77 656. Nästa position: **56 417**; **21 240 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 56 417–56 536

120 positioner radgranskades: 92 direkta aktuella strängar, 22 referenser (15 unika mål) och sex tidigare dokumenterade nycklar utan aktuell källväg. Alla referensägare matchar målens engelska och svenska texter. 27 rättelser sparades i Lokalise och lästes tillbaka via API. Platshållare 120/120; inga pluralnycklar. `svlang` hittade inga skrivregelfel. Hunspell-flaggor var produktnamn eller tekniska identifierare. Inga nya osäkra fall eller olösta referenser identifierades. TMX validerar med 35 753 poster; live-manifestverifiering passerade 114/114.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **56 536** av 77 656. Nästa position: **56 537**; **21 120 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 56 537–56 656

120 positioner radgranskades: 87 direkta aktuella strängar, 23 referenser (13 unika mål) och tio tidigare dokumenterade nycklar utan aktuell källväg. Alla referensägare matchar målens engelska och svenska texter. 36 direkta rättelser sparades i Lokalise och lästes tillbaka via API; sex delade referensägare följde sina uppdaterade mål och lästes också tillbaka. Platshållare 120/120; inga pluralnycklar. `svlang` hittade inga skrivregelfel. Hunspell-flaggor var produktnamn, förkortningar och tekniska identifierare. Home Assistants Guntamatic-dokumentation och Guntamatics BMK-handbok bekräftar att `Buffer load` är bufferttankens laddningsgrad. `Vlach` och `Sabian` är osäkra helgdagskategorier vars svenska former kräver uppföljning. TMX validerar med 35 753 poster; live-manifestverifiering passerade 110/110.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **56 656** av 77 656. Nästa position: **56 657**; **21 000 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 56 657–56 776

120 positioner radgranskades: 78 direkta aktuella strängar, 39 referenser (36 unika mål) och tre tidigare dokumenterade nycklar utan aktuell källväg. Alla referensägare matchar målens engelska och svenska texter. 37 direkta rättelser sparades i Lokalise och lästes tillbaka; fyra delade knappnamnsreferenser följde sina uppdaterade mål och lästes också tillbaka. Platshållare 120/120; inga pluralnycklar. `svlang` hittade inga skrivregelfel. Hunspell-flaggor var produktnamn och tekniska identifierare. Home Assistants IMGW-PIB-dokumentation bekräftar att vegetationssensorerna mäter procentuell täckningsgrad. `EZ Adjust` i LG:s fjärrkontrollhändelser står kvar som osäker uppföljning. Föregående blocks osäkra kategorier `Vlach` och `Sabian` är fortfarande öppna. TMX validerar med 35 753 poster; live-manifestverifiering passerade 117/117.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **57 256** av 77 656. Nästa position: **57 257**; **20 400 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.


### Batch: 56 777–56 896

120 positioner radgranskades: 95 direkta aktuella strängar, 21 referenser och fyra tidigare dokumenterade nycklar utan aktuell källväg. 25 direkta texter (24 batchnycklar samt ett delat Anthropic-referenstarget) sparades och API-lästes tillbaka; referenser matchar 21/21 efter synkningen. Platshållare 120/120; inga pluralnycklar. `svlang` hittade inga skrivregelfel. Hunspell flaggade produktnamn och tekniska identifierare; inga ordlisteändringar behövdes. Öppna termuppföljningar: Marantz `Loudness`/`Source Direct`, PrusaLink `Farm mode` och Miele `Pot rests and filters`. TMX validerar med 35 753 poster; manifestet innehåller 116 aktuella poster.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **57 256** av 77 656. Nästa position: **57 257**; **20 400 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

### Batch: 56,897–57,016

120 positioner radgranskades: 113 direkta aktuella strängar, två referenser och fem tidigare dokumenterade nycklar utan aktuell källväg. 66 ändringar sparades och API-lästes tillbaka. Referenserna matchar 2/2; platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel. Freebox-källkod bekräftade betydelsen av `Cover`; SolarEdge- och Z-Wave JS-terminologi granskades i sammanhang. TMX validerar med 35 753 poster; manifestet innehåller 115 aktuella poster.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **57 256** av 77 656. Nästa position: **57 257**; **20 400 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

### Batch: 57,017–57,136

120 positioner radgranskades: 92 direkta aktuella strängar, 24 referenser och fyra tidigare dokumenterade nycklar utan aktuell källväg. 42 rättelser sparades och API-lästes tillbaka; alla 24 referenser matchar sina mål. Platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel. Hunspell-sv uppdaterades med TLS och regressioner; testsviten passerade 19/19. Ingen ny release skapades. TMX validerar med 35 753 poster; manifestet innehåller 116 aktiva poster.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **57 256** av 77 656. Nästa position: **57 257**; **20 400 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

### Batch: 57,137–57,256

120 positioner radgranskades: 77 direkta aktuella strängar, 42 referenser och en tidigare dokumenterad nyckel utan aktuell källväg. 29 direkta ändringar och två delade Victron-referensägare sparades och API-lästes tillbaka. Tre äldre förslag var redan korrekt sparade. Alla referenser matchar, platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel. TMX validerar med 35 753 poster; manifestet innehåller 119 aktiva poster.

## Sekventiell granskningsmarkör – 2026-11-27

Senaste granskade position: **57 256** av 77 656. Nästa position: **57 257**; **20 400 positioner återstår**. Core-källrevision: `1d07105b760c73093145526a51758938e87cc658`. Arbetet fortsätter.

### Batch: 57,257–57,376

120 positioner granskades: 78 aktuella direkta strängar, 36 referenser och sex tidigare dokumenterade nycklar utan aktuell källväg. 25 direkta rättelser sparades och API-lästes tillbaka. Alla referenser matchar; platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel. TMX valideras efter tillägg; manifestet har 114 aktiva nycklar.

Senaste position: **57 376** av 77 656. Nästa: **57 377**; **20 280 återstår**. Core-granskningen fortsätter.

### Batch: 57,377–57,496

120 positioner granskades: 89 direkta strängar, 27 referenser och fyra tidigare dokumenterade nycklar utan aktuell källväg. 17 rättelser sparades och API-lästes tillbaka. Alla referenser matchar; platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel. En Homematic IP-kammarsensor kvarstår som semantiskt osäker; fyra källvägar är historiska uppföljningar.

Senaste position: **57 496** av 77 656. Nästa: **57 497**; **20 160 återstår**. Granskningen fortsätter.

### Batch: 57 497–57 616

120 positioner granskades: 85 direkta strängar, 14 referenser och 21 tidigare dokumenterade historiska nycklar utan aktuell källväg. 12 rättelser sparades och API-lästes tillbaka. Två tidigare osparade förslag från intervallet 57 377–57 496 rättades retroaktivt (Duco och OVHcloud). Alla referenser matchar; platshållare 120/120, inga pluralnycklar. `svlang` och Hunspell riktad kontroll passerade.

Senaste position: **57 616** av 77 656. Nästa: **57 617**; **20 040 återstår**. Granskningen fortsätter.

### Batch: 57 617–57 736

120 positioner granskades: 53 aktuella direkta strängar, 43 referenser och 24 tidigare dokumenterade nycklar utan aktuell källväg. Tio rättelser sparades och lästes tillbaka. Alla referenser matchar; platshållare 120/120, inga pluralnycklar. `svlang` och Hunspell riktad kontroll passerade.

Senaste position: **57 736** av 77 656. Nästa: **57 737**; **19 920 återstår**. Arbetet fortsätter.

### Batch: 57 737–57 856

120 positioner granskades: 76 direkta aktuella strängar, 40 referenser och fyra tidigare dokumenterade nycklar utan aktuell källväg. 13 rättelser sparades och lästes tillbaka; en gemensam zonreferens rättades retroaktivt och båda aliasen verifierades. Alla referenser matchar, platshållare 120/120, inga pluralnycklar. `svlang` och Hunspell passerade.

Senaste position: **57 856** av 77 656. Nästa: **57 857**; **19 800 återstår**. Arbetet fortsätter.

### Batch: 57 857–57 976

120 positioner granskades: 92 aktuella direkta strängar och 28 referenser. 32 rättelser sparades och API-lästes tillbaka; en äldre Matter-term rättades retroaktivt. Alla referenser matchar; platshållare 120/120, inga pluralnycklar. `svlang` och Hunspell riktad kontroll passerade.

Senaste position: **57 976** av 77 656. Nästa: **57 977**; **19 680 återstår**. Granskningen fortsätter.

### Batch: 57 977–58 096

120 positioner granskades: 85 aktuella direkta strängar, 25 referenser och 10 historiska nycklar utan aktuell källväg. 25 rättelser sparades och API-lästes tillbaka. Alla referenser matchar; platshållare 120/120, inga pluralnycklar. `svlang` hittade inga skrivregelfel. HA-TMX uppdaterad och validerad.

Senaste position: **58 096** av 77 656. Nästa: **58 097**; **19 560 återstår**. Granskningen fortsätter.

### Batch: 58 097–58 216

120 positioner granskades: 76 aktuella strängar  31 referenser och 13 dokumenterade äldre sökvägar (sju källor flyttade  sex saknar motsvarande nyckel). 16 rättelser sparades och API-lästes tillbaka. Referenser 31/31; flyttade källor 7/7; platshållare 120/120. HA-TMX validerar.

Senaste position: **58 216** av 77 656. Nästa: **58 217**; **19 440 återstår**. Granskningen fortsätter.

### Batch: 58 217–58 336

120 positioner granskades: 92 aktuella strängar  20 referenser och åtta tidigare dokumenterade nycklar utan aktuell källväg. 19 rättelser sparades och API-lästes tillbaka. Referenser 20/20; platshållare 120/120. HA-TMX validerar.

Senaste position: **58 336** av 77 656. Nästa: **58 337**; **19 320 återstår**. Granskningen fortsätter.

### Batch: 58 337–58 456

120 positioner granskades: 80 aktuella strängar  28 referenser och 12 äldre/flyttade sökvägar. 23 ändringar sparades i intervallet och ett delat BleBox-mål rättades retroaktivt. Referenser 28/28; platshållare 120/120. HA-TMX validerar.

Senaste position: **58 456** av 77 656. Nästa: **58 457**; **19 200 återstår**. Granskningen fortsätter.

### Batch: 58 457–58 576

120 positioner granskades: 66 aktuella strängar  38 referenser och 16 tidigare dokumenterade saknade källvägar. 35 ändringar sparades och lästes tillbaka från Lokalise. Referenser 38/38; platshållare 120/120; inga pluralnycklar. HA-TMX validerad.

Senaste position: **58 576** av 77 656. Nästa: **58 577**; **19 080 återstår**. Granskningen fortsätter.

### Batch: 58 577–58 696

120 positioner granskades: 99 aktuella strängar  16 referenser och 5 tidigare dokumenterade saknade källvägar. 36 ändringar sparades och lästes tillbaka från Lokalise. Referenser 16/16; platshållare 120/120; inga pluralnycklar. HA-TMX validerad.

Senaste position: **58 696** av 77 656. Nästa: **58 697**; **18 960 återstår**. Granskningen fortsätter.

### Batch: 58 697–58 816

120 positioner granskades: 79 aktuella strängar  29 referenser och 12 tidigare dokumenterade saknade källvägar. 38 ändringar sparades och lästes tillbaka från Lokalise. Referenser 16/16; platshållare 120/120; inga pluralnycklar. HA-TMX validerad.

Senaste position: **58 816** av 77 656. Nästa: **58 817**; **18 840 återstår**. Granskningen fortsätter.

### Batch: 58 817–58 936

120 positioner granskades: 83 aktuella strängar  36 referenser och 1 tidigare dokumenterad saknad källväg. 41 ändringar sparades och lästes tillbaka från Lokalise. Referenser 16/16; platshållare 120/120; inga pluralnycklar. HA-TMX validerad.

Senaste position: **58 936** av 77 656. Nästa: **58 937**; **18 720 återstår**. Granskningen fortsätter.

### Batch: 58 937–59 056

120 positioner granskades: 103 aktuella strängar  14 referenser och 3 tidigare dokumenterade saknade källvägar. 48 ändringar sparades och lästes tillbaka från Lokalise. Referenser 16/16; platshållare 120/120; inga pluralnycklar. HA-TMX validerad.

Senaste position: **59 056** av 77 656. Nästa: **59 057**; **18 600 återstår**. Granskningen fortsätter.

### Batch: 59 057–59 176

120 positioner granskades; 23 rättelser sparades. 24 referenser verifierades. 20 äldre Anthropic/OpenAI-nycklar mappades till aktuella källvägar och TMX som spårbara uppföljningar; fyra rubriknycklar saknar nuvarande UI-text. Platshållare 120/120; pluralnycklar 0.

Senaste position: **59 176** av 77 656. Nästa: **59 177**; **18 480 återstår**. Granskningen fortsätter.

### Batch: 59 177–59 296

120 positioner granskades: 80 aktuella strängar  37 referenser och 3 uppföljningar. 46 ändringar sparades och lästes tillbaka; referenserna kontrollerades efter skrivning och matchar 37/37. Två SwitchBot-strängar hittades under aktuell källväg. Platshållare 120/120; pluralnycklar 0.

Senaste position: **59 296** av 77 656. Nästa: **59 297**; **18 360 återstår**. Granskningen fortsätter.

### Batch: 59 297–59 416

120 positioner granskades: 59 aktuella strängar  58 referenser och 3 uppföljningar. 18 ändringar i spannet och 2 retroaktiva SQL-måländringar sparades och lästes tillbaka; alla 58 referenser matchar efter skrivning. Platshållare 120/120; pluralnycklar 0.

Senaste position: **59 416** av 77 656. Nästa: **59 417**; **18 240 återstår**. Granskningen fortsätter.

### Batch: 59 417–59 536

120 positioner granskades: 60 aktuella strängar  32 referenser och 28 uppföljningar. 24 ändringar i spannet och 7 retroaktiva Modbus-rättelser  totalt 31 poster  sparades och lästes tillbaka. Alla 32 referenser matchar. Platshållare 120/120; inga pluraler.

Senaste position: **59 536** av 77 656. Nästa: **59 537**; **18 120 återstår**. Granskningen fortsätter.

### Batch: 59 537–59 656

120 positioner granskades: 78 aktuella strängar  21 referenser och 21 historiska uppföljningar. 39 ändringar sparades och lästes tillbaka. Alla 21 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **59 656** av 77 656. Nästa: **59 657**; **18 000 återstår**. Granskningen fortsätter.

### Batch: 59 657–59 776

120 positioner granskades: 79 aktuella strängar  28 referenser och 13 historiska uppföljningar. 41 ändringar sparades och lästes tillbaka. Alla 28 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **59 776** av 77 656. Nästa: **59 777**; **17 880 återstår**. Granskningen fortsätter.

### Batch: 59 777–59 896

120 positioner granskades: 97 aktuella strängar  15 referenser och 8 uppföljningar. 55 ändringar sparades och lästes tillbaka. Alla 15 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **59 896** av 77 656. Nästa: **59 897**; **17 760 återstår**. Granskningen fortsätter.

### Batch: 59 897–60 016

120 positioner granskades: 79 aktuella strängar  37 referenser och 4 uppföljningar. 55 ändringar sparades och lästes tillbaka. Alla 37 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **60 016** av 77 656. Nästa: **60 017**; **17 640 återstår**. Granskningen fortsätter.

### Batch: 60 017–60 136

120 positioner granskades: 89 aktuella strängar  29 referenser och 2 uppföljningar. 25 ändringar sparades och lästes tillbaka. Alla 29 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **60 136** av 77 656. Nästa: **60 137**; **17 520 återstår**. Granskningen fortsätter.

### Batch: 60 137–60 256

120 positioner granskades: 16 aktuella strängar  104 referenser och 0 uppföljningar. 3 ändringar sparades och lästes tillbaka. Alla 104 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **60 256** av 77 656. Nästa: **60 257**; **17 400 återstår**. Granskningen fortsätter.

### Batch: 60 257–60 376

120 positioner granskades: 79 aktuella strängar  40 referenser och 1 uppföljning. 11 ändringar sparades och lästes tillbaka. Alla 40 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **60 376** av 77 656. Nästa: **60 377**; **17 280 återstår**. Granskningen fortsätter.

### Batch: 60 377–60 496

120 positioner granskades: 73 aktuella strängar  35 referenser och 12 uppföljningar. 17 ändringar sparades och lästes tillbaka. Alla 35 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **60 496** av 77 656. Nästa: **60 497**; **17 160 återstår**. Granskningen fortsätter.

### Batch: 60 497–60 616

120 positioner granskades: 60 aktuella strängar  5 referenser och 55 uppföljningar. 18 ändringar sparades och lästes tillbaka. Alla 5 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **60 616** av 77 656. Nästa: **60 617**; **17 040 återstår**. Granskningen fortsätter.

### Batch: 60 617–60 736

120 positioner granskades: 97 aktuella strängar  22 referenser och 1 uppföljning. 19 ändringar sparades och lästes tillbaka. Alla 22 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **60 736** av 77 656. Nästa: **60 737**; **16 920 återstår**. Granskningen fortsätter.

### Batch: 60 737–60 856

120 positioner granskades: 68 aktuella strängar  47 referenser och 5 uppföljningar. 23 ändringar sparades och lästes tillbaka. Alla 47 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **60 856** av 77 656. Nästa: **60 857**; **16 800 återstår**. Granskningen fortsätter.

### Batch: 60 857–60 976

120 positioner granskades: 89 aktuella strängar  29 referenser och 2 uppföljningar. 61 ändringar sparades och lästes tillbaka. Alla 29 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **60 976** av 77 656. Nästa: **60 977**; **16 680 återstår**. Granskningen fortsätter.

### Batch: 60 977–61 096

120 positioner granskades: 84 aktuella strängar  9 referenser och 27 uppföljningar. 28 ändringar sparades och lästes tillbaka. Alla 9 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **61 096** av 77 656. Nästa: **61 097**; **16 560 återstår**. Granskningen fortsätter.

### Batch: 61 097–61 216

120 positioner granskades: 79 aktuella strängar  29 referenser och 12 uppföljningar. 21 ändringar sparades och lästes tillbaka. Alla 29 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **61 216** av 77 656. Nästa: **61 217**; **16 440 återstår**. Granskningen fortsätter.

### Batch: 61 217–61 336

120 positioner granskades: 77 aktuella strängar  39 referenser och 4 uppföljningar. 13 ändringar sparades och lästes tillbaka. Alla 39 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **61 336** av 77 656. Nästa: **61 337**; **16 320 återstår**. Granskningen fortsätter.

### Batch: 61 337–61 456

120 positioner granskades: 46 aktuella strängar  73 referenser och 1 uppföljning. 24 ändringar sparades och lästes tillbaka; dessutom uppdaterades 11 delade Home Connect-mål retroaktivt. Alla 73 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **61 456** av 77 656. Nästa: **61 457**; **16 200 återstår**. Granskningen fortsätter.

### Batch: 61 457–61 576

120 positioner granskades: 7 aktuella strängar, 113 referenser och inga uppföljningar. 9 delade referensmål uppdaterades retroaktivt; de sju direkta strängarna behövde inga ändringar. Alla 113 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **61 576** av 77 656. Nästa: **61 577**; **16 080 återstår**. Granskningen fortsätter.

### Batch: 61 577–61 696

120 positioner granskades: 115 aktuella strängar  5 referenser och 0 uppföljningar. 8 ändringar sparades och lästes tillbaka. Alla 25 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **61 696** av 77 656. Nästa: **61 697**; **15 960 återstår**. Granskningen fortsätter.

### Batch: 61 577–61 696

120 positioner granskades: 115 aktuella strängar, 5 referenser och 0 uppföljningar. 10 ändringar sparades och lästes tillbaka. Alla 5 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **61 696** av 77 656. Nästa: **61 697**; **15 960 återstår**. Granskningen fortsätter.

### Batch: 61 697–61 816

120 positioner granskades: 83 aktuella strängar  37 referenser och 0 uppföljningar. 17 ändringar sparades och lästes tillbaka. Alla 37 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **61 816** av 77 656. Nästa: **61 817**; **15 840 återstår**. Granskningen fortsätter.

### Batch: 61 817–61 936

120 positioner granskades: 87 aktuella strängar, 25 referenser och 8 nycklar utan aktuell källväg. 21 ändringar sparades och lästes tillbaka. Alla 25 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **61 936** av 77 656. Nästa: **61 937**; **15 720 återstår**. Granskningen fortsätter.

### Batch: 61 937–62 056

120 positioner granskades: 83 aktuella strängar  37 referenser och 0 uppföljningar. 19 ändringar sparades och lästes tillbaka. Alla 14 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **62 056** av 77 656. Nästa: **62 057**; **15 600 återstår**. Granskningen fortsätter.

### Batch: 62 057–62 176

120 positioner granskades: 96 aktuella strängar, 20 referenser och 4 nycklar utan aktuell källväg. 8 ändringar sparades och lästes tillbaka. Alla 20 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **62 176** av 77 656. Nästa: **62 177**; **15 480 återstår**. Granskningen fortsätter.

### Batch: 62 177–62 296

120 positioner granskades: 111 aktuella strängar, 5 referenser och 4 nycklar utan aktuell källväg. 27 ändringar sparades och lästes tillbaka. Alla 5 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **62 296** av 77 656. Nästa: **62 297**; **15 360 återstår**. Granskningen fortsätter.

### Batch: 62 297–62 416

120 positioner granskades: 84 aktuella strängar, 27 referenser och 9 nycklar utan aktuell källväg. 22 ändringar sparades och lästes tillbaka, varav 3 delade referensmål uppdaterades retroaktivt. Alla 27 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **62 416** av 77 656. Nästa: **62 417**; **15 240 återstår**. Granskningen fortsätter.

### Batch: 62 417–62 536

120 positioner granskades: 85 aktuella strängar, 23 referenser och 12 nycklar utan aktuell källväg. 14 ändringar sparades och lästes tillbaka. Alla 23 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **62 536** av 77 656. Nästa: **62 537**; **15 120 återstår**. Granskningen fortsätter.

### Batch: 62 537–62 656

120 positioner granskades: 59 aktuella strängar, inga referenser och 61 nycklar utan aktuell källväg. 28 ändringar sparades och lästes tillbaka. Platshållare 120/120; inga pluralnycklar.

Senaste position: **62 656** av 77 656. Nästa: **62 657**; **15 000 återstår**. Granskningen fortsätter.

### Batch: 62 657–62 776

120 positioner granskades: 87 aktuella strängar  1 referens och 32 nycklar utan aktuell källväg. 24 ändringar sparades och lästes tillbaka. Referensen matchar 1/1. Platshållare 120/120; inga pluralnycklar.

Senaste position: **62 776** av 77 656. Nästa: **62 777**; **14 880 återstår**. Granskningen fortsätter.

### Batch: 62 777–62 896

120 positioner granskades: 119 aktuella strängar och 1 äldre nyckel utan källväg. 41 ändringar sparades och lästes tillbaka. Tio riskokarprogram flaggades som osäkra utifrån en öppen upstream-rapport. Platshållare 120/120; inga pluralnycklar.

Senaste position: **62 896** av 77 656. Nästa: **62 897**; **14 760 återstår**. Granskningen fortsätter.

### Batch: 62 897–63 016

120 positioner granskades: 102 aktuella strängar  13 referenser och 5 äldre nycklar utan källväg. 15 ändringar sparades och lästes tillbaka; alla 13 referenser matchar. Två Midea-programnamn och wrapped-key-terminologin flaggades för uppföljning. Platshållare 120/120; inga pluralnycklar.

Senaste position: **63 016** av 77 656. Nästa: **63 017**; **14 640 återstår**. Granskningen fortsätter.

### Batch: 63 017–63 136

120 positioner granskades: 112 aktuella strängar och 8 referenser; ingen källväg saknades. 39 ändringar inom intervallet och 4 delade Sun-referenser i nästa intervall sparades och lästes tillbaka. Alla 12 referenser matchar. Platshållare 124/124; inga pluralnycklar.

Senaste fullständigt granskade position: **63 136** av 77 656. Nästa: **63 137**; **14 520 återstår**. Fyra referensägare är synkroniserade men ska radgranskas i sitt sammanhang. Granskningen fortsätter.

### Batch: 63 137–63 256

120 positioner granskades: 63 aktuella strängar  39 referenser och 18 äldre nycklar utan källväg. 18 ändringar sparades och lästes tillbaka. Alla 39 referenser matchar. Platshållare 120/120; inga pluralnycklar.

Senaste position: **63 256** av 77 656. Nästa: **63 257**; **14 400 återstår**. Granskningen fortsätter.


### Fortsättning 2026-11-28 · batch 76 217–76 336

120 poster granskades mot den pinnade Core-källan (`1d07105b760c73093145526a51758938e87cc658`) och tidigare rapporter; granskningsspår hittades för 120/120. Källan matchade direkt för 104 poster; 16 referenser till 12 unika mål kontrollerades och matchar efter ändring. Fyra Lokalise-översättningar sparades och lästes tillbaka: UniFi `Schemaläge` (obefogad `{policy_name}` borttagen), BenQ:s infraröda entitetsbeskrivning synkroniserad med målet, Vicare-pumpens målvärde förtydligat och Forecas API-kvottext förbättrad. Platshållare kontrollerade; inga pluralformer i intervallet. svlang-skrivregler/interpunktion och svengelska: inga fynd. Hunspell-flaggor granskades manuellt och är namn/kod/platshållare. TM-manifestet omfattar 120 ägare och 8 extra referensmål; 5 tidigare TM-värden ersattes. TMX validerad: 41 007 poster.

Senaste granskade position: **76 336**. Nästa: **76 337**; **1 320 återstår** enligt aktuell Core-inventering. Foreca-värdet `icing` från föregående batch är fortfarande en öppen uppföljning eftersom API:t inte definierar den exakta undergruppen. Granskningen fortsätter.


### Fortsättning 2026-11-28 · batch 76 337–76 456

120 poster radgranskades mot Core-källrevision `1d07105b760c73093145526a51758938e87cc658` och tidigare rapporter. 100 matchade källtext direkt och 20 var referenser till 16 unika mål; alla referenser matchar efter kontroll. Tidigare rapportspår fanns för 5/120 poster; samtliga övriga kontrollerades som nya källposter. 41 ändringar sparades och lästes tillbaka i Lokalise, varav 19 kompletterar tidigare tomma strängar. Noll tomma översättningar, platshållarfel eller pluralnycklar återstår i intervallet. Korrigeringarna omfattar Shellys ”Unexpected identifier”, Stookwijzers färgkoder, Forecas nederbördssensorer, Teslemetry, tre LiteLLM-referenser, sex Bosch-knappnamn, luftkvalitetsklassen Poor, zonernas närvarodetektering, ElectraSmart och Electrolux-tokenfält.

`svlang skrivregler --enable-interpunktion` och `svlang svengelska`: inga fynd. Hunspell-träffar granskades manuellt och gäller platshållare, produktnamn eller tekniska/kodade värden. TM-manifest: 135 ägar- och referensposter; en äldre Shelly-översättning ersattes. TMX verifierad: **41 122 poster**, och manifestets alla 135 EN/SV-par stämmer mot filen.

Senaste granskade position: **76 456**. Nästa: **76 457**; **1 200 återstår** enligt aktuell Core-inventering. Den tidigare uppföljningen av Forecas `icing`-term kvarstår. Granskningen fortsätter.


### Fortsättning 2026-11-28 · batch 76 457–76 576

120 poster radgranskades mot Core-källrevision `1d07105b760c73093145526a51758938e87cc658`: 54 direkta källmatchningar och 66 referensägare mot 64 unika mål. Alla 66 referenser matchar; inga tomma strängar, platshållarmissar eller pluralnycklar återstår. Tidigare rapportspår hittades inte för detta nya intervall.

52 strängar i intervallet ändrades och verifierades i Lokalise, inklusive komplettering av samtliga 18 ursprungligen tomma strängar. 14 kanoniska Electrolux-ugnsprogram uppdaterades; deras alias i övre ugnen följde referensändringen och kontrollerades genom API-läsning. Två redan granskade Electrolux-strängar uppdaterades retroaktivt för att bevara officiella produktnamnet Electrolux Group for Developers. Av totalt 82 verifierade poster skrevs 58 direkt och 24 alias matchade efter måländring.

`svlang skrivregler --enable-interpunktion` och `svlang svengelska`: inga fynd. Hunspell-sv flaggade endast produktnamn, platshållare och kod-/API-termer. TM-manifestet innehåller 198 ägar-/målposter; två tidigare TM-värden uppdaterades. TMX validerad: **41 316 poster**, inklusive 231 legacy-nycklar; alla 198 manifestpar matchar filen.

Källavvikelse dokumenterad och lokaliseringsmålet korrigerat: `CHIPS_AIRFRY` mappas till `chips`, men engelska `strings.json`-texten är `Hamburgers`. Svenska följer nu funktionen **Pommes frites**, belagd med Electrolux svensk AirFry-manual; den engelska källtexten behöver separat upstream-rättning. Foreca `icing` saknar fortfarande API-definition av undergruppen.

Senaste granskade position: **76 576**. Nästa: **76 577**; **1 080 återstår** i aktuell inventering. Granskningen fortsätter.

### Fortsättning 2026-11-28 · batch 76 577–76 696

Samtliga 120 poster radgranskades mot Core-revision `1d07105b760c73093145526a51758938e87cc658`: 97 direkta källmatchningar och 23 referenser till 23 mål. Inga tidigare rapportspår hittades för intervallets nycklar. 33 direkta översättningar sparades och lästes tillbaka via Lokalise API; en Turbo Grill-ägare följde sin källreferens automatiskt efter måländringen. Nio tomma översättningar kompletterades. Tio kanoniska ugnsmål uppdaterades och tio övre ugnsalias verifierades. Alla referenser matchar upplöst svensk måltext, platshållare 120/120 och pluralnycklar 0.

Hunspell-sv:s båda ordböcker accepterar texterna efter att Electrolux-programnamn, `sous` i `sous vide` och `XL` lagts till med källstöd; regressioner 19/19. `svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar. `swedish-foss-terminology` fick tio spårbara Electrolux-poster; exporten validerar 105 807 termer.

HA-TM-manifest: 153 unika poster; två tidigare felaktiga `Turbogrillning`-poster ersattes av `Turbo Grill`. Kanonisk TMX validerad: **41 469 TU**, samtliga 153 manifestpar matchar.

Kvarstår: tvättprogrammen `Heavy`/`Heavy/Jeans` kräver modellmanual; Forecas `icing` är fortsatt brett översatt eftersom API:t inte definierar undergruppen. `CHIPS_AIRFRY`-källavvikelsen är dokumenterad och målet korrigerat retroaktivt. Senaste granskade position **76 696**; nästa **76 697**; **960 återstår**. Se `2026-11-28-reviewed-core-76577-76696.md` och JSON-underlagen.



120 positioner (6398–6517): 52 direkta källmatchningar, 18 live-referenser och 50 historiska källvägar. Tretton KNX options-nycklar mappades till aktiva config-ägare; 37 nycklar behålls som historisk uppföljning. 18 översättningar sparades och API-återlästes. En tidigare granskad KNX tunneltyp återverifierades och TMX-registrerades utan textändring. Referenser 18/18, platshållare 120/120, tomma mål 0, pluraler 0. `svlang` gav inga skrivregel- eller anglicismträffar. TMX validerar med **48 069 poster**. Nästa position: **6518**. Core-granskningen är inte klar. Se `2026-11-29-reviewed-core-gap-0048-position-06398-06517.md` och JSON-underlagen.
