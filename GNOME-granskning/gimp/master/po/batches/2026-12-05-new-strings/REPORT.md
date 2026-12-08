# GIMP master `po` – batch med nya strängar, 2026-12-05

- GNOME-katalog: https://l10n.gnome.org/vertimus/gimp/master/po/sv/
- Tillåten gren: `master`.
- Senaste källfil: `latest.pot`, hämtad 2026-12-05 från Damned Lies; 6146 poster; SHA-256 `6a644f30d6b8fba17d0e092d5d925c2364e4f53a6873696cf8d4f284fe84e433`.
- Källkod: `GNOME/gimp` `master`, commit `ca34cab8ca3b11a53abcedb1d9452adcd5de0736`; `app/actions/filters-actions.c:1422–1440`.
- Före batchen finns 6146 PO-poster: 5984 översatta, 91 fuzzy och 71 oöversatta i den färska nedladdade PO-filen.
- Efter batchen: 5988 översatta, 89 fuzzy och 69 oöversatta. Fyra poster ändrades: två nya översättningar och två korrigerade/avfuzzifierade poster. Inga andra poster eller metadata ändrades.
- Katalogens fyra nya poster jämfört med den senast granskade filen är exakt dessa; hela GIMP-katalogen är ännu inte färdiggranskad.

## Ändringar

| Källtext | Tidigare svenska | Granskad svenska |
|---|---|---|
| `This filter only works on color layers, not grayscale items` | `Denna insticksmodul fungerar endast på följande lagertyper:` *(fuzzy)* | `Det här filtret fungerar bara på färglager, inte på objekt i gråskala` |
| `This filter only works on color layers, not channels` | `Denna insticksmodul fungerar endast på följande lagertyper:` *(fuzzy)* | `Det här filtret fungerar bara på färglager, inte på kanaler` |
| `This filter only works on items with transparency.\nAdd an alpha channel first` | *(tom)* | `Det här filtret fungerar bara på objekt med genomskinlighet.\nLägg först till en alfakanal` |
| `This filter only works on layers with transparency` | *(tom)* | `Det här filtret fungerar bara på lager med genomskinlighet` |

## Terminologi och kontroll

- `filter` återges som `filter`; `plug-in` i den felaktiga fuzzy-texten ersattes inte med `insticksmodul`, eftersom källan inte säger plug-in.
- TM föreslog `gråskalebilder` för `grayscale items`. Källkoden visar att detta gäller objekt/drawables, inte bilder; därför valdes `objekt i gråskala`. Den ändrade TM-posten skrivs över med den kontextgranskade formuleringen.
- Aktuell DL-statistikruta rapporterar 6 021 översatta, 91 fuzzy och 34 oöversatta. Den separat hämtade DL-PO-filen räknar 5 984 översatta, 91 fuzzy och 71 oöversatta, trots samma 6 146 nycklar som POT. Skillnaden är 37 strängar; därför skickas ingen fil in förrän statuskällorna stämmer.
- `l10n-lint --language sv --reference latest.pot` utan `--gtk`: befintliga katalogfynd minskade 46→44 fel och 207→205 varningar; jämförelsen gav 0 nya fynd. De två fuzzy- och två saknad-översättningsfynden för denna batch försvann. Resterande fynd gäller oförändrade poster och granskas inte i denna batch.
- Hunspell med svensk ordbok `sv_SE`: 0 okända ord i de fyra ändrade texterna. Kommandot `hunspell-sv` finns inte i denna körmiljö; `/usr/bin/hunspell -d sv_SE` använde den installerade svenska ordboken.
- Egen kontroll: 6 146 PO-nycklar matchar POT; ändringarna ändrade inga platshållare, markup eller acceleratorer och bevarade den enda källradbrytningen exakt.
- `msgfmt --check` körs först när hela filen är färdiggranskad, enligt arbetsinstruktionen.
- Ingen uppladdning till Damned Lies: katalogen är inte komplett och den nyss granskade befintliga översättningen ligger inom 31 dagar.
