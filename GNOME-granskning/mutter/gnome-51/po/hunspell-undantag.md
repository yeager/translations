# Hunspell-SV-undantag för Mutter gnome-51/po

Kontrollerad med `hunspell -d sv_SE` efter tokenisering. Ordlistan flaggade inga vanliga svenska ord som behöver rättas. Följande flaggor är tekniska identifierare, produktnamn, etablerade GNOME-termer eller giltiga tekniska sammansättningar:

- Mutter-, X11-, Xwayland- och grafiktermer: `scanout-buffertar`, `byteväxling`, `byteväxlad`, `Modifierartangent`, `titellist`, `titellister`, `tupel`, `ping`, `Xwayland-program`, `Xwayland-skalningsfaktorn`, `Xwaylands`.
- Produktnamn och standarder: `Mutter Development Kit`, `X11`, `Xwayland`, `HiDPI`, `VT`, `ClientMessage`.
- Källkod, D-Bus/GSettings-nycklar och X11-identifierare: `org.gnome.desktop.wm.preferences`, `num-workspaces`, `xwayland-grab-access-rules`, `restore-shortcuts`, `xprop`, `WM_CLASS`, `@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@`, `+byteswappedclients/-byteswappedclients`.
- Booleska/enum-värden och källans tekniska namn: `true`, `sloppy`, `mouse`, `BxH@U` (bredd × höjd @ uppdateringsfrekvens), `override redirect`.
- Delar av ovanstående identifierare som Hunspell visar var för sig, exempelvis `desktop`, `gnome`, `CLASS`, `GRAB`, `RULES`, `WM`, `org`, `preferences` och `redirect`.

Dessa undantag är inte översättningsfel. Alla 176 poster har svensk text; PO-/POT-, platshållar-, markup- och acceleratorjämförelser är godkända.
