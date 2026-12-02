# GNOME-schemaläggaren: Hunspell-undantag

Kontrollerat med `hunspell -d sv_SE` efter att markup, URL:er och acceleratorer tagits bort. Hunspell hittar 45 okända ord/fragment; de är produktnamn, filnamn, tekniska uttryck, licenstermer, hashar, personnamn, kodexempel eller grammatiskt korrekta sammansättningar. Inga vanliga svenska ord behöver rättas.

- **Kommandon och argument:** `at`, `crontab`, `-e`, `--parameters`, `tomorrow`, `root`, `:0.0` och `md5` är tekniska namn eller värden i exempel.
- **Översatta metavariabler:** `kommando_1` och `kommando_2` står i kodexempel som `<command_1>` och `<command_2>` i källan; de är avsiktligt översatta.
- **Filer och identifierare:** `COPYING`, `COPYING-DOCS`, `Documentation`, `figures`, `gnome-schedule`, `main.png`, `newtask`-/`once`-/`recurrent`-/`templates`-bildnamn, versionsbeteckningarna `V2.0`–`V2.2` samt sex MD5-hashar är filnamn eller tekniska identifierare. `gt` och `lt` kommer från escaped XML-markup.
- **Licensnamn och juridiska termer:** `GNU Free Documentation License`, `GNU General Public License`, `GFDL`, `Free`, `Foundation` och `License` behålls som officiella licensnamn. `framsidestexter` är korrekt svensk GFDL-terminologi.
- **Personer och e-post:** `Rodrigo`, `Fombellida`, `Hoof`, `Kristof`, `Vansant`, `Gaute`, `Hope`, `delupus`, `pandora` och `dot` förekommer i upphovspersoners namn eller avsiktligt obfuskerade e-postadresser.
- **Sammansättningar vid markup:** `-fönstret` och `-knappen` är svenska suffix efter markup-taggar och ska läsas tillsammans med det föregående ordet.

Den fullständiga Hunspell-listan finns i `hunspell-unknown.txt`.
