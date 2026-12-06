# Genius hjälp — master — svenska (granskning pågår)

- GNOME-katalog: [Genius help](https://l10n.gnome.org/vertimus/genius/master/help/sv/)
- Senaste POT hämtad på nytt 2026-12-06 00:29 UTC; 2 466 aktiva poster. Senast ändrad 2026-12-01 09:12:54 UTC. SHA-256: `ea3137043d39fea437c05785ea5525e18a56724716583482f0f04d610e3a71ae`.
- Aktuell svensk PO enligt aktivitetssidan: 2 465 översatta · 1 fuzzy · 0 oöversatta. Senaste uppladdning: Anders Jonsson, 2026-12-01, åtgärd 307052; den arkiverade sammanslagna förhandsvisningen var 2 466/0/0.
- Källgren `master`: commit [`cd4f69c499c3e5714b6d01a23403fbf4df912747](https://gitlab.gnome.org/GNOME/genius/-/commit/cd4f69c499c3e5714b6d01a23403fbf4df912747). Källfilerna `genius.xml` och `legal.xml` hämtades på nytt; deras SHA-256-värden matchar tidigare snapshots.

## Granskningsläge

Granskade **73 av 2 466** katalogposter; **2 393 återstår**. Batch 3 omfattade posterna 51–75: 19 användarsynliga översättningar radgranskades, 15 rättades och 4 lämnades oförändrade. Sex prompt-/kodexempel kontrollerades och lämnades exakt oförändrade. Kumulativt har **44 katalogposter ändrats**.

Batch 3 rättar bland annat uttryck om arbetsytan, konsolen, GEL, filinläsning, programhantering och menyinstruktioner. `load`, `ls` och `cd` bevaras som kommandon. Översättningsbara metavariabler som `FunctionName`, `directory` och sökvägsdelen i `path/to/program.gel` översätts; syntaktiska identifierare bevaras. Alla 15 befintliga Genius-TM-träffar granskades manuellt. Se [terminologilistan](../../../TERMINOLOGI.md).

Katalogen är **inte färdiggranskad** och har inte skickats till Damned Lies. Den får därför inget klar-X.

## Validering

- POT/PO-nycklar: alla 2 466 aktiva nycklar matchar. Lokal arbetsfil: 2 466 översatta, 0 fuzzy, 0 oöversatta.
- Egen kontroll av markuptaggar och printf-platshållare i batchen: inga avvikelser.
- `l10n-lint --language sv`: 0 fel, 53 varningar (52 i föregående batch). Den enda nya varningen gäller att källan nämner både menykommandot och verktygsfältsknappen `Run`; båda har den korrekta svenska etiketten `Kör`, så upprepningen är avsiktlig. Övriga varningar är tidigare kända. `--gtk` användes inte.
- Hunspell kördes med systemets `sv_SE`-ordlista på de nya formuleringarna; inga okända ord återstod efter att kod och filnamnsplatshållare uteslutits. Inga nya undantag behövdes.
- `msgfmt --check` körs först när hela katalogen är radgranskad, enligt instruktion.

## GNOME-TM

Batch 3 verifierade 19 användarsynliga käll-/målpar. Alla 15 ändrade par fanns redan i Genius-gruppen och skrevs över med den granskade svenska texten; inga nya TM-enheter eller saknade par återstår. TMX: 309 969 TUs, 163 545 unika EN–SV-par, 2 423 Genius-enheter. SHA-256: `ed5abdf54d0bad9d82d4940625f1a5891515a1ad526529bcd9f3fa665ec63670`. Uppdateringen är pushad till `main` och verifierad på GitHub: [`c595037bbe5353a4e1459ec506cf6a219d7fa38e`](https://github.com/yeager/swedish-tm/commit/c595037bbe5353a4e1459ec506cf6a219d7fa38e).

## Filer

- [Basfil före lokal granskning](genius.master.help.sv.original.po)
- [Granskad arbetsfil](genius.master.help.sv.reviewed.po)
- [Unified diff](genius.master.help.sv.review.diff)
- [Batch 1-rapport](batch-2026-12-06/report.json)
- [Batch 2-rapport](batch-2026-12-06/report-part-2.json)
- [Batch 3-rapport](batch-2026-12-06/report-part-3.json)
- [Batch 3 radgranskning](batch-2026-12-06/row-review-part-3.json)
- [Batch 3 rättelser](batch-2026-12-06/reviewed-changes-part-3.json)
- [Senaste POT/PO, aktivitetssida, upstream-status och källfiler](batch-2026-12-06/live-check-002/)
