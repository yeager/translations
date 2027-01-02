# Skrivskyddad återställning av fallback-listor

Signerad Debian-release: `aa30677b74fcabf37802a6be16bacf22febfac56755198cbb15d48648d5f2c7a`. Antalen är en rörlig kö-ögonblicksbild.

`ddtp_offline_fallback.signed_rows` gav 35 989 exakta källbundna utkast. Av dem hade 3 370 listmarkörer i den engelska källan; 471 var redan använda eller fanns i signerad svensk katalog. Av återstående 2 899 kunde **1 218** få listornas radbrytningar tillbaka utan ändrat ord- eller markörinnehåll. Skillnaden mot den tidigare siffran 2 826 beror på mättidpunkt och på att denna räkning avser just de aktuell signerade fallback-rader som `signed_rows` lämnar efter filtrering.

`ddtp_recover_fallback_lists.py` kräver exakt källhash, samma ordningsföljd och antal för listmarkörerna, samma kollapsade text före/efter formattering, och att befintlig `structure_issues` godkänner resultatet. Den avböjer saknade/extra/ändrade markörer och tvetydiga förstaradslistor. Den verifierar signerad release och utesluter redan använda källor och publicerad svensk MD5. Resultatet innehåller käll- och kandidathash samt releasehash och är **rådgivande lokala utkast**, inte QA- eller språkgranskade.

De första 50 Popcon-rankade resultaten finns i `DDTP-fallback-structured-advisory-002.json`. Språkkvaliteten i lokal fallback är varierande. Redan korttexterna visar fel som `Soloris` för Solaris och `kapslar` för pods; de 50 ska inte massaktiveras. Varje kandidat behöver fortsatt de fem verktygen, jämförelse mot exakt engelska samt oberoende granskning före eventuell befintlig insändningsgrind. Ingen DDTSS-skrivning har gjorts.

Test: `python3 -m unittest -q test_ddtp_recover_fallback_lists.py` (6 godkända). Reproducera ett rådgivande urval med `python3 ddtp_recover_fallback_lists.py --output NYTT_FILNAMN.json --limit 50`.
