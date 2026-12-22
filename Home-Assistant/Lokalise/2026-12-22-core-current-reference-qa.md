# Home Assistant Core – aktuell Lokalise- och referensgranskning

- Datum: 2026-12-22
- Källrevision: `454105a479c32624746b2b963a4a0a572799637b`
- Lokalise-projekt: HA Core (`130246255a974bd3b5e8a1.51616605`)
- Källinventering: Home Assistants egen `generate_upload_data`-laddare

## Fullständig jämförelse

Jämförelsen omfattar 71 250 källsträngar och 81 178 aktiva Lokalise-nycklar. Den hittade 0 tomma svenska mål, 203 källnycklar som saknas i Lokalise, 3 skillnader i engelsk källtext och 10 111 aktiva Lokalise-nycklar som inte finns i aktuell Core-källa. De saknade källnycklarna lämnades orörda enligt instruktionen att hoppa över sådana nycklar. Ingen åtgärd gjordes på extra Lokalise-nycklar utan källkontext.

Källladdaren identifierade 20 402 strängar vars engelska värde bygger på en annan nyckel. De ska behålla nyckelreferenser där Lokalise har motsvarande ägarnyckel.

## Lokalise-ändring

`component::telegram_bot::services::edit_message::fields::title::description` använder en engelsk referens till `component::telegram_bot::services::send_message::fields::title::description`, men den svenska översättningen var fristående text. Den svenska översättningen länkas nu till ägarnyckeln:

- Rå svensk Lokalise-referens: `[%key_id:349219511%]`
- Upplöst svensk text från Lokalise: `Valfri titel för aviseringen. Sätts samman som ”%title\\n%message”.`
- Verifierat efter API-skrivning med både `disable_references=1` och `disable_references=0`; målstatus `is_unverified=false`, `is_fuzzy=false`.

Ägartexten använder den escapade sekvensen `\\n` som i aktuell HA-källa. Den upplösta översättningen bevarar `%title`, `%message` och escapingen.

## De tre skillnaderna i engelsk källa

- Honeywell Lyric: aktuell källa innehåller escapad `\\n1.` mellan de två sista stegen; Lokalise engelska och befintlig svenska har radbrytning där.
- Telegram Bot `send_message`: aktuell källa innehåller den bokstavliga escapade sekvensen `\\n`; Lokalise engelska hade radbrytning. Den svenska ägartexten har korrigerats för att följa aktuell källa och barnnyckeln använder nu referensen.
- Telegram Bot `edit_message`: rå källtext är en referens till `send_message`. Denna referens är nu bevarad på både engelska och svenska i Lokalise; upplöst svensk måltext är verifierad mot ägaren.

Ingen annan textändring gjordes för Lyric; granskningen identifierade en skillnad i escape-/radbrytningsrepresentation, inte saknad svensk text.

## Granskningsverktyg

- `l10n-lint` på den upplösta svenska Telegram-ägartexten jämförd med aktuell Core-källtext: 0 fel, 0 varningar.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: inga träffar i den svenska måltexten.
- `hunspell-sv` (`sv_SE_expanded`): kontrollerat; kvarvarande träffar är platshållardelarna `title` och `message`.
- `swedish-tm` och `swedish-foss-terminology`: granskade för titlar, aviseringar och formulering av sammansättning. Kontexten stöder ”aviseringens titel” och ”sätts samman”; platshållare och escape-sekvens följer källan.

Fullt maskinellt jämförelseunderlag sparades lokalt som `.ha_lokalise_missing_audit_20261222_current.json`.
