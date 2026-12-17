# Stavnings- och verktygsundantag, batch 003

- `OpenProject`: produktnamn, ska behålla engelsk stavning.
- `utlösartyper`: korrekt sammansättning av utlösare + typer; Hunspell känner inte igen den sammansatta formen.
- `Datum- och tidsformat`: korrekt svensk samordnad sammansättning; Hunspell flaggar det avstavade förstaledet `Datum-` isolerat.
- `Avatartext`, `Avatartyp`: korta gränssnittsetiketter/sammansättningar; Hunspell-ordlistan känner inte igen dem, men formerna är begripliga och följer svensk sammansättningsbildning.
- l10n-lint varnar för identiska pluralformer av `job` → `jobb`; detta är korrekt svenska eftersom substantivet `jobb` har samma form i singular och plural.

Undantagen har granskats manuellt. Inga verkliga stavfel lämnades kvar.
