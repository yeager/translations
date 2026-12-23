# Music Assistant – live QA och verifierade ändringar

Datum: 2026-12-23. Källcheckouts: frontend `1523fd9`, mobile `999195c`, server `95fe104`.

## Lokalise- och lintöversikt

Live-snapshoten innehöll frontend 3 436, mobile 774, server 3 438 och desktop 182 poster. Inga poster var tomma, fuzzy eller unverified i den kontrollen. Full l10n-lint kördes på respektive Lokalise-katalog: frontend 3 436 poster, 0 fel/12 varningar; mobile 774, 0/8; server 3 438, 0/46 före rättningen; desktop 182, 0/0.

## Verifierade ändringar

- Nycklar `sort::track_artist_name` och `sort::track_artist_name_desc`.
- Före: `Spårartist` och `Spårartist (fallande)`.
- Efter: `Låtartist` och `Låtartist (fallande)`.
- Music Assistant frontend `src/translations/sv_SE.json` vid revision `1523fd9` anger exakt dessa svenska värden; de beskriver artistnamn som sorteringsfält för låtar, inte en spårare.
- Lokalise key IDs `908628925` och `908628926`, translation IDs `9361254330` och `9361254367`. API preflight kontrollerade källa, mål och ID innan PUT; GET-readback matchade båda exakt.
- Efter ändringen: frontend l10n-lint 3 436 poster, 0 fel/12 varningar; svlang skrivregler och konsistens passerar. Hunspell-sv flaggar `Låtartist`, men detta är en falsk positiv verifierad mot MA:s kanoniska svenska katalog.

## Genre Library Administration: verifierad ändring

- Nyckel `settings::genre_statistics`; engelsk källa `Genre Library Administration`.
- Före: `Administration av genrebiblioteket`. Efter: `Hantera genrer i biblioteket`.
- Källkodsvy `GenreManagement.vue` använder strängen som rubrik ovanför en tabell för att hantera genrer. Den nya svenska rubriken beskriver funktionen direkt.
- Lokalise key ID `805610012`, translation ID `7780634928`; preflight bekräftade källa och tidigare mål, och API GET-readback efter PUT matchade exakt.
- Efter ändringen: frontend l10n-lint 3 436 poster, 0 fel/12 varningar; svlang skrivregler, svengelska och consistency passerar; hunspell-sv flaggade inte texten. Swedish TM och FOSS-terminologin kontrollerades; ingen osäker termöversättning användes.

## Hue Entertainment: verifierad ändring

- Nyckel: `provider.hue_entertainment.config_entries.brightness.description`
- Engelsk källa: `Overall light brightness (0-100).`
- Före: `Total ljusstyrka (0-100).`
- Efter: `Övergripande ljusstyrka (0–100).`
- Motiv: svenskt tankstreck i talintervall; terminologin följer den verifierade MA TM-posten för samma källa under LIFX Entertainment.
- Källkod: `music_assistant/providers/hue_entertainment/strings.json` vid serverrevision `95fe104`.
- Lokalise key ID `872966603`, translation ID `8833909677`.
- API preflight bekräftade nyckel, engelsk källtext, språk-ID och tidigare svenska text. PUT följdes av GET-readback som exakt matchade den nya texten.
- Efter ändringen: server l10n-lint 3 438 poster, 0 fel/45 varningar. svlang skrivregler: inga fel; svlang consistency: konsekvent; hunspell-sv utökad: inga flaggor på den ändrade texten.
- Swedish TM matchar källsträngen med `Övergripande ljusstyrka (0–100).` för LIFX Entertainment. Swedish FOSS Terminology stöder `ljusstyrka` som term; ingen separat terminologisk ersättning gjordes.

Övriga lintvarningar i katalogerna bedömdes som kontextberoende skiljetecken, formattering, lokala talformat eller produkt-/protokollnamn och ändrades inte automatiskt.

## Uppföljande granskning av uppspelning och DSP

Kontrollerade även aktuella MA-värden mot serverns engelska strängar och inställningskontext: automatisk uppspelning är begränsad till när Power control inte är `None` (svenska alternativet är `Inget`); ICY-beskrivningen täcker strömmar, radio och livekällor; dynamisk volymnormalisering beskriver reservnivå och gemensam albumjustering; AirPlay-rådet hänvisar till högtalaråtkomst i Apple Hem. Ingen sakskillnad hittades som motiverar en ny Lokalise-ändring. Dessa rader lämnades orörda.

## Live-kontroll av crossfade-inställningen

En ny Lokalise API-readback av `common.config_entries.crossfade_different_sample_rates.description` visade att den redan matchar MA:s aktuella `sv_SE.json`, inklusive exemplet `44,1 kHz till 48 kHz`. Den äldre fullständiga exporten som användes i den föregående QA-körningen hade en kortare text och gav därför en inaktuell bild. Ingen Lokalise-skrivning gjordes. Den aktuella texten kontrollerades separat med l10n-lint (1 post, 0 fel/0 varningar), svlang skrivregler, svengelska och consistency; hunspell-sv flaggade inga ord. Källan bekräftar att inställningen gäller övertoning när samplingsfrekvenser skiljer sig.

## Färsk fullständig frontend- och serverexport

Lokalise API-export jämfördes igen med MA:s aktuella engelska källfiler: frontend 3 436/3 436 nycklar, server 3 438/3 438; 0 saknade nycklar, 0 extra nycklar och 0 engelsk källtextavvikelse. Full aktuell l10n-lint: frontend 3 436 poster, 0 fel/12 varningar; server 3 438 poster, 0 fel/45 varningar. svlang skrivregler och consistency passerade för båda katalogerna. Frontend gav inga svengelska-flaggor; serverns tre flaggor är artistnamnet Buster, MA/HA-typnamnet AI Task och produktnamnet Community Catalog. Hunspell-sv gav tekniska namn, protokoll och sammansättningar att bedöma i kontext; inga ändringar gjordes automatiskt utifrån ordlistan.

## Filesystem Local: verifierad formulering

Nyckel `provider.filesystem_local.config_entries.content_type.description`; källa `The type of content to expect in the media folder(s)`. Före `Vilken typ av innehåll som förväntas finnas i mediemapp(ar)`, efter `Typ av innehåll som ska finnas i mediemappen eller mapparna`. Providerinställningen beskriver innehållstypen för en eller flera mediemappar. API-preflight bekräftade källa och befintligt mål; readback efter PUT matchade. Lokal l10n-lint: 1 post, 0 fel/0 varningar; svlang skrivregler, svengelska och consistency passerar; hunspell-sv flaggade inte frasen.

## Share Provider: verifierad URL-term

Nyckel `provider.share_provider.config_entries.share_base_url.description`; källa `Base URL of the share landing page.` Före `Bas URL för landningssidan för delning.`, efter `Bas-URL för delningssidan.` API preflight och readback verifierade ändringen. FOSS-termkällan anger `Base URL` → `Bas-URL`; riktade l10n-lint, svlang skrivregler/svengelska/consistency och hunspell-sv passerade utan flaggor.

## Mobilappen: färsk Lokalise-kontroll

Hämtade de aktuella 774 mobilnycklarna direkt från Lokalise och jämförde engelska och svenska mot Kotlin `values` och `values-sv-rSE`-resurserna. 0 nycklar saknades; alla 774 svenska mål var ifyllda, inte fuzzy och inte unverified. Sex svenska rader skiljer sig från repo-resursen; granskning av UI-/skärmläsarkontext visar att de aktuella Lokalise-värdena är avsiktliga och tydliga. Ingen ändring gjordes på dessa sex.

Verifierad mobilrättning: `settings_app_version_info`, `Version [%1$s], bygge [%2$s]` → `Version [%1$s], byggnummer [%2$s]`. Kotlin-koden matar in `appVersion.name` och `appVersion.code`; det senare visas som byggnummer. Lokalise key ID `946422617`, translation ID `10318685631`; preflight bekräftade källa och tidigare mål, och GET-readback efter PUT matchade. Full mobil l10n-lint: 785 poster inklusive pluralformer, 0 fel/10 varningar. svlang skrivregler, svengelska och consistency passerade; hunspell-sv flaggade inte ändringstexten.

## Mobilappen: rättade UI-texter

- `volume_keys_setting_off`: före `Volymknapparna ändrar enhetens volym. För att styra [%1$s] med dem, slå på "[%2$s] "i Inställningar.` Efter `Volymknapparna ändrar enhetens volym. Aktivera [%2$s] under Inställningar om du vill styra [%1$s] med dem.` Kotlin-användningen bekräftar att platshållarna är spelaren och inställningsnamnet. API-preflight och readback verifierade källtext, ID och båda platshållarna.
- `media_playback_stopped_connection_lost`: före `Uppspelningen avbröts: förlorade anslutning till servern`; efter `Uppspelningen stoppades: anslutningen till servern bröts`. Riktad l10n-lint, svlang skrivregler/svengelska/consistency och hunspell-sv passerade utan flaggor. API preflight/readback verifierade rättningen.
- Efter båda ändringarna: mobil l10n-lint 785 poster inklusive pluralformer, 0 fel/10 varningar; svlang skrivregler, svengelska och consistency passerar. Hunspell-sv flaggar 52 katalogtoken, samma som före dessa två ändringar.

## Mobiluppföljning: aktuell API-readback

Efter omkörningen av mobilens fulla linterkontroll hämtades båda rättade nycklarna på nytt direkt från Lokalise; de matchar exakt kandidatvärdena och platshållarna är kvar i `volume_keys_setting_off`. De övriga fem strängarna som skiljer sig från appens checkade svenska resursfil (`settings_server_host`, tre shuffle-skärmläsarbeskrivningar och `settings_about_music_assistant_description`) granskades mot skärmkod och är begripliga, avsiktliga förbättringar. Inga ytterligare ändringar gjordes.

## Mobiluppföljning: kontextgranskning av lintervarningar

Granskade mobilkatalogens återstående linterflaggor mot Kotlin-användningen. `cd_mute` är en TalkBack-/tillgänglighetstext (`Stäng av ljudet`); `%1$d selected` har naturlig svensk ordföljd (`Antal valda: %1$d`); `MB`, `s` och `ms` är format-/enhetsvärden. Punkter på svenska för deep-link-, enhetsljud- och inställningsmeddelanden behölls eftersom de är fullständiga meningar, även där engelska källan saknar slutpunkt. Inga ändringar behövdes.

## Server: provider- och formatteringsflaggor

Granskade de aktuella serverflaggorna för numeric mismatch, URL-preservation och trailing space mot providersträngar. Samplingsfrekvenser med svensk decimal (44,1; 88,2; 176,4; 352,8 kHz), orden `tvåvägssynkronisering` och `fyrsiffriga`, samt CPU-exempel som `2,4 × CPU` och `6,6 × CPU` bevarar källans värden. NTS `24/7` återges som `dygnet runt`. `http://` i OpenSubsonic är ett schemaprefix i instruktionstexten och bevaras; Party-källans avslutande blanksteg är endast källformatering. Inga ytterligare Lokalise-ändringar behövdes.
