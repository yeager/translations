# Verifierad korrigering: automatisk uppspelning

Datum: 2026-12-23  
Projekt: Music Assistant Server  
Källkod: `music-assistant/server` `dev` vid `ec4d3c62ea5202e68f44e3334565782f38c22cd1`  
Lokalise-projekt: `264744796a2c5fd1b48fb5.28236063`

## Ändring

Nyckeln `core.player_queues.config_entries.autoplay_mode.description` innehöll två huvudsatser utan skiljetecken och hade fel genus i `Autouppspelning är alltid aktivt`. Förslaget behåller MA:s etablerade term `autouppspelning`, sätter punkt mellan satserna och ändrar adjektivet till `aktiv`.

Före:

> Autouppspelning ser till att musiken fortsätter: när kön tar slut lägger Music Assistant automatiskt till fler låtar så att uppspelningen aldrig avbryts. Här kan du välja vilka låtar som ska läggas till du kan även aktivera eller inaktivera autouppspelning via spelarkontrollerna.
>
> OBS! Autouppspelning är alltid aktivt när du spelar en dynamisk spellista.

Efter, sparad och API-readback-verifierad:

> Autouppspelning ser till att musiken fortsätter: när kön tar slut lägger Music Assistant automatiskt till fler låtar så att uppspelningen aldrig avbryts. Välj här vilka låtar som ska läggas till. Aktivera eller inaktivera autouppspelning via spelarkontrollerna.
>
> OBS! Autouppspelning är alltid aktiv när du spelar en dynamisk spellista.

## Verifiering

- Förkontroll av key ID `881545894`, translation ID `8961204563`, engelsk källtext och förväntat tidigare svenskt värde.
- Platshållare: inga i källan eller målet.
- API PUT följt av GET-readback; värdet matchade exakt.
- l10n-lint på samtliga 3 438 serversträngar: 0 fel, 45 varningar både före och efter. Ändringen minskade inte bort någon varning; befintliga varningar granskades separat.
- svlang: inga skrivregelfel, 10/10 naturlighet, inga anglicismer i den korrigerade texten.
- Hunspell-SV flaggar sammansättningen `autouppspelning`, som redan används konsekvent i MA:s relaterade UI-strängar; detta bedömdes som ett verktygslexikon-gap, inte som grund för en isolerad terminologiväxling.
- MA:s kanoniska TMX innehåller ingen exakt match för denna nyckels källtext. FOSS-termordlistans svaga förslag `Automatisk uppspelning` vägdes mot MA:s etablerade projekterminologi; den här enskilda grammatikkorrigeringen behåller befintlig term.
