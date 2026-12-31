# Homepage – svensk språkgranskning mot källkod

Utvecklingsgrenen granskades vid revisionen i source-evidence.json. Grundfilerna för engelska och svenska jämfördes med arbetskopian. 56 etiketter förtydligades utifrån widgetarnas användning av värdena. Exempel är effekt i evcc, DNS-svar i Technitium, hastigheter och antal slutförda torrenthämtningar.

changes.json visar ändringarna. ledger.json och sv-common.json innehåller hela arbetsutkastet. verify.py kontrollerar alla 967 nycklar och platshållare.

Msgfmt och l10n-lint passerade utan fel eller varningar för de 56 ändringarna. Svlang, Hunspell, termbanken och svenska översättningsminnen användes som stöd. Hunspell markerade Näteleffekt och NXDOMAIN. Gitleaks-träffarna klassificerades som offentliga vädernycklar.

Utkastet är AI-assisterat. Homepage avvisar agentinskickade och huvudsakligen AI-genererade PR:er enligt CONTRIBUTING.md och AGENTS.md. Ingen inlämning gjordes. Oberoende mänsklig granskning och gränssnittstest återstår.
