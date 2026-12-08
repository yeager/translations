# Gitte main — batch 013

- GNOME-modul: [Gitte main / gränssnitt](https://l10n.gnome.org/vertimus/gitte/main/po/sv/)
- Upstream `main` kontrollerad mot revision `c2f0604c462d689528090d9a1412c9ed15212ffe`; aktuell POT har 1 133 poster, SHA-256 `bbcd3a91689b1d59b69fa85ffeb9f538fa111d631e2736d6aadb603219eb0c8b`.
- Rader 481–520 radgranskade: 15 befintliga översättningar rättade, 25 godkända utan ändring, 0 nya översättningar.
- Källkontext läst i `src/menus.rs`, `src/file_diff_row.rs`, `src/merge_dialog.rs` och `src/portal.rs`. Filåtgärden `Drop This File` tar bort stashens version av filen; den tar inte bort filen från disken. Squash-strategin kombinerar källincheckningar till en ny incheckning.
- `msgcmp --use-fuzzy`: godkänd. `l10n-lint --language sv --no-terminology`: 0 fel, 0 varningar, 1 informationsnot om acceleratorns teckenposition; `--gtk` användes inte.
- Hunspell-SV-fynd dokumenterade i undantagslistan: identifierare, Git-flagga, etablerade Gitte-termer och svensk ombaseringsterminologi. Platshållare, markup, radbrytningar och acceleratorantal godkända; 0 nordiska acceleratorer.
- Kumulativ status: 520/1 133 rader granskade; 613 återstår. Hittills 252 rättade och 268 godkända utan ändring. Ingen ny översättning behövdes.
- Fullständig katalogvalidering och `msgfmt --check` väntar tills samtliga 1 133 rader har granskats. Ingen uppladdning till Damned Lies har gjorts.
