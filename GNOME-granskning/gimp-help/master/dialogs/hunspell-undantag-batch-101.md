# Hunspell-undantag — GIMP Help dialogs, batch 101

Granskat med `hunspell -d sv_SE -l`. Flaggarna nedan är väntade och kontrollerade manuellt:

- `cur`, `guint8`, `GIMP_IMAGE_RUN_LENGTH_DECODE`, `GLib`, `RGBA`, `RGB565` och filändelserna `.html`/`.xhtml` är formatnamn, kod eller identifierare som ska bevaras.
- `RUN`, `LENGTH` och `DECODE` kommer från att Hunspell delar upp makrot `GIMP_IMAGE_RUN_LENGTH_DECODE`; de är inte fel i den svenska texten.
- `16-bitarsformatet`, `GLib-typer` och `GLib-datatyper` är korrekta tekniska sammansättningar.
- Punkten efter `RGB565.` kommer från meningsslutet.
