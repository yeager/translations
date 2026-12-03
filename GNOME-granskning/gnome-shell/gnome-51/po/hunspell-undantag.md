# Hunspell-SV: granskade undantag

Hunspell flaggade tokens som inte är vanliga svenska ord. Kontextgranskningen visar att det rör sig om identifierare, alternativ, varumärken eller korrekta sammansättningar; inga stavfel återstår.

- GNOME-/GDM-/GSettings-/Gettext-namn, `org.gnome.Shell`, `extensions.gnome.org` och tekniska egenskaper som `enabled-extensions`.
- Kommandoradsflaggor och metavariabler: `--password`, `--password-file`, `-d`, `-m`, `Alt-F2`, `Esc`, `Caps`.
- Standardiserade termer och namn: PIM, WPS, 802.1X, Wi-Fi, Thunderbolt, udisks.
- Giltiga svenska sammansättningar: `Mappnamn`, `lösennyckeln`, `ljusstyrkemeny`, `Thunderbolt-enheten`, `Thunderbolt-auktoriseringsfel`, `PIM-inställningen`.
- `Mustangenter` är etablerad svensk benämning i GNOME-/hjälpmedelssammanhang.
- Fragment som `-vyn` och `-knappen` uppstår när Hunspell får flaggor eller sammansättningsdelar separat.
