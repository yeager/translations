# Granskningsstatus

Antal avser lokala ögonblicksbilder. Språkligt lästa rader räknas separat från maskinkontroller. Publiceringsstatus avser registrerade återläsningar, inte en ny fullständig synkronisering.

| Projekt | Rader | Språkligt lästa | Återlästa ändringar | Redan på plats | Övriga publiceringsstatusar |
|---|---:|---:|---:|---:|---|
| cooktrace | 3636 | 3635 | 3361 | 2 | readback-unavailable 7 |
| lxd | 1519 | 1519 | 0 | 0 | blocked 1382 |
| muos | 4510 | 4510 | 3854 | 0 | source-changed 1 |
| open-web-calendar | 575 | 575 | 411 | 27 | changed 4, read-only 23 |
| openatv | 9101 | 9101 | 2419 | 0 | — |
| pokemon-studio | 2108 | 2108 | 18 | 9 | — |
| rebel-toolbox | 30525 | 15539 | 4813 | 4 | blocked-403 1, changed 69, proposed 2164, readback-mismatch 1 |
| scribus | 7678 | 7616 | 0 | 0 | blocked 2977 |
| trail-sense | 2205 | 2142 | 206 | 0 | blocked 191, read-only 2 |

## Komponenter

- cooktrace/app — 3635/3636 språkligt lästa, publicering {'verified': 3361, 'readback-unavailable': 7, 'already-present': 2}
- cooktrace/glossary — 0/0 språkligt lästa, publicering {}
- lxd/lxd — 1519/1519 språkligt lästa, publicering {'blocked': 1382}
- muos/mux — 4510/4510 språkligt lästa, publicering {'verified': 3854, 'source-changed': 1}
- open-web-calendar/about-page-about-html — 9/9 språkligt lästa, publicering {'verified': 9}
- open-web-calendar/calendar — 62/62 språkligt lästa, publicering {'verified': 5, 'already-present': 1}
- open-web-calendar/common-translations — 6/6 språkligt lästa, publicering {'changed': 1, 'already-present': 5}
- open-web-calendar/configuration-page-index-html — 116/116 språkligt lästa, publicering {'verified': 111, 'already-present': 5}
- open-web-calendar/documentation-api — 63/63 språkligt lästa, publicering {'verified': 54, 'already-present': 1, 'read-only': 4, 'changed': 2}
- open-web-calendar/documentation-common-translations — 100/100 språkligt lästa, publicering {'verified': 51, 'already-present': 2, 'read-only': 2}
- open-web-calendar/documentation-contributing — 37/37 språkligt lästa, publicering {'verified': 36, 'already-present': 1}
- open-web-calendar/documentation-hosted-version — 7/7 språkligt lästa, publicering {'verified': 4, 'already-present': 3}
- open-web-calendar/documentation-index — 7/7 språkligt lästa, publicering {'verified': 6}
- open-web-calendar/documentation-privacy-policy — 6/6 språkligt lästa, publicering {'verified': 6}
- open-web-calendar/documentation-self-hosting-and-deployment — 29/29 språkligt lästa, publicering {'verified': 20, 'read-only': 6, 'already-present': 2, 'changed': 1}
- open-web-calendar/documentation-server-configuration — 103/103 språkligt lästa, publicering {'verified': 86, 'read-only': 10, 'already-present': 7}
- open-web-calendar/documentation-templates — 30/30 språkligt lästa, publicering {'verified': 23, 'read-only': 1}
- openatv/enigma2-7-0-po — 8576/8576 språkligt lästa, publicering {'verified': 2255}
- openatv/metrixhd — 525/525 språkligt lästa, publicering {'verified': 164}
- pokemon-studio/pokemon-studio — 2108/2108 språkligt lästa, publicering {'already-present': 9, 'verified': 18}
- rebel-toolbox/rebel-documentation — 12435/16154 språkligt lästa, publicering {'verified': 1466, 'readback-mismatch': 1, 'proposed': 2164, 'changed': 1, 'blocked-403': 1}
- rebel-toolbox/rebel-editor — 3104/3104 språkligt lästa, publicering {'verified': 2657, 'changed': 68, 'already-present': 4}
- rebel-toolbox/rebel-engine-api — 0/11267 språkligt lästa, publicering {'verified': 690}
- scribus/scribus-development — 7616/7678 språkligt lästa, publicering {'blocked': 2977}
- trail-sense/trail-sense-android — 1934/1957 språkligt lästa, publicering {'read-only': 1, 'blocked': 191}
- trail-sense/trail-sense-store-metadata — 146/148 språkligt lästa, publicering {'verified': 145, 'read-only': 1}
- trail-sense/trail-sense-user-guide — 62/100 språkligt lästa, publicering {'verified': 61}

Maskinbaserade utkast och PO-poster med fuzzy-status behöver fortsatt kontroll. Weblate-lås och krav på förslag eller röstning respekteras. Ändrade källor behöver granskas på nytt.
