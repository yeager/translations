# Noark 5 – grammatisk uppföljning

Två källjämförda rättelser gjordes i svensk text. Singularformen ”1 förekomst” rättades och formuleringen om de obligatoriska nivåerna förtydligades. Schemanamnen behölls.

Hela PO-filen skickades via Weblates API. En ny export verifierade båda ändringarna. Se changes.json, task.json och readback.json.

msgfmt kontrollerade hela filen och l10n-lint kontrollerade de ändrade strängarna. svlang, hunspell-sv, svensk FOSS-terminologi och svensk översättningsminneskontroll kördes också. Stavningsmarkeringar kan avse tekniska namn. Kontrollerna styrker inte semantisk kvalitet för resten av filen.
