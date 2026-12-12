# Ampache — nya svenska källsträngar (2026-12-12)

Ampache 8.5.0 släpptes 2026-12-01, inom den begärda 24-månadersperioden ([release notes](https://github.com/ampache/ampache/releases)). Jämförelse mot den tidigare sparade API-snapshoten från 2026-12-10 hittade tre nya käll-ID:n i `messagespot` (resursen ökade från 2 708 till 2 711 strängar).

De tre tomma svenska målen översattes via Transifex-API:t, lästes tillbaka exakt och lades till i `yeager/swedish-tm` som TMX-poster. `svlang` rapporterade inga anglicismer eller skrivregelfel. Hunspell flaggade endast kommandoradsflaggar och kodidentifikator.

Transifex-teamet ger `yeager` rollen `translator` för `sv_SE`, så API:t avvisar ändringar av granskningsflaggor. Alla tre live-måltexter är därför verifierade och sparade men står kvar som ogranskade i Transifex tills en behörig reviewer granskar dem.

Tidigare Ampache-granskning och radregister finns under [`2026-12-10/ampache`](../2026-12-10/ampache/README.md). De redan granskade 2 708 raderna har inte bearbetats igen.
