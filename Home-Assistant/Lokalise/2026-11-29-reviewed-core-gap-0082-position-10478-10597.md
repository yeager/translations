# Home Assistant Core, gap backfill: position 10478–10597

## Omfattning

120 rader hämtades live från Lokalise och granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Samtliga har tidigare rapporttäckning; aktuell key order har jämförts mot rapporternas fullständiga nycklar. 99 rader matchar direkt källtext, 16 är referenser vars 16 riktade ägare liveverifierades, och fem gamla källpaths mappades till dagens generella entitetsnamn eller nya config-flöden. Ingen nyckel i intervallet lämnades utan utfall.

## Sparade rättningar

Tre rättningar PUT-sparades och återlästes från Lokalise.

| Fullständig nyckel | Före | Sparad text | Motivering |
|---|---|---|---|
| `component::flume::entity::sensor::current_interval::name` | Nuvarande | **Aktuellt flöde** | Sensorvärdet är aktuellt volymflöde, inte en allmän status som betyder ”nuvarande”. |
| `component::flume::entity::sensor::month_to_date::name` | Nuvarande månad | **Denna månad** | Idiomatisk svensk tidsangivelse för den pågående månadens ackumulerade värde. |
| `component::loqed::config::step::user::description` | Logga in på LOQED:s [personal access tokens portal]({config_url}) och: 
* Skapa en API-nyckel genom att klicka på "Create"
* Kopiera den skapade åtkomsttoken. | **Logga in på LOQED:s [portal för personliga åtkomsttoken]({config_url}) och gör följande:
* Skapa en API-nyckel genom att klicka på ‘Create’.
* Kopiera den skapade åtkomsttokenen.** | Översätter portalbeskrivningen och instruktionerna; behåller knappen Create som exakt gränssnittstext och bevarar länken/platshållaren. |

## Källvägar som flyttats eller utgått

- HERE `distance` och `duration` saknar nu egna `translation_key`-värden. Integrationen använder sensorernas generella device-class-namn (`Distance`/`Duration`); de två ägarna hämtades live. Den äldre kontextöversättningen `Restid` finns kvar i Lokalise som historik.
- LOQED:s fria fält för låsnamn är ersatt av ett val av lås (`Select your lock` → `Välj ditt lås`).
- NINA:s tidigare filterfält flyttades till alternativens `sections.filters`. Lokalise-ägaren där matchar live den tidigare svenska etiketten `Blockeringslista för rubriker`.

## Validering

- Platshållare 120/120, tomma svenska mål 0, pluralnycklar 0.
- 16/16 referenser matchar liveägarnas engelska och svenska texter.
- `svlang skrivregler` och `svlang svengelska`: inga fynd på granskat material.
- Hunspell-sv: regressionstester 20/20; `Pull-begäran` och `Pull-begäranden` ingår. Kvarvarande flaggningar är den exakta externa knapptexten `Create` och produktnamnsledet `Power` i `Intelligent Power Management`.
- TMX XML-validerad med unika nycklar och engelska/svenska segment; alla 120 mål jämfördes med aktuell Lokalise-text. Ingen ny verktygsrelease gjordes.

## Uppföljning

Tidigare status och rapportnamn för batch 83 och 84 var förskjutna 120 positioner trots att deras manifestnycklar var rätt. Jag korrigerar nu deras intervall i statusindexet och filnamnen så att granskningen är kronologiskt och nyckelmässigt spårbar. Nästa ej granskade position efter denna backfill är 10598.
