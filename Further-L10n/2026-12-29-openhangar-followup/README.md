# OpenHangar – svensk uppföljning

Weblate hade 4 050 översatta poster och inga fuzzy-poster vid kontrollen. Den hämtade källmallen innehöll 3 917 aktuella poster, samtliga med motsvarighet i katalogen. Skillnaden omfattar 133 äldre katalogposter. Efter tidigare kontexträttningar återstod 22 Weblate-varningar.

En riktad granskning av källkod och svenska formuleringar gav tre ändringar om service, e-postprofilering och besöksstatistik. Weblate accepterade alla tre och återläsning bekräftade måltexterna. Se openhangar-followup-audit.json och delta/sv.po.

Formatkontroll, l10n-lint, svlang, hunspell och termbanken användes. Deltats l10n-lint gav noll fel och en varning om ”för” i ett gränssnittsnamn. Platshållaren %(item)s och sammansättningen hangarprofil gav språkverktygsutslag. Kontrollerna bevisar inte fullständig semantisk kvalitet.
