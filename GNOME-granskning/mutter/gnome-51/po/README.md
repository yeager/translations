# Mutter — gnome-51 — gränssnitt

- **Damned Lies:** https://l10n.gnome.org/vertimus/mutter/gnome-51/po/sv/
- **Gren:** `gnome-51`
- **Källrevision:** `4613adac57f34b58e1c9b7637b81767d86940ad0` (2026-12-01)
- **POT:** 176 aktiva poster; POT-huvud 2026-12-01 18:07 UTC, hämtad från Damned Lies 2026-12-02.
- **Statistik före granskning:** 176 översatta, 0 fuzzy, 0 oöversatta.
- **Statistik efter granskning:** 176 översatta, 0 fuzzy, 0 oöversatta.
- **Ändringar:** 0 nya översättningar; 94 befintliga översättningar korrigerade.
- **Status:** Inskickad 2026-12-02 med kommentaren ”Granskad och klar” (åtgärd 1583164). Damned Lies visar `Translated`; den sammanslagna filen är 176/0/0.
- **Last-Translator:** Daniel Nylander <gnome@danielnylander.se>.

## Granskning

Samtliga 176 källposter granskades mot aktuell POT och källkod på grenen `gnome-51`. Ändringarna gäller bland annat naturligare svenska i fönsteråtgärder och inställningsbeskrivningar, konsekvent `bildskärm` för fysisk/virtuell monitor, Mutter- och Wayland-skrivning, `titellist`, `insticksmodul`, samt korrekta svenska beskrivningar av Xwayland och kommandoradsflaggor. `Mutter Development Kit` och tekniska nycklar/värden behålls.

Metavariabelnotationen `WxH@R` återges som `BxH@U`: bredd, höjd och uppdateringsfrekvens. Själva kommandot förväntar sig numeriska värden; bokstäverna är förklarande platshållare.

## Validering

- `msgcmp` mot aktuell POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv`: 0 fel, 0 varningar; en informationsnotis för produktnamnet `Mutter Development Kit`, som avsiktligt är oförändrat.
- `hunspell -d sv_SE`: körd på unika ordformer; tekniska identifierare och termer dokumenterade i [hunspell-undantag.md](hunspell-undantag.md).
- Jämförelse av PO/POT-nycklar, printf-/metaplatshållare, markup och acceleratorunderstreck: godkänd; inga avvikelser.
- Källfiler från revisionen och SHA-256-kontroller finns i `upstream-source/` och [source-checksums.json](source-checksums.json).

## Filer

- Original: [mutter.gnome-51.sv.original.po](mutter.gnome-51.sv.original.po)
- Granskad: [mutter.gnome-51.sv.reviewed.po](mutter.gnome-51.sv.reviewed.po)
- Unified diff: [mutter.gnome-51.sv.review.diff](mutter.gnome-51.sv.review.diff)
- POT: [mutter.gnome-51.pot](mutter.gnome-51.pot)
