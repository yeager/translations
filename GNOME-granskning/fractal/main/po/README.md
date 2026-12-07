# Fractal — svenska — main — granskad och inskickad

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/fractal/main/po/sv/>
- Källgren: `main`, commit `cb02ccd79e564e20ef4046a51c6ffd4670a3bb5b`.
- Aktuell POT: 1 047 aktiva poster; SHA-256 `8ac098d9c1efde2283b360ff49b45a2a4483f53756f2e00a5207e708503b4117`.
- Radgranskning: **1 047/1 047**, 0 återstår. 414 poster ändrade mot senaste sammanslagna GNOME-katalog; 0 nya översättningar.
- Slutstatistik i granskad fil och uppladdningens sammanslagna PO: **1 047 översatta, 0 fuzzy, 0 oöversatta**.
- Validering: `msgcmp` godkänd; `msgfmt --check` godkänd efter fullständig granskning; l10n-lint 0 fel och 0 varningar (11 informationsnotiser granskade); 1 060 egna kontroller av platshållare, markup, radbrytningar, blanksteg och acceleratorer utan fel. `translator-credits` undantas från bokstavlig markup/radbrytningsjämförelse eftersom gettext ersätter markören med krediteringsblocket. l10n-lint kördes utan `--gtk`.
- Hunspell: `hunspell -d sv_SE -l`; 296 tokenflaggningar / 101 unika former granskade i kontext. Inga vanliga stavfel återstod; undantagen finns i [hunspell-exceptions-final.md](review-2026-12-07/hunspell-exceptions-final.md).
- GNOME-TM korrigerad och verifierad 2026-12-07: Fractal-scope innehåller exakt 1 060 enheter som matchar den granskade PO-filen och radgranskningen. Av de 1 110 tidigare scope-posterna hade 154 fel måltext och uppdaterades; 906 var redan korrekta och 50 föråldrade poster togs bort. De tre ”Invited”-sammanhangen bevaras separat (`member`, `members` och den okontextualiserade statusen). Den tidigare uppgiften om 155 uppdaterade och 11 tillagda Fractal-poster var fel på grund av en bugg i TM-skriptets regexräkning; den korrigeras här och i [TM-rapporten](review-2026-12-07/tm-coverage-recheck.json). En aktuell kontroll av 189 arkiverade, POT-verifierade kataloger fann 64 523 återanvändbara EN–SV-par och inga saknade par. 61 frånvarande metadataenheter (översättarkrediter och externa bildreferenser) är avsiktligt utelämnade. Två saknade, granskade GEGL-par lades till. TMX-validering, `git diff --check` och Gitleaks godkända; 0 läckor. Slutlig TMX-SHA-256: `d4ccb85d17540d151fa6357775e8c740e9e9ddbbf590dfdc627f56072f92b245`; 311 777 enheter och 164 207 unika EN–SV-par. Pushad direkt till GitHub `main`, senaste commit `15fd03c52c449b44472735021621f2ac269b8f6c`.
- Uppladdad till Damned Lies **2026-12-07** med kommentaren **”Granskad och klar”**; åtgärd `1584314`. Aktivitetssida och sammanslagen PO verifierar kommentaren och exakt semantisk matchning mot den granskade filen.
- API: uppladdningen accepterades (HTTP 200). Statistikens statiska API-svar ligger kvar på 1 037/10/0; den nya aktivitetens sammanslagna PO är verifierad till 1 047/0/0 och används som slutlig källa.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.

## Arkiverade granskningsfiler

- [Originalfil före granskning](fractal.main.sv.original-2026-12-07.po)
- [Granskad fil](fractal.main.sv.reviewed-2026-12-07.po)
- [Unified diff](fractal.main.sv.review-2026-12-07.diff)
- [Radgranskningsdata](review-2026-12-07/row-review.json)
- [Korrigerad TM-täckningskontroll](review-2026-12-07/tm-coverage-recheck.json)
- [Full validering](review-2026-12-07/format-validation-full.json)
- [Uppladdningsverifiering](review-2026-12-07/dl-upload-verification.json)
- [Batch 10](review-2026-12-07/report-part-010.json)
- [Batch 11](review-2026-12-07/report-part-011.json)
