# Homepage – samlad svensk arbetskatalog

Källrevisionen är 8e5e8de0a5ee5942abf9ef3125ad2a91d59d4a6f på dev. Engelska och svenska originalfiler hämtades från denna revision och jämfördes med underlaget.

sv-common.json innehåller hela arbetskatalogen med 967 nycklar. ledger.json redovisar 821 skillnader mot originalet, inklusive de senare granskningarna av evcc, Prowlarr, mätvärden och räknare. verify.py återskapar katalogen från originalet och granskningsloggen och kontrollerar interpoleringarna.

full-qa.py bygger PO-filen och textunderlaget. Msgfmt, l10n-lint, svlang, Hunspell, Swedish FOSS Terminology och svenska översättningsminnen kördes på helkatalogen. L10n-lint gav 0 fel och 0 varningar. Stavnings- och termträffar omfattar även namn och facktermer och behöver bedömas i sitt sammanhang.

test.cjs verifierade alla 967 resurser med i18next utan språkåterfall samt en interpolering. Kör med sökvägen till en installerad Homepage-kopia som argument.

Ingen PR eller Crowdin-uppladdning gjordes. CONTRIBUTING.md kräver personlig mänsklig granskning och inlämning och avvisar huvudsakligen AI-genererade bidrag. Katalogen är ett AI-assisterat arbetsunderlag. Fullständig visuell kontroll av alla widgetar är ännu inte utförd.
