# Hunspell-undantag — GNOME Text Editor, 2026-12-04

`hunspell -d sv_SE -l` kördes på samtliga fyra granskade kataloger. Alla okända token kontrollerades manuellt. Inga felstavningar återstår.

## Gränssnitt (`main/po`, `gnome-51/po`)

- `Indragstyp`, `Indragsbredd`, `Utkastsändringarna`, `radbrytas`, `Radbryt`, `tabb` och `Tabb` är korrekta svenska UI-termer, böjningar eller sammansättningar.
- `LF` och `CR` är radslutsidentifierare som ska stå oförändrade.

## Hjälpdokumentation (`main/help`, `gnome-51/help`)

- `Hergert`, `Fionn` och `Kelleher` är personnamn i erkännanden.
- `programdatakatalogen`, `flatpak-mapp` och `namnlisten` är korrekta sammansättningar/böjningar.
- `Escape` är namnet på en tangent; `Erkännande-DelaLika` och `Unported` förekommer i licens-/erkännandetext.

Acceleratorfragment som uppstår när Hunspell delar upp understrukna menyer har jämförts med de fullständiga strängarna. Alla faktiska acceleratorbokstäver är ASCII; `_å`, `_ä` och `_ö` förekommer inte.
