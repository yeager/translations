# Nextcloud Gestion — pågående radgranskning

360/1 039 rader radgranskade den 2026-12-13 i sex batcher. 22 korrigeringar skickades till Transifex och verifierades genom API-readback. Senaste API-avstämningen omfattar hela resursen: 0 saknade ID:n, 0 skillnader i de granskade källorna eller målen och 0 tomma granskade mål. Reviewerflaggor ändrades inte.

Batch 6 täckte 60 rader (301–360) med valuta-, DataTables- och Qonto-terminologi. Sex mål korrigerades. `msgfmt --check --check-format`, `svlang skrivregler` och `svlang svengelska` passerade. `l10n-lint` gav två gränsnotiser för platshållaren `{max}`; `svlang natural` markerade en lång sträng som innehåller platshållare och formatkoder. Hunspell använde ordlistan i `hunspell-sv`; `rial` och `kwacha` har lagts till som verifierade valutatermer. Övriga träffar är platshållare, enheter och produkt-/valutanamn.

Nextclouds samlade TMX är uppdaterad och verifierad på GitHub. Fortsätt från rad 361; resursen är inte färdig.
