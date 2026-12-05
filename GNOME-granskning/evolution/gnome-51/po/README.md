# Evolution — gnome-51/po (granskning pågår)

- Aktivitet: <https://l10n.gnome.org/vertimus/evolution/gnome-51/po/sv/>
- Gren: `gnome-51`; senaste POT hämtad 2026-12-05, SHA-256 `9056add6d7fa9cb8178fd3427986df35060d6323371e43401b5be093a3512812`.
- Aktuell Damned Lies-status: 6 388 översatta, 0 fuzzy, 0 oöversatta. POT och lokal kandidat har 6 388 aktiva poster.
- Radgranskning: **249 av 6 388** granskade; **6 139 återstår**. Den senaste batchen omfattade 80 rader; tidigare batcher täckte 89 och 80.
- Ändringar mot originalfilen: **0 nya översättningar, 226 rättade befintliga poster**. Den här batchen rättade 74 poster. GSettings-värden och nycklar behölls exakt.
- Källkontroll: senaste GNOME POT och gnome-51-källfil `data/org.gnome.evolution.calendar.gschema.xml.in` granskades. Två copy-paste-problem noterades i källan: beskrivningen för `day-start` säger felaktigt att arbetsdagen slutar, och memo-panelens beskrivning säger “task preview pane”. Svenska texten följer nycklarnas avsedda sammanhang. De 80 exakta TM-träffarna användes som referens och godkändes inte automatiskt.
- Validering: `msgcmp --use-fuzzy` och `msgfmt --check --check-format` godkända. `l10n-lint --language sv --reference <senaste POT>` utan `--gtk`: 0 fel och 52 varningar. Originalkatalogen hade 53 fel och 66 varningar; granskningen har eliminerat felen och 14 varningar. Återstående varningar ska granskas under fortsatt radgranskning.
- Strukturell jämförelse mot POT: inga nya avvikelser; 15 äldre fynd löstes. Fyra äldre fynd återstår utanför batchen (två källplatshållare i vinkelparenteser och två procentformaterade rubriker); de är ännu inte undantagsgodkända.
- Hunspell-SV (`hunspell -d sv_SE -l`): 24 unika flaggade token i den senaste batchens ändrade texter; alla granskades och dokumenteras i [Hunspell-noteringen](hunspell-undantag-batch-2-2026-12-05.md). Inga förslag applicerades automatiskt. Gitleaks har inte körts för denna nya batch ännu.
- Inskickning: **ingen**. Efterkontrollen av aktivitetssidan visar 6 388/0/0, men ingen aktuell Damned Lies-åtgärd; sidan kräver autentisering och svenskt teammedlemskap och varnar för parallellt arbete på `master`. Katalogen är inte färdiggranskad. Skicka endast när hela filen är klar, det finns ändringar och uppladdning är tillgänglig.
- GNOME-TM: den här grenen har 249 granskade PO-rader (250 TM-enheter på grund av en pluralpost). Batchen lade till 80 enheter och uppdaterade en tidigare enhet efter lintjustering. TMX har pushats till `yeager/swedish-tm` main med commit `7735941ac2a44b4ee104a0e9027ebd64aeb4118a`; 250 TM-enheter verifierade. Gitleaks och `xmllint` godkända.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Filer

- Original PO: [evolution.gnome-51.sv.original.po](evolution.gnome-51.sv.original.po)
- Granskad arbetsfil: [evolution.gnome-51.sv.reviewed.po](evolution.gnome-51.sv.reviewed.po)
- Unified diff: [evolution.gnome-51.sv.review.diff](evolution.gnome-51.sv.review.diff)
- Senaste POT: [evolution.gnome-51.latest-2026-12-05.pot](evolution.gnome-51.latest-2026-12-05.pot)
- Källutdrag: [GSettings-schema](../source-cache/calendar-gschema.xml.in)
- Radmanifest: [row-review-progress.json](row-review-progress.json)
- Batch 2-validering: [validation-batch-2-2026-12-05.json](validation-batch-2-2026-12-05.json), [l10n-lint](l10n-lint-after-batch-2026-12-05.json), [strukturell jämförelse](structural-check-batch-2-2026-12-05.json)
- Stavningsundantag: [Hunspell-SV](hunspell-undantag-batch-2-2026-12-05.md)
