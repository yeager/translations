# Homepage – svensk språkgranskning

Arbetsutkastet omfattar 967 nycklar i common.json. Utvecklingsgrenens engelska och svenska original jämfördes med underlaget vid revisionen i revision.json. Den tidigare granskningen omfattar 812 ändrade poster. Denna uppföljning rättar ytterligare 20 etiketter för överföringshastigheter utifrån widgetarnas användning av byte- och bithastighet.

sv-common.json är hela svenska arbetskatalogen. ledger.json redovisar ändringarna. rate-changes.json innehåller den senaste rättningen och källkontexten. prepare.py bygger katalogen från basunderlaget och verify.py kontrollerar ändringar och platshållare. full-qa.py verifierar samtliga nycklar och formatmarkörer och bygger catalog.po.

Msgfmt och l10n-lint passerade. L10n-lint rapporterade 0 fel och 0 varningar för 967 poster. Svlang, Hunspell, svensk FOSS-termbank och svenska översättningsminnen användes som stöd. Träffarna är förslag och kräver kontextuell bedömning. Gitleaks rapporterade 40 offentliga vädernycklar och inga oklassificerade träffar.

Tio widgettestfiler med 33 tester passerade med pnpm och Vitest. Ett separat i18next-test verifierade 967 resurser, de 20 etiketterna och två interpoleringar. En fullständig visuell granskning av gränssnittet återstår.

Ingen PR skickades. Projektets CONTRIBUTING.md kräver att en människa personligen granskar, verifierar och skickar bidrag och avvisar huvudsakligen AI-genererade PR:er. Oberoende mänsklig slutgranskning återstår.
