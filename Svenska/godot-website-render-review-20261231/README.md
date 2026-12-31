# Godot – svensk webbplats, renderingskontroll

PR 1480 har huvudet 33f227c99d30e0ab47c5825f29f869d5602ec058 och innehåller upstream master 009f7313417ec7d7707dafaa03b003f185236b99. GitHub rapporterade PR:n som sammanfogningsbar vid kontrollen. Inga separata kontroller rapporterades.

Ett fullständigt produktionsbygge med Jekyll 4.4.1 och minify 2.24.13 slutfördes med exitkod 0. Ruby och byggberoenden installerades i en separat lokal miljö. En första körning saknade minify och slutfördes efter att det installerats.

Chromium öppnade den genererade svenska startsidan. Titeln och språkattributet var svenska och språkvalets JavaScript visade Svenska tillsammans med övriga språk. render.json innehåller resultatet. Kontroll av samtliga 88 katalogvärden och 42 referenser i startsidans mall passerade. HTML-taggar och länkar jämfördes mellan språken.

Msgfmt och l10n-lint kördes tillsammans med svlang, Hunspell, svensk FOSS-termbank och 15 svenska översättningsminnen. Gitleaks fann inga läckor. Term- och minnesträffar är förslag som behöver bedömas i sammanhanget.

Bygget verifierar startsidans gränssnitt. Nyhetsartiklarnas innehåll och övriga webbplatssidor ingår inte i denna svenska lokalisering. Ingen ny ändring behövdes i PR:n.
