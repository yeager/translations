# OpenProject — `release/resource_management/config/locales/en.yml`

Kontrollerad 2026-12-19 via Crowdin API. Projekt 36223, komponent 20909, gren `release`; projekt och komponent aktiva och olåsta (`workflowId: null`). Senaste stabila OpenProject-release som kontrollerades är **18.0.2**, publicerad 9 december 2026. [Versionsinformation](https://www.openproject.org/docs/release-notes/18-0-2/).

## Resultat

- Före: 2/3 synliga strängar och 21/27 ord översatta; 218 befintliga översättningsrader i full export.
- Efter: 3/3 synliga strängar och 27/27 ord; en ny översättning, noll befintliga översättningar rättade.
- Ny sträng: `No working time in this period` → `Ingen arbetstid under den här perioden`.
- QA före inskickning: inga Crowdin-anmärkningar. Efteråt: 3/3 QA-kontroller godkända.
- API: uppladdad översättning återlästes exakt via översättnings-ID och i komponentens översättningslista; alla 218 befintliga rader bevarades exakt. Ingen helfil laddades ned efter uppladdningen.

## Filhämtning och källkontext

Crowdins källfilshämtning svarade HTTP 403. Den fullständiga svenska komponentexporten hämtades en gång via Crowdin API (`exportApprovedOnly: false`, `skipUntranslatedStrings: false`), 18 376 byte. Den engelska källfilen hämtades en gång från officiella taggen `v18.0.2`, 16 494 byte. Crowdin-komponenten är på den aktiva grenen `release`; dess aktuella käll-API innehåller 234 rader, varav tre synliga. Källnyckeln `resource_management.user_timeline.no_working_time` finns i den aktiva Crowdin-grenen men saknas i den hämtade taggens fil. Grannnycklarna för användartidslinjen och befintlig svensk text bekräftar betydelsen. Skillnaden är dokumenterad; den aktiva och entydiga Crowdin-strängen översattes.

`arbetstid` stöds av svensk FOSS-TM: KDE har bland annat *Only during working time* → *Bara under arbetstid* och GNOME *Balance working time and break time* → *Balansera arbetstid och rast*. Dessa var termreferenser, inte automatiskt godtagna matchningar. Kontextuell TBX-term: `working time` → `arbetstid`.

## Validering

- YAML: full engelsk källfil och full granskad svensk export kunde parsas; nyckelvärdet i exporten matchar den inskickade översättningen.
- `msgfmt --check --check-format`: delta-PO och full synlig PO-projektion godkända.
- `l10n-lint` utan `--gtk`: 0 fel och 0 varningar för ändringen och full synlig projektion.
- Hunspell-sv (`hunspell -d sv_SE`): inga okända ord i full synlig projektion.
- `svlang`: naturlighet 10/10; inga skrivregelfel eller anglicismer.
- TBX XML och termkontroll: godkända.
- Egna jämförelser av platshållare, pluralformer, markup, URL:er och radbrytningar: 3/3 synliga strängar godkända.
- Inga ändrade befintliga svenska strängar; därför ingen övrig korrigeringsmängd.

## Projektstatus

Aktiva ofärdiga komponenter minskade från 34 (1 164 saknade strängar) till 33 (1 163 saknade). Projektets fras- och ordtotaler finns i `../live-status.json` och `../project-after-status.json`. Nya aktiva kandidatfiler hämtas från färsk API-status före nästa komponent.

Arkivmaterial: originalfiler, granskad fullfil, delta, API-snapshots och kvitton ligger i denna katalog. Token och tidsbegränsade nedladdningslänkar ingår inte.
