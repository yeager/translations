# Hunspell-notering — gnome-mines main/help

`hunspell -d sv_SE` kördes på samtliga svenska översättningar. Följande signaler är avsiktliga och bedömdes i sitt sammanhang.

| Signaltyp | Exempel | Bedömning |
|---|---|---|
| Personnamn och krediter | Baptiste Mille-Mathias, Ekaterina Gerasimova, Rashi Aswani, Michael Hill, Anders Jonsson, Erik Sköldås | Egennamn, ska inte ändras. |
| Produktnamn, kanalnamn och protokoll | GNOME, Matrix, Discourse, `irc.libera.chat`, `#gnome-i18n`, `#gnome-games` | Egennamn eller tekniska identifierare. |
| GUI-etiketter från GitLab | `Sign in/Register`, `New Issue`, `Feature`, `Labels`, `Title`, `Description`, `Submit issue` | Externa gränssnittsetiketter som länkas i hjälpen. |
| Licensnamn | Creative Commons Erkännande-DelaLika 3.0 Unported, Commons Deed | Licensbeteckning och dokumenttitel. |
| DocBook/XML och attribut | `app`, `em`, `gui`, `link`, `xref`, `style`, `href`, `board-size`, `help-matrix`, `:media-1` | Markup, attributvärden och källidentifierare. |
| Svenska sammansättningar och böjning | `frågeteckenflaggor`, `GNOMEs` | Korrekt sammansättning respektive svensk genitiv. |

Övriga flaggade fragment är ord ur länkadresser, kanalnamn eller markup-attribut. Rå lista finns i `hunspell-undantag.txt`.
