# PyPA – katalogkontroll

Weblate hade 4 263 poster, varav 4 218 redigerbara och 45 skrivskyddade. De skrivskyddade posterna består av bland annat kod, namn och exempeldata. De ingår i readonly.json och ändrades inte.

Kodliteral och RST-roller jämfördes för samtliga redigerbara poster. En träff gällde citattecken inuti RST-markering och var en felindikering vid manuell kontroll. Kontrollen bevisar inte att översättningarnas betydelse är korrekt.

Msgfmt rapporterade inga fel. l10n-lint rapporterade 0 fel och 156 varningar. Hunspell, svlang, svengelska, svenskt översättningsminne och svensk FOSS-terminologi kördes också. Rapporterna innehåller tekniska termer, kod och RST-markeringar som kan ge falska träffar. Fullständig manuell språkgranskning av alla 4 218 poster är inte utförd.
