# Hunspell-SV-undantag — Five or More, hjälp, main

Hunspell-SV (`hunspell -d sv_SE`) rapporterade 42 unika former. De granskades i sitt sammanhang; de är produktnamn, personnamn, formella licensnamn, DocBook-etiketter eller oföränderliga tekniska värden. Inga vanliga svenska ord ignorerades.

- **Personnamn och attribution:** `Antopolski`, `Lahiru`, `lanka`. Namn i källans upphovsangivelser behålls oförändrade.
- **GNOME- och spelnamn:** `five-or-more`, `gnome-games`, `gnome-games:gnome.org`, `gnome-docs`, `gnome-i18n`, `Discourse`, `Matrix`.
- **Creative Commons-licensens formella namn:** `DelaLika`, `Erkännande-DelaLika`, `Unported`, `Unported-licens`, `Deed`. De återges enligt projektets befintliga GNOME-TM och juridiska länktext. `hjärngympaspel` och `spelpjäternas` är svenska sammansättningar.
- **Tangenter som visas på tangentbordet:** `End`, `PageDown`, `PageUp`. De står som etiketter i `<key>`-markup och återges som tangenter, inte som löptext.
- **DocBook-element/attribut och interna mål:** `:link-1`, `:media-1`, `em`, `gui`, `guiseq`, `href`, `key`, `keyseq`, `link`, `menuitem`, `style`, `xref`, `change-board-size`, `change-theme`, `play`, `scores`, `help-matrix`, `help:gnome-help`.
- **URL:er, Matrix-rum och nätverksvärdnamn:** `docs:gnome.org`, `gnome-games:gnome.org`, `i18n:gnome.org`, `irc.libera.chat`.

Hunspell-filen innehåller även former med avslutande skiljetecken (`Unported.`, `irc.libera.chat.` och `hjärngympaspel.`); de motsvarar formerna ovan i PO-texten.
