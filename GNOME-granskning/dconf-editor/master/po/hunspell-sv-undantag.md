# Hunspell-undantag: dconf-editor

Kontrollerat med `hunspell -l -d sv_SE` efter att endast svenska meddelandevärden extraherats ur PO-filen. Inga vanliga svenska ord som tydde på kvarvarande stavfel hittades. De 83 unika träffarna nedan är tekniska identifierare, namn, typkoder, giltiga fackord och sammansättningar som saknas i Hunspells ordlista, eller ordfragment från dess tokenisering.

- Produkt- och projektnamn: Dconf/dconf, D-Bus, GLib, GSettings, Canonical och GNOME-relaterade namn; personnamn Ancell, Arnaud, Bonatti, Davi och Böger.
- Källkodens schema- och enumvärden: `true`, `false`, `nothing`, `null`, `unsafe`, `safe`, `always-confirm-*`, `User`, `Built-in`, `Internal`, `Startup`, `Conflict1`, `Conflict2`, `vardict`, `enum`, `choices`, `triv`, `maybe-typ`.
- D-Bus/GVariant-typkoder, sökvägar, nycklar och format: `aay`, `ao`, `ay`, `mb`, `ss`, `ii`, `int64`, `X.Ye+Z`, `--list-relocatable-schemas`, `relocatable-schemas-user-paths`, `saved-view`, `restore-view`, `string-nullable` och `integer-*`.
- Svenska tekniska ord och sammansättningar: `bytesträng`, `dubbelprecisionsflyttal`, `fildeskriptor`, `mappegenskaper`, `mappas`, `mappats`, `sökvägsradsstatus`, `tupel`, `tupeln`, `tupeltyp`, `DConf-bakände` och böjda sammansättningar med `dconf`, `GSettings` och `gschema`.
- Namn, licenstext, numeriska exempel och tangentbordsbeteckningar lämnas som i källan. `-tagg.` och `-typ.` är fragment som uppstår när Hunspell delar upp bindestreckssammansättningar.

Full lista för spårbarhet:

```text
--list-relocatable-schemas
-2
-tagg.
-typ.
aay
always-confirm-explicit
always-confirm-implicit
always-delay
Ancell
ao
Arnaud
ay
Bonatti
bookmarks
Built-in
ca.desrt.dconf-editor.Bookmarks
ca.desrt.dconf-editor.Settings
choices
Conflict1
Conflict2
da
Davi
dconf
DConf-bakände
dconf-databasen
dconf-editor
dconf-konfigurationsdatabasen
dconf-redigerare
Dconf-redigeraren
Dconf-redigeraren.
Dconf-redigerarens
dconf-åtgärd
dconf-åtgärder
desrt
dubbelprecisionsflyttal
dubbelprecisionsflyttal.
enum
F4
false
fildeskriptorer.
GLib-biblioteket.
gschema-fil
GSettings
GSettings-API:t
GSettings-typ.
gsettings-åtgärd
gsettings-åtgärder
GSettings.
ii
int64
integer-16-signed
integer-16-unsigned
integer-32-signed
integer-32-unsigned
integer-64-signed
integer-64-unsigned
Internal
License
Ltd
mappas
mappats
mappegenskaper
maybe-typ
mb
nothing
null
relocatable-schemas-user-paths
restore-view
safe
saved-view
ss
string-nullable
sv
sökvägsradsstatus
triv
true
tupel
tupeln
tupeltyp
unsafe
User
vardict
X.Ye
```
