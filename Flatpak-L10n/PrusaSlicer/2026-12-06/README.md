# PrusaSlicer: kontroll av svensk l10n-status

Kontrollerat mot `prusa3d/PrusaSlicer` på `master` den 2026-12-06.

## Resultat

Upstream har en aktuell huvudkatalogmall `resources/localization/PrusaSlicer.pot` med 2 890 aktiva poster. Ingen `resources/localization/sv/PrusaSlicer_sv.po` eller annan svensk katalog för själva PrusaSlicer-gränssnittet finns i upstreams lokaliseringskatalog. Därför finns ännu ingen svensk huvudkatalog att radgranska eller skicka in.

Repositoryt innehåller däremot `resources/localization/wx_locale/sv.po`. Den katalogen identifierar sig som wxWidgets 3.1 och har POT-datum 2017-05-21 och PO-revisionsdatum 2014-02-23. Den innehåller 2 223 poster: 2 097 översatta, 106 fuzzy, 20 tomma och 332 obsolete. Detta är wxWidgets beroendets systemdialoger, inte PrusaSlicers egen programtext; den lämnas orörd här.

Katalogerna i denna mapp är byte-för-byte jämförda med aktuella raw-filer från upstream. `PrusaSlicer_sv.po` i tidigare arbetsmaterial var endast en 14-byte `404: Not Found`-felsida och har inte använts som översättning.

## Nästa steg

Skapa svensk huvudkatalog från den aktuella POT-filen, prioritera användargränssnittet och dess 3D-utskriftsterminologi, och kontrollera med PrusaSlicer-underhållarna hur en ny locale ska läggas till och vem som kan underhålla den. Skicka inte wxWidgets-katalogen som PrusaSlicer-översättning.

## Källor

- [PrusaSlicer localization directory](https://github.com/prusa3d/PrusaSlicer/tree/master/resources/localization)
- [PrusaSlicer localization POT](https://github.com/prusa3d/PrusaSlicer/blob/master/resources/localization/PrusaSlicer.pot)
- [PrusaSlicer locale list](https://github.com/prusa3d/PrusaSlicer/blob/master/resources/localization/list.txt)
- [PrusaSlicer releases](https://github.com/prusa3d/PrusaSlicer/releases)
- [Official localization guide](https://github.com/prusa3d/PrusaSlicer/wiki/Localization-guide)
