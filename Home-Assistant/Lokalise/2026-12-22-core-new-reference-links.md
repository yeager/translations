# Home Assistant Core – referenser till nya källnycklar

- Datum: 2026-12-22
- Källrevision: `454105a479c32624746b2b963a4a0a572799637b`
- Lokalise-projekt: HA Core (`130246255a974bd3b5e8a1.51616605`)

## Granskning och ändring

Jämförelse med Lokalise-referensgranskningen från 2026-12-15 hittade 982 exakta källreferenser som tillkommit sedan dess; 175 äldre referenser har tagits bort i aktuell källa. Av de 982 finns 965 barn-/ägarnyckelpar i Lokalise med svenska mål:

- 803 var redan länkade korrekt.
- 162 hade fristående svensk text som visades identiskt med ägarnyckelns svenska mål. Dessa har länkats i Lokalise till respektive ägare utan att ändra synlig text.
- 17 saknade barn eller ägare i Lokalise och lämnades orörda enligt instruktionen att hoppa över saknade nycklar.

Före varje skrivning verifierades aktuell källreferens, nyckelidentiteter, icke-plural status, svenska mål och lika upplöst text. Källgrafen saknade cykler för samtliga 162 kandidater. Efteråt hämtades varje svensk översättning separat från Lokalise: 162/162 råvärden pekar på korrekt ägar-ID, upplöst text matchar ägaren och `is_unverified=false`, `is_fuzzy=false`.

## Verktygskontroller

De 162 upplösta käll-/målparen granskades med:

- `l10n-lint`: 162 poster, 0 fel och 0 varningar.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: inga träffar.
- `hunspell-sv` (`sv_SE_expanded`): kontrollerat. Kvarvarande träffar är HA-kodidentifierare och enumvärden (till exempel `turn_on`, `closed`, `code`), facktermer samt egennamn på bönetider; de är inte svenska löptextfel.
- `swedish-tm` och `swedish-foss-terminology`: granskade för relevanta HA-termer och svensk måltext. Befintliga verifierade ägaröversättningar behölls; referenslänkningen ändrar inte den synliga formuleringen.

## Lokal rapportdata

- Kandidater: `/tmp/ha-new-ref-link-candidates-20261222.json`
- Individuella Lokalise-readbacks: `/tmp/ha-new-ref-individual-readback-20261222.json`
- Full jämförelse: `.ha_lokalise_missing_audit_20261222_current.json`
