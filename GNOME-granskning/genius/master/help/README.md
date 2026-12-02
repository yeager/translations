# Genius hjälp — master — svenska (pågående)

- GNOME-katalog: [Genius help](https://l10n.gnome.org/vertimus/genius/master/help/sv/)
- Aktuell POT: hämtad från Damned Lies 2026-12-01 09:12 UTC; 2 466 poster. POT-SHA-256: `ea3137043d39fea437c05785ea5525e18a56724716583482f0f04d610e3a71ae`.
- Senaste källrevision i GitLab: [`cd4f69c499c3e5714b6d01a23403fbf4df912747`](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747).
- GNOME:s PO-statistik vid inventeringen: **2 465 översatta · 1 fuzzy · 0 oöversatta**.
- Senaste uppladdning av Anders Jonsson 2026-12-01 15:33 UTC (uppladdning 307052) och sammanslagen förhandsvisning: **2 466/0/0**.

## Lokal granskning

Två förekomster av samma GFDL-licensnotis har rättats. Den tidigare formuleringen kallade *Invariant Sections* för ”standardavsnitt” och slog ihop framsides- och baksidestexter till ”omslagstexter”. Den uppdaterade formuleringen följer GNOME:s terminologilista: **oföränderliga avsnitt**, **framsidestexter**, **baksidestexter**. Markup, URL och placeholder har bevarats. `Last-Translator` är satt till Daniel Nylander <gnome@danielnylander.se>.

**Katalogen är inte radgranskad i sin helhet.** De övriga 2 464 strängarna är inte omgranskade i denna omgång. Filen är därför markerad som pågående och får inget klar-X i inventeringen. Ingen ändring har skickats till Damned Lies.

## Validering av arbetsfilen

- POT/PO-nycklar: identiska, 2 466 poster.
- Arbetsfil: 2 466 översatta, 0 fuzzy, 0 oöversatta.
- `msgfmt --check --check-format` och `msgcmp` mot aktuell POT: godkända.
- Egen markup-/platshållarkontroll av båda ändrade poster: godkänd.
- `l10n-lint`: 0 fel; 53 varningar (94 rapporterade poster inklusive informationsnotiser). Basfilen har samma 53 varningar; inga nya linterfynd tillkom. `--gtk` användes inte.
- `hunspell-sv` kördes på de två ändrade översättningarna. Undantag: `COPYING-DOCS`, `Documentation`, `Free Software Foundation`, `GFDL`, `GNU Free Documentation License` och den sammansatta termen `framsidestexter`.

## Filer

- `genius.master.help.sv.repository-current.po` — PO-filen från Damned Lies före senaste uppladdningen, 2 465/1/0.
- `genius.master.help.sv.upload.po` och `genius.master.help.sv.upload-merged.po` — senaste uppladdningen och sammanslagen förhandsvisning.
- `genius.master.help.sv.original.po` — sammanslagen fil före denna lokala korrigering.
- `genius.master.help.sv.reviewed.po` — arbetsfil med två korrigerade förekomster; kataloggranskning pågår.
- `genius.master.help.sv.review.diff` — unified diff.
- `genius.master.help.pot` — aktuell POT.

## GNOME-TM

- Lades till 2 granskade källenheter för Genius hjälp.
- 12 befintliga GFDL-enheter i GNOME-TM korrigerades till terminologilistans ”oföränderliga avsnitt” och separata framsides-/baksidestexter; 22 aktuella grenenheter använder nu termen. `gucharmap/unicode-11` lämnades orörd eftersom grenen är utanför scope.
