# GNOME System Administration Guide — svenska

- **GNOME-katalog:** [gnome-user-docs / gnome-51 / system-admin-guide](https://l10n.gnome.org/vertimus/gnome-user-docs/gnome-51/system-admin-guide/sv/)
- **Senaste POT:** skapad 2026-12-02; SHA-256 `da0baa2c472a5521f48a982256fdbd0b7e1e8264dc290b7881294b43c91b4875`
- **Hämtad katalog:** 2026-12-05; SHA-256 för original PO `0676c464ff8d1c597c07f61cfa498b481a49319ead174467080967a778bb4a0c`
- **Status i Damned Lies:** 660 översatta, 0 fuzzy, 0 oöversatta av 660. Ingen aktiv inskickning.
- **Granskningsstatus:** alla 660 poster radgranskade mot senaste POT.
- **Ändringar:** 0 nya översättningar, 280 korrigerade befintliga översättningar.
- **Inskickning:** uppladdad via API 2026-12-05 med ”Granskad och klar” (åtgärd `1583978`). API och aktivitetssida visar `Translated`, 660/0/0; sammanfogad PO matchar granskad fil.

## Validering

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd efter att filen färdigställdes.
- `l10n-lint --language sv --reference <latest POT>`: 0 fel, 3 dokumenterade varningar. Två varningar gäller avsiktligt översatta exempelvariabler i `<code>`-markup (`myextension…@…` och `myapplication….desktop`); en gäller bokstavlig Xsession-feltext som ska förbli exakt som i källan.
- Egen kontroll av PO-poster: 0 printf-platshållarmismatchar, 0 markup-tag mismatchar, 0 tekniska ID-/PolicyKit-värdemismatchar och 0 acceleratoravvikelser.
- `hunspell-sv`: körd på alla 660 översatta poster. Ordlistan flaggade namn, kommandon, kod och tekniska sammansättningar; 73 möjliga gemena ordformer triagerades manuellt. Inga ytterligare stavfel kvarstod. Se [Hunspell-undantag](hunspell-undantag.md) och hela [okända ord-listan](hunspell-unknown.txt) och [Hunspell-indata](hunspell-input.txt).

## Translation Memory

660 granskade par från den här katalogen och två redan granskade GNOME Software-par lades till i [sv-gnome.tmx](https://github.com/yeager/swedish-tm/blob/main/sv-gnome.tmx), direkt på `main` i commit `ebf52f7d`. TMX-filen parsades och alla 662 par verifierades. Gitleaks: inga hemligheter hittades.

Obs: POT-filen har en tom rad sist, som i den nedladdade källfilen. Unified diff bevarar blankstegsrader i konfigurationsexempel där de finns i källan. De raderna orsakar Git-varningar om avslutande blanksteg; de har lämnats kvar för att inte ändra exempelens innehåll.

## Filer

- [Original PO](system-admin-guide.gnome-51.sv.original.po)
- [Granskad PO](system-admin-guide.gnome-51.sv.reviewed.po)
- [Unified diff](system-admin-guide.gnome-51.sv.review.diff)
- [Senaste POT](system-admin-guide.gnome-51.latest.pot) · [Köförhandskontroll](queue-preflight-2026-12-05.json) · [Kö-lint](queue-l10n-lint-2026-12-05.txt) · [Uppladdningskvittens](upload-result-2026-12-05.json) · [Efterkontroll](post-upload-verification-2026-12-05.json) · [Sammanfogad PO](gnome-user-docs.gnome-51.system-admin-guide.action-1583978.merged.po)
- [Radvis granskningslogg, 660 poster](review-audit.tsv)
- [Aktivitetssida sparad 2026-12-05](activity-2026-12-05.html)
- [l10n-lint-resultat](l10n-lint-final.json)
