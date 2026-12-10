# CjBlog svensk översättning

**Radgranskningen är klar.** Alla 847 strängar i de tre svenska Transifex-resurserna har granskats. Den färska API-avstämningen den 10 december 2026 bekräftar 847/847 översatta strängar, 0 tomma mål och exakt överensstämmelse mellan aktuella API-värden och den sammanslagna granskade PO-filen. Inga nya ID:n eller ologgade ändringar hittades.

## Resurser

- Administration Language: 469/469
- Administration Menu Language: 48/48
- Front-end Language: 330/330

API:t rapporterar `reviewed=false` och `proofread=false` för alla rader. Granskningsbesluten och readback-kvittona finns i backupen.

## Kvalitetskontroller

- `msgfmt --check` passerar för den sammanslagna katalogen.
- Batch 011 omfattade de sista 59 front-end-raderna; API-readback verifierades.
- `l10n-lint`: 0 fel och 0 varningar.
- `svlang` skrivregler och svengelska: 0 träffar i batch 011.
- `hunspell-sv`: 0 okända ord i batch 011.
- Tidigare batchar kontrollerades också med `l10n-lint`, `svlang`, Hunspell och termbanken.

## Rapporterade källfel

- [Issue #25](https://github.com/shondalai/cjblog/issues/25): `Bagde` → `Badge`.
- [Issue #26](https://github.com/shondalai/cjblog/issues/26): `orignal` och `displated`.
- [Issue #27](https://github.com/shondalai/cjblog/issues/27): dubbla punkter i migrationsmeddelandet.
- [Issue #28](https://github.com/shondalai/cjblog/issues/28): grammatikfel i kategoritexter.
- [Issue #29](https://github.com/shondalai/cjblog/issues/29): `Recieved` och felaktig artikeltext.
- [Issue #30](https://github.com/shondalai/cjblog/issues/30): upprepad interpunktion i sex källsträngar.
- [Issue #31](https://github.com/shondalai/cjblog/issues/31): felaktig källtext för ogillande av artikel och dubblerat “with us”.

## Backupfiler

- `cjblog-reviewed-all-847.sv.po`: komplett granskad katalog.
- `front-end-batch-011.json`: radbeslut och API-readback för de sista 59 raderna.
- `final-audit.json` och `front-end-progress.json`: granskningsstatus.
- `cjblog-live-source-translation-verification-20261210.json`: senaste API-data med källor och mål, jämförd mot PO-filen.
- Övriga batch-JSON- och PO-filer: granskningsunderlag för tidigare batchar.
