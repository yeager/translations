# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-01. Core-granskningen pågår och är inte färdig. Senaste upstream `dev`: `f640abd4fedef6e75a0e3f86777f3cbaa909cc65`.

## Senaste ändringar

- **Batch 0334, aktuell källnyckelsavstämning:** 203 råa nyckelnamnsavvikelser klassificerades mot källrevision `f640abd4fedef6e75a0e3f86777f3cbaa909cc65` och Lokalise live. 198 mål finns under felaktiga nyckelnamn men har källmatchande, sparad svensk text; 4 täcks av befintliga ägar-/pluralnycklar; endast LaMetric `Win 2` saknar nyckel. Alla 198 och tre ägare återlästes; två ändrade värden synkades till TM. En lokal `Vinst 2`-post finns i TM med status `locally-proposed-unsaved`. TMX validerar med 64 695 enheter. Nyckelnamn och saknad post kräver `Manage keys` (API gav 403). [Avstämningsrapport](Lokalise/2026-12-01-current-core-key-name-reconciliation/report.md).

- **Helinventering 2026-12-01:** 68 753 aktuella källsträngar jämfördes med 77 997 Lokalise-nycklar. De sju nyupptäckta tomma målen fylldes i batch 0333 och verifierades; den aktuella källmängden har nu 0 tomma mål. Av 203 råa nyckelnamnsavvikelser finns 198 svenska mål under felaktiga nyckelnamn, fyra källblad täcks av befintliga ägare/pluraler och endast LaMetric `Win 2` saknar nyckel. Se [avstämningsrapporten](Lokalise/2026-12-01-current-core-key-name-reconciliation/report.md) och [inventeringen](Lokalise/2026-12-01-reviewed-core-gap-0333-current-empty-targets/current-full-core-inventory.json). Tre käll-/målskillnader är endast radbrytnings-/escapeformat och dokumenteras i inventeringen.

- **Batch 0333, tomma mål:** sju nya AnyList- och Victron GX-poster sparades och återlästes. 7/7 är verifierade; 0 platshållarfel. [Radrapport](Lokalise/2026-12-01-reviewed-core-gap-0333-current-empty-targets/report.md). HA-minnet innehåller 64 661 enheter.

- **Batch 0332, Core-positioner 77 867–77 969:** 103/103 källor matchar `origin/dev` 8c163ad; 22 referenser kontrollerades. En rad var tidigare granskad (77 867) och återkontrollerades utan dubbelarbete. 72 ändrade poster sparades, verifierades och återlästes; omfattar 69 poster i intervallet och 3 retroaktiva Input-referenser. 0 plural- eller platshållarfel; alla mål är verifierade. [Radrapport](Lokalise/2026-12-01-reviewed-core-gap-0332-position-77867-77969/report.md). HA-minnet innehåller nu 64 654 enheter; TMX parsevalidering passerade. Osäker term `Wheelplan` är dokumenterad för specialistkontroll.

- **Batch 0331, Core-positioner 77 747–77 866:** 120/120 källor matchar `origin/dev` 8c163ad; 34 referenser verifierades mot 33 liveägare. Fem tidigare fullständigt granskade rader kontrollerades utan dubbelarbete. 39 mål i intervallet ändrades och 8 ägare korrigerades retroaktivt; 47/47 återlästes. 0 plural- eller platshållarfel. [Radrapport](Lokalise/2026-12-01-reviewed-core-gap-0331-position-77747-77866/report.md). HA-minnet innehåller nu 64 585 TMX-enheter och validerar efter att valideraren kompletterats med tidigare statusalias.
- **Nya Lokalise-nycklar 77 970–77 990:** 21 nya tomma svenska mål översattes och sparades via API. Alla 21 återlästes; nu finns 0 tomma och 0 `is_unverified=true`. 20 strängar matchar aktuell Core-källa direkt och en titelreferens matchar sin liveägare. [Radrapport och evidens](Lokalise/2026-12-01-reviewed-core-new-tail-77970-77990/report.md).
- **HA-TMX:** 21 enheter lades till direkt i roten av `yeager/swedish-tm`. Nu 64 545 TUs; XML, segment, TUID-unikhet och provenance validerar. Ingen release gjordes; dagens `swedish-tm`-releasegräns var redan använd.
- **Batch 0326, position 39 638–39 757:** separat återgranskning av befintliga poster mot snapshots, inte nästa obrutna köintervall. Fyra mål inom intervallet ändrades och ett äldre aktivt MQTT-alias rättades. Se [rapporten](Lokalise/2026-12-01-reviewed-core-gap-0326-position-39638-39757/report.md).

## Täckning och nästa steg

Den senaste fullständiga Lokalise API-inventeringen innehåller 77 997 nycklar. Äldre rapporter använder flera snapshotindex och innehåller överlappande återgranskningar, så ett enda positionstal är inte ett tillförlitligt mått på kvarvarande strängar. Nästa steg är att fortsätta med obrutna nytillkomna Lokalise-rader efter **77 997**; historiska nyckelvägar granskas inte om utan dokumenterad käll- eller måltextdrift. För full Lokalise-täckning återstår att rätta 198 felaktiga nyckelnamn och skapa LaMetric `Win 2`, vilket kräver `Manage keys`.

## Kvarstående uppföljningar

- **Återkontrollerat mot Core `f640abd4fedef6e75a0e3f86777f3cbaa909cc65`:** de sex historiska nyckelvägarna från batch 0326 har fortfarande ingen motsvarande aktiv text eller runtime-referens i `ezviz/strings.json`, `template/strings.json` eller `mqtt/strings.json`. De är historiska Lokalise-rader och räknas inte som aktuella Core-strängar förrän nyckel-/arkivhistorik styrker det.
- **Återkontrollerat mot samma revision:** MQTT-klimatets `preset_mode_state_topic` och `preset_mode_value_template` refererar fortfarande till fläktinställningarnas beskrivningar (`homeassistant/components/mqtt/strings.json`, raderna 530–531). Detta är en upstream-källbugg, inte en översättningsändring; behålls som rapporterad uppföljning.
- Lokalises `is_reviewed`-flagga kunde inte sättas för 324 granskade HA-poster: PUT gav 403 och GET bekräftade oförändrad text och `is_reviewed=false`. Kräver Reviewer/review permission.

Fullständig Core-täckning är **inte klar**: ett LaMetric-mål saknar nyckel och 198 sparade mål sitter under felaktiga nyckelnamn. Kvarstående åtgärder kräver `Manage keys`; den obrutna livegranskningen fortsätter efter senaste positionen. Statusen skiljer nyöversatta strängar från återgranskade historiska intervall och anger inget ogrundat totalantal kvar.
