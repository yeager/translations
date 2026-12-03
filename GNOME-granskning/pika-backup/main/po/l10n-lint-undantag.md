# Dokumenterade l10n-lint-anmärkningar — Pika Backup main/po

Körning: `l10n-lint --language sv --reference <latest POT> --max-warnings 20`. Resultat: 595 poster, 0 fel, 14 varningar. Ingen `--gtk`-kontroll användes.

- **14 `end-stop-mismatch`:** Översättningen avslutar en fullständig svensk mening med punkt medan den engelska källan saknar slutpunkt. Punkten behålls för korrekt svensk interpunktion. Det gäller hjälpsatser, varningar, felmeddelanden och instruktioner, bland annat säkerhetskopiering, lösenord, schemaläggning och inställning av lagringsplats.
- **Informationsnivå `boundary-character-mismatch` för acceleratorer:** GNOME acceleratormarkören `_` har behållits men flyttats till en annan bokstav när svensk knapptext kräver det. Egen kontroll bekräftar samma antal markörer; inga `_ä`, `_å` eller `_ö` förekommer.
- **`source-equals-translation`:** `Small Mammal Collective` är ett egennamn och lämnas oförändrat.
- **Interpunktion i översättningen av Pika-namnet:** Kolonet i källans uppräkning är bevarat; övrig svensk meningsbyggnad har anpassats.
