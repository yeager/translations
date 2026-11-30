# d-spy — gnome-51 — svenska

- Damned Lies: https://l10n.gnome.org/vertimus/d-spy/gnome-51/po/sv/
- Senaste POT hämtad: 2026-11-30; POT-huvudets datum: 2026-10-02 14:19+0000
- POT SHA-256: `8976eeababdb2e274ec22be4ca45066a12fcd52d6e9191c5aad7a365b9211a1a`
- Aktuell källkod: GNOME/d-spy `gnome-51`, commit `71fa6c3358dfb57da00c14310c13092b56d54fca`
- Status före granskning enligt aktivitetssidan: 68 översatta, 0 fuzzy, 0 oöversatta (100 %).
- Granskning: 68 av 68 aktiva strängar jämförda mot POT och källkod; 0 nya översättningar; 3 befintliga översättningar rättade.
- GNOME-status: endast lokalt granskad; inte inskickad.
- Metadata: Last-Translator uppdaterad till Daniel Nylander <gnome@danielnylander.se>.

## Ändringar

| Källsträng | Före | Efter |
|---|---|---|
| `Not Running` | Kör inte | Körs inte |
| `Copied to Clipboard` | Kopierad till urklipp | Kopierat till urklipp |
| `Call Method` | Anropsmetod | Anropa metod |

## Validering

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv`: 0 fel och 0 varningar.
- Platshållare, markup, radbrytningar och acceleratorer: manuellt jämförda; inga avvikelser. C-formatplatshållarna `%u` och `%s` bevarade. GTK-acceleratormarkörer bevarade; inga svenska å/ä/ö-acceleratorer.
- `hunspell-sv` (projektets `sv_SE.dic`): okända signaler `dspy`, `dbus` och `Hergert`; de är app-/D-Bus-identifierare och utvecklarens efternamn, inte stavfel.
- TM: `sv-gnome.tmx` kontrollerad för exakta träffar. Tidigare paren `Call Method` → `Anropa metod` och `Copied to Clipboard` → `Kopierat till urklipp` användes som referenser efter kontextkontroll.

Alla 68 poster med bedömning finns i [review-audit.tsv](review-audit.tsv). Källfilerna och validatorutdata sparas intill denna rapport.
