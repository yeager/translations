# ReactOS – svensk ping-granskning

[PR 9836](https://github.com/reactos/reactos/pull/9836) fick fyra språkjusteringar i sv-SE.rc på commit ae05bb3148c8b46bf2155a4f1e452575d8525d07. Kontrolltangenterna ska tryckas, inte skrivas. Ekosvarets status och TTL benämns tydligare.

changes.json visar före och efter. Msgfmt, l10n-lint, svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Fullständig Windows-byggnad kördes inte lokalt. Tidigare CI-loggar visade ett Chocolatey-fel vid LLVM-installation och kompileringsfel i vkd3d, utanför språkfilen.
