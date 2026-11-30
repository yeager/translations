# Discourse Core `release` — batch 077

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Före arbetet hämtades alla 30 aktuella källtexter, kontexter och svenska måltexter via API. Två strängar hade maskinella Crowdin-TM-förslag. `swedish-tm` gav en exakt träff (`Password` → `Lösenord`), som manuellt kontrollerades och behölls.

## Resultat

- Granskade 30 strängar: statusmeddelanden, kategoriinläsning, viskningsinlägg, OAuth-loggning, syntaxmarkering, användarprofiler och närvaro, förtroendenivågrupper, registrering, utmärkelser, personliga meddelanden, säkra uppladdningar, taggar och mobila kategorisidor.
- Skickade 28 nya förslag och en manuellt granskad rättelse av en TM-träff. Behöll det exakta fältordet `Lösenord`. Rättelsen för pushnotistexten använder projekttermen `personligt meddelande` och bättre svensk ordföljd.
- Crowdin nekade borttagning av den felaktiga, ogranskade TM-träffen med HTTP 403. Inget raderades; det granskade alternativet skickades som ett separat förslag och båda texterna finns nu tillgängliga för korrekturläsaren.
- Alla 30 måltexter lästes tillbaka och verifierades. Filens 2 310 godkännanden var oförändrade; inget förslag godkändes.
- Core `release`: 13 458 → 13 486 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 82 836 → 83 350 av 145 569. QA: 12 787 → 12 810 passerade; 685 → 690 misslyckade. De 30 dubblettvarningarna är Crowdin-förslag, inte approvals.

## Granskning och validering

Discourse-termerna `förtroendenivå`, `personligt meddelande`, `ämne`, `inlägg`, `viskningsinlägg` och `utmärkelse` användes konsekvent med sammanhanget. HTML-taggar och attribut, länkar, `/categories`, `%{base_path}`, `%{username}`, `%{topic}`, `%{site_title}`, `trust_level_0`, `robots.txt`, `Discourse Connect`, OAuth2 och terminologins versaler bevarades. Plustecknet och parenteserna i emoji-statusen bevarades. Högst två lika bokstäver i följd kontrollerades.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och Crowdin QA kördes. Lokala kontroller passerade utan fel. Crowdin QA:s fem stavningsflaggor gäller OAuth2, den etablerade formen `gillningar`, robots.txt, ZIP-filer och produktnamnet Discourse Connect. Hunspell flaggar tekniska HTML-/URL-/platshållarvärden, produktnamn och `gillningar`; de granskades manuellt. Crowdin rapporterade också 30 dubblettförslag. Inga fel på markup, parenteser, platshållare eller format återstod. Kommandona `hunspell-sv`, `swedish-foss-terminology` och `sweden-tm` finns inte installerade i miljön; Hunspell med svensk sv_SE-ordlista, `l10n-lint`-glossary och det lokala svenska TMX-arkivet användes.

## Underlag

Källsnapshot, granskad PO/POT, diff, Crowdin QA före/efter, API-kvitton, felkvitto för nekad TM-borttagning, verifierad återläsning, godkännandelistor, Hunspell-utdata och valideringsloggar ligger i den här katalogen. Progress efter batchen finns också i `original/batches/discourse-release-current-20261130/progress-after-batch-077.json`.
