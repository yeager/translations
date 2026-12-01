# Eartag — main — po — svenska

- Damned Lies: <https://l10n.gnome.org/vertimus/eartag/main/po/sv/>
- Senaste källor hämtade via Damned Lies API; POT skapad 2026-08-20 16:14+0000. Upstream `main` vid granskningen: `79087282a746cec2f68336a55412dc44d7e1c5aa`.
- Statistik före granskning enligt API: 211 översatta, 0 fuzzy, 0 oöversatta av 211. Alla 211 befintliga strängar radgranskades; 48 översättningar rättades. Slutligt lokalt: 211/211, 0 fuzzy, 0 oöversatta.
- Viktiga terminologival: `Publisher` → `Skivbolag` och `Compilation` → `Samlingsalbum` i ljudmetadata; konsekventa benämningar för sorteringsvärden, MusicBrainz och matchningssäkerhet. `px` och dess smala hårda mellanslag bevaras.
- Validering: `msgcmp` mot senaste POT och `msgfmt --check --check-format` godkända. Pluralformer, platshållare, markup, URL:er, radbrytningar och acceleratorantal kontrollerade utan avvikelser; inga nordiska acceleratorer.
- `l10n-lint`: 0 fel, 0 varningar. Fyra informationsnotiser gäller flyttade acceleratorer och den giltiga svenska etiketten `Slag/minut` för BPM.
- `hunspell-sv` kördes med dess `sv_SE`-ordlista. De 12 flaggade posterna är produktnamn, filformat, ID-sammansättningar eller enhetssymbol; undantagen är listade.
- Last-Translator: Daniel Nylander <gnome@danielnylander.se>.
- Granskningen är lokal. Ingen GNOME-inskickning har gjorts.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `eartag.main.live-2026-12-01.pot` (211 poster; SHA-256 `20de3c23198ef7c72f09a1b56160ad76531622838761d1a78018ce5879893700`). Den granskade filen matchar POT exakt.
- 48 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 21 unika flaggningar i pre-submit-listan; efter de sista rättningarna gjordes en ny körning med 49 flaggade poster i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `Ear`, `WAV-`, `M4A-`, `FLAC-`, `OGG-`, `WMA-filer`, `AcoustID`, `ppna`, `Öpp`, `na`, `ngra`, `MusicBrainz`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583096). [Aktivitetssida](https://l10n.gnome.org/vertimus/eartag/main/po/sv/). Den senaste sammanslagna filen `eartag.main.po.merged-1583096.po` visar **211/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.
