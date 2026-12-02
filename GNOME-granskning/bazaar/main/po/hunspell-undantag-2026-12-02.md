# Bazaar — Hunspell-SV-undantag

Katalogen kontrollerades med `hunspell -d sv_SE -l`. 42 unika token flaggades; varje flaggning granskades. Inga felstavningar återstår. Flaggade produktnamn, akronymer, tekniska ord, identitetsord och svenska sammansättningar:

- Produktnamn och varumärken: Bazaar, Flathub, COSMIC, Adwaita, Exhibit.
- Teknik och standardtermer: Flatpak, SDK, Torrent, X11, CAN-buss, FLOSS, exekveringsmiljö.
- Produktnamnssammansättningar: Flatpak-programvara, Flatpak-program, Flathub-program, Flathub-gruppen, Flathub-fjärrkällan, Flathub-resultat, Flathub-sida, Flatpak-installationer, Flatpak-sandlådan, COSMIC-program, X11-fönstersystemet, CAN-bussnätverk, Bazaar-utgåva, MIDI.
- Pride- och identitetstermer/sammansättningar: pridefärger, aromantiska, polysexuella, omnisexuella, agenderpersoner, genderqueerpersoner, intersexpersoner, demigenderpersoner, biromantiska, femboy, neutrois.
- Korrekt avstavade sammansättningsled: `samarbets-`, `sök-`, `felsöknings-`, `sessions-`.

Hunspell-ordlistan känner inte igen alla ovanstående märken, facktermer, identitetsord eller nybildade sammansättningar. Rålistan finns i `hunspell-unknown-2026-12-02.txt`.
