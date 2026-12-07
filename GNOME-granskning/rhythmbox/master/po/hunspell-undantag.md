# Hunspell-sv-undantag — Rhythmbox/master/po

Hunspell-sv flaggade 168 unika token i den granskade filen. De granskades manuellt. Kvarvarande träffar är namn eller tekniska uttryck, inte stavfel.

- **Produkt-, tjänste- och protokollnamn:** Rhythmbox, GNOME, GTK, GStreamer, MusicBrainz, Magnatune, Last.fm, ListenBrainz, DAAP, DLNA, MPRIS, MTP, MPD, UPnP, VBR och URI.
- **Musikformat, webbplatser och artist-/låttitlar:** FLAC, MPEG, OGG, Vorbis, WAV, ReplayGain, Shoutcast, Dark Lyrics, Honey, MusicBrainz, TerraBrasil och domännamn.
- **Källkod och formatidentifierare:** `decodebin`, `playbin`, `giostreamsink`, `hostname`, `href`, `python`, `debugpy`, `nvim-dap`, `vimspector`, `rpdb2`, `unicode`, `128K`, `%02f` och liknande tekniska token.
- **Sammansättningar:** bland annat `insticksmodul`, `sinkelement`, `poddsändningssynkronisering`, `ljudutmatningselement` och `uppspelnings-`.
- **Acceleratorer:** Hunspell kan flagga rester som `erktyg`, `ppna`, `Komm` och `eringsordning` när ett acceleratorunderstreck står inne i ordet. Acceleratorerna kontrollerades separat; ingen använder å, ä eller ö.
- **Korrekt svensk plural:** flera lint-/stavningsnotiser gäller sammansättningar eller svenska ordformer som Hunspell saknar.

De två verkliga stavfelen `registerad` rättades till `registrerad` innan den slutliga ordlistan skapades.
