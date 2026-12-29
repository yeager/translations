# Svensk Weblate – överlämning

Status för aktiva komponenter bygger på API-uttaget i status-live-484.json. Senare enskilda rättningar har återlästs separat. Antal strängar visar Weblates status och garanterar inte språklig kvalitet. Kontrollerna omfattade hela tillgängliga underlag där verktygen stödjer formatet. Den manuella granskningen har främst riktats mot riskfall och identifierade avvikelser.

22 aktiva komponenter, 50032 av 50038 strängar översatta, 0 fuzzy och 1191 kontrollvarningar vid uttaget. Varningarna omfattar även oförändrade facktermer och pluralformer. Sex OmniGet-källvärden var tomma och lämnades tomma efter källkontroll.

## Svenska saknas

Skapande nekades med HTTP 403 vid tidigare försök. Senaste läskontrollen gav 404. Be ansvarig aktivera svenska eller ge behörighet. Kontrollera aktuella källor innan import. Filerna är lokala arbetsunderlag med varierande manuell granskningsgrad. För kataloger behöver även ändringarna i respektive uppföljning beaktas.

| Komponent | Orsak vid kontroll | Lokalt underlag |
|---|---|---|
| helixscreen/helixscreen | Språket kan inte skapas med nuvarande behörighet. | `helixscreen-reviewed-500.po` |
| darktable/darktable-ui | Kontakta komponentansvarig. Språkfiltret tillåter endast franska. | `darktable-user-491/darktable-sv-merged.po` |
| abstract-play/gameslib-results | Komponenten var låst vid kontrollen. | `abstract-language-475/gameslib-results.jsonl` |
| libreget/frontend | Komponenten kräver kontakt med ansvarig. | `libreget-followup-490/libreget-sv.json` |
| yumaplayer/yumaplayer | Komponenten var låst vid kontrollen. | `yumaplayer-language-476/yumaplayer-sv.xml` |
| openhangar/openhangar | Komponenten kräver kontakt med ansvarig. | `openhangar-followup-488/openhangar-sv.po` |
| meadowboard/web | Komponenten var låst vid kontrollen. | `meadow-language-479/meadowboard-sv.json` |
| rotorflight/rotorflight-configurator | Komponenten var låst vid kontrollen. | `rotorflight-ui-483/rotorflight-sv.json` |
| pokemon-studio/pokemon-studio | Komponenten var låst vid kontrollen. | `pokemon-language-477/pokemon-studio-sv.po` |

## Import efter aktivering

Hämta aktuell fil från Weblate och matcha källtext, kontext och pluralform. Bevara platshållare och tekniska kontrollvärden. Granska arbetskopians ändringar före import. Importera sekventiellt, respektera Retry-After vid HTTP 429 och återläs resultatet. För darktable är den sammanslagna filen baserad på användarens tidigare granskade fil. Den är inte importerad.

Gameplane är undantaget på användarens begäran.
