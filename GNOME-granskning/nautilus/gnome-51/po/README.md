# Nautilus — gnome-51 — gränssnitt — svenska

- **Aktivitetssida:** [Damned Lies](https://l10n.gnome.org/vertimus/nautilus/gnome-51/po/sv/).
- **Gren och källa:** `gnome-51`, GitLab-commit `eb258babd9aa74fb824021c81eb555b433768d22` (2026-12-03). POT hämtad från Damned Lies 2026-12-04; POT-SHA256 `bb1e6cc05c477a91455ae8954eb05abc584d8775ed46ca32a364c64de8bef4f9`.
- **Omfattning:** alla 1 179 poster jämfördes rad för rad mot senaste POT. De 1 149 nycklar som delas med nyligen granskade `main` granskades mot den granskade Nautilus-katalogen; 30 grenunika nycklar kontrollerades var för sig mot källkod och UI-kontext. Ingen fuzzy eller oöversatt post återstår.
- **Statistik:** före 1 179 översatta / 0 fuzzy / 0 oöversatta; efter 1 179 / 0 / 0. 191 poster ändrades mot den aktuella svenska källfilen; 0 nya översättningar. Fyra delade texter fick en uppföljningsrättelse efter kontroll av källkontext; samma rättelser lades i `main`-granskningens lokala kopia och TM.
- **Rättelser:** `default file manager` översätts som `standardfilhanterare`; informationstexterna för lösenordsskyddat ZIP och 7Z förtydligar att ett separat program krävs för att öppna arkiven; `root location` blir `rotplats`.
- **Validering:** `msgcmp --use-fuzzy` godkänd mot aktuell POT; `msgfmt --check --check-format` godkänd (1 179 översatta poster); `l10n-lint --language sv` utan `--gtk`: 0 fel, 0 varningar och 85 informationsnotiser. Egen kontroll av källnycklar, pluralformer, platshållare, markup, URL:er, radbrytningar och acceleratorer: 0 avvikelser; inga `_å`, `_ä` eller `_ö`. Hunspell-SV kördes på alla målsträngar; verifierade tekniska träffar finns i [undantagslistan](hunspell-undantag-2026-12-04.md).
- **Last-Translator:** Daniel Nylander <gnome@danielnylander.se>.
- **Status:** komplett mot senaste POT och uppladdad till Damned Lies; se verifiering nedan.

TM: 1 252 unika granskade källtext–måltextpar täcks (inklusive pluralformer); 205 befintliga Nautilus-TM-poster uppdaterades och 0 par saknas. Pushad direkt till `github/yeager/swedish-tm` `main`, commit `f7d759db`. Se [TM-uppdateringsrapport](tm-update-2026-12-04.json).

Filer: [original PO](nautilus.gnome-51.sv.original.po), [granskad PO](nautilus.gnome-51.sv.reviewed.po), [unified diff](nautilus.gnome-51.sv.review.diff), [senaste POT](nautilus.gnome-51.latest-2026-12-04.pot), [radgranskningsaudit](review-audit-2026-12-04.tsv), [slutvalidering](validation-structure-2026-12-04.json), [Hunspell-utdata](hunspell-unknown-2026-12-04.txt), [API-/statuskontroll](api-after-review-2026-12-04.json).


## Inskickning 2026-12-05

Den fullständigt granskade filen skickades via Damned Lies API med kommentaren ”Granskad och klar” (åtgärd [1583982](https://l10n.gnome.org/vertimus/nautilus/gnome-51/po/sv/#1583982)). Damned Lies visar 1 179 översatta, 0 fuzzy och 0 oöversatta strängar. `action-1583982-submitted.po` är byteidentisk med den granskade filen. `action-1583982-submitted-merged.po` har samma antal strängar men en avvikande översättning för det duplicerade msgid `Unknown` (lokalt `Okänt`, sammanslaget `Okänd`), från utvecklingsändringar i annan gren.
