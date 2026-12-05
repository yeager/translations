# Evolution — gnome-51/po (granskning pågår)

- Aktivitet: <https://l10n.gnome.org/vertimus/evolution/gnome-51/po/sv/>
- Gren: `gnome-51`; senaste POT hämtad 2026-12-05, SHA-256 `9056add6d7fa9cb8178fd3427986df35060d6323371e43401b5be093a3512812`.
- Status före batchen enligt Damned Lies API och aktivitetssidan: 6 388 översatta, 0 fuzzy, 0 oöversatta. POT och lokal kandidat har 6 388 aktiva poster.
- Radgranskning: **169 av 6 388** granskade; **6219 återstår**. Den här batchen omfattade 80 nya rader, efter den tidigare batchen på 89.
- Ändringar mot originalfilen: **0 nya översättningar, 152 rättade befintliga poster**. I den nya batchen rättades 63 befintliga poster; inga nya översättningar behövdes. Bland rättelserna finns grammatik, ordval och inställningsbeskrivningar; de bokstavliga enhetsvärdena `minutes`, `hours`, `days`, tidszons-/URI-värden och GSettings-nycklar bevarades.
- Källkontroll: GNOME:s POT och gnome-51-källfil `data/org.gnome.evolution.calendar.gschema.xml.in` granskades för de relevanta alternativen. 80 exakta TM-träffar användes som referens; de låg i linje med befintliga översättningar. TM-träffar godkändes inte automatiskt.
- Validering: `msgcmp --use-fuzzy` och `msgfmt --check --check-format` godkända. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 53 varningar efter batchen (originalet hade 53 fel och 66 varningar; batchen eliminerade samtliga fel och 13 varningar). Återstående varningar ska granskas i kommande rader.
- Strukturell jämförelse mot POT: inga nya avvikelser; 15 äldre fynd löstes. Fyra äldre fynd återstår utanför batchen (två källplatshållare inom vinkelparenteser och två procentformaterade rubriker); de är inte godkända som undantag ännu.
- Hunspell-SV (`hunspell -d sv_SE -l`): hela katalogen har 1 052 unika flaggade token. Batchens ändrade texter kontrollerades separat. Ord som `24-timmarsformatet`, `snabbmeddelandeadresser` och `URI-schemat` är korrekta sammansättningar; `Bogofilter`, `HHMM`, `UID`, protokoll, bokstavliga värden och tokenfragment dokumenteras i [Hunspell-noteringen](hunspell-undantag-batch-2026-12-05.md). Inga förslag applicerades automatiskt. Gitleaks skannade TMX och berörda rapportfiler: 0 fynd.
- Inskickning: **ingen ännu**. Efterkontroll av aktivitetssidan 2026-12-05 visar fortsatt 6 388/0/0, varning för parallellt arbete på `master` och `No current actions`; sidan säger att en ny åtgärd kräver inloggning och medlemskap i svenska teamet. Katalogen är dessutom inte färdiggranskad. Skicka endast när hela filen är klar, det finns ändringar och uppladdning är tillgänglig. Se [statussnapshot](activity-after-batch-2026-12-05.json).
- GNOME-TM innehåller nu 169 granskade PO-rader (170 TM-enheter på grund av en pluralpost), verifierat mot TMX och pushat till `yeager/swedish-tm` main med commit `4ea558b987c7141ba3e9cdd824d5c04413743af7`. 80 enheter lades till och 13 tidigare granskade Evolution-enheter harmoniserades. Manifestet registrerar källnycklarna så att de inte granskas om.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Filer

- Original PO före ändring: [evolution.gnome-51.sv.original.po](evolution.gnome-51.sv.original.po)
- Granskad arbetsfil: [evolution.gnome-51.sv.reviewed.po](evolution.gnome-51.sv.reviewed.po)
- Unified diff: [evolution.gnome-51.sv.review.diff](evolution.gnome-51.sv.review.diff)
- Senaste POT: [evolution.gnome-51.latest-2026-12-05.pot](evolution.gnome-51.latest-2026-12-05.pot)
- Källutdrag: [GSettings-schema](../source-cache/calendar-gschema.xml.in)
- Radmanifest: [row-review-progress.json](row-review-progress.json)
- Batchvalidering: [validation-batch-2026-12-05.json](validation-batch-2026-12-05.json), [l10n-lint](l10n-lint-after-batch-2026-12-05.json), [strukturell jämförelse](structural-check-batch-2026-12-05.json), [Gitleaks](gitleaks-changed-files-2026-12-05.json) (0 fynd).
- Stavningsundantag: [hunspell-undantag-batch-2026-12-05.md](hunspell-undantag-batch-2026-12-05.md)
