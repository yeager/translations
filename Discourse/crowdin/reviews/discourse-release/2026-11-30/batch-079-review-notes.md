# Discourse Core `release` — batch 079

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Före arbetet hämtades 30 aktuella källtexter, kontexter och svenska måltexter via API. Två strängar hade Crowdin-TM-förslag; en behölls och den andra fick ett nytt, rättat alternativ.

## Resultat

- Granskade admin-sökord för språk, logotyper och gemenskapsinformation; sökfel; DSA-motiveringar; automatiska modereringsmeddelanden; avvisningsmejl för avstängda användare och meddelanden om tystning.
- Skickade 28 nya förslag och ett alternativ till TM-träffen `primär logotyp`; `huvudlogotyp` skickades eftersom `primär logotyp` är felaktigt särskrivet. Crowdin-TM-formen `forumets namn` granskades och behölls.
- Alla 30 texter lästes tillbaka och verifierades. Filens 2 310 godkännanden var oförändrade; inget förslag godkändes.
- Core `release`: 13 515 → 13 543 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 83 878 → 84 217 av 145 569. QA: 12 826 → 12 852 passerade; 703 → 705 misslyckade. Crowdin rapporterade 30 dubblettförslag, inte approvals.

## Granskning och validering

Terminologin `regel för gemenskapen`, `riktlinjer för gemenskapen`, `inlägg`, `personligt meddelande`, `personal`, `moderator` och `tystas` följer sammanhanget och tidigare batcher. Alla `%{…}`-platshållare, Markdown-länkar och mål, `**fetstil**`, styckeindelning, e-postprefixets hakparenteser, `--`-avgränsaren och tidszonsvärdet `UTC` bevarades. Admin-sökordens `|`-separator kontrollerades; ingen rad innehåller tre identiska bokstäver i följd.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, Crowdin QA och egna HTML-/Markdown-/länk-/platshållar-/radbrytnings-/separator-/bokstavskontroller kördes. Lokala kontroller passerade utan fel. De två Crowdin-stavningsflaggorna gäller `appläge` och `tystning`, manuellt bedömda som rimliga svenska former. Hunspell flaggar bland annat orddelar som förekommer i Markdown-platshållare; de granskades manuellt.

## Underlag

Källsnapshot, granskad PO/POT, diff, Crowdin QA före/efter, API-kvitton, verifierad återläsning, godkännandelistor, Hunspell-utdata och valideringsloggar finns i katalogen. Progress efter batchen finns också i `original/batches/discourse-release-current-20261130/progress-after-batch-079.json`.
