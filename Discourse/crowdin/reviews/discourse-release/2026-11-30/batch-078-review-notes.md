# Discourse Core `release` — batch 078

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Före arbetet hämtades alla 30 aktuella källtexter, kontexter och svenska måltexter via API. En rad hade ett exakt Crowdin-TM-förslag. Relaterade etiketter i granskningskön hämtades separat för att säkerställa samma svenska ordval.

## Resultat

- Granskade 30 strängar om inkommande e-post, DSA-rapportering, API-fel, revisioner, kategoribehörighet, Google OAuth, AWS SNS/SES, företag, granskningskö, nästlade svar, kategoritaggar, mobilnavigering och admin-sökord.
- Skickade 29 nya förslag. Behöll TM-förslaget `webbplats` för det motsvarande dolda admin-sökordet efter manuell kontroll.
- Alla 30 måltexter lästes tillbaka och verifierades. Filens 2 310 godkännanden var oförändrade; inget förslag godkändes.
- Core `release`: 13 486 → 13 515 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 83 350 → 83 878 av 145 569. QA: 12 810 → 12 826 passerade; 690 → 703 misslyckade. Dubblettvarningarna är Crowdin-förslag, inte approvals.

## Granskning och validering

Översättningen av Digital Services Act följer EU:s officiella svenska term `förordningen om digitala tjänster (DSA)`. `gemenskapsregler`, `personliga meddelanden`, `granskningskön`, `ämne`, `inlägg`, `utmärkelse` och `insticksmodul` följer projektets terminologi. De relaterade gränssnittsetiketterna `Ja`, `Problem bekräftat` och `Inget problem hittades` kontrollerades via aktuella Crowdin-strängar; den exakta TM-formen `Ja` behölls i relaterad referens.

HTML-taggar/attribut och URL:er, `%{base_path}`, DSA/Google `{{setting:…}}`-markörer, AWS ARN-exemplet, `aws_sns_topic_arn_allowlist`, `/categories`, `trust_level_0`, `robots.txt` och `Discourse Connect` bevarades. Parenteser, platshållare och gränssnittets stora/små bokstäver kontrollerades.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, Crowdin QA och egna markup-/URL-/platshållar-/parentes-/trippelbokstavskontroller kördes. Lokala kontroller passerade utan fel. De 13 Crowdin-stavningsflaggorna gäller DSA/API/JSON/OAuth2, Discourse, AWS/ARN/SNS/SES, `granskningskön`, `efterhand`, `kategoritagg`, `tystning` och `flikrad`; samtliga granskades manuellt. Hunspell markerar även produktnamn, tekniska attribut och ARN-exemplet. Inga format- eller parentesfel återstod.

EU:s terminologi: [EUR-Lex, förordning (EU) 2022/2065](https://eur-lex.europa.eu/legal-content/SV/TXT/?uri=CELEX%3A32022R2065).

## Underlag

Källsnapshot, relaterade Crowdin-strängar, granskad PO/POT, diff, Crowdin QA före/efter, API-kvitton, verifierad återläsning, godkännandelistor, Hunspell-utdata och valideringsloggar ligger i den här katalogen. Progress efter batchen finns också i `original/batches/discourse-release-current-20261130/progress-after-batch-078.json`.
