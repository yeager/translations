# MusaCAD fasningsmeddelanden

Granskning av källkodens rapportering för fasning visade att talen anger antal och att hörn intill bågar lämnas oförändrade. Tre inledande korrigeringar följdes av en granskning av alla 18 böjningsvarianter. De 18 slutliga texterna skrevs i Weblate och återlästes. Qt-platshållarna %1–%3 bevarades.

Datumsträngen m/d/yyyy h:mm lämnades oförändrad eftersom den används som formatkod för kalkylbladsdata. Flatpak-meddelandet korrigerades så att det syftar på det konfigurerade undantaget.

msgfmt, svlang, hunspell-sv, l10n-lint, terminologibank och svenska översättningsminnen kontrollerades. Lint gav noll fel och noll varningar för de 18 slutliga texterna. Minnesmatchning gav inga exakta träffar. Kontrollen omfattar dessa meddelanden, inte hela applikationens språkgranskning.
