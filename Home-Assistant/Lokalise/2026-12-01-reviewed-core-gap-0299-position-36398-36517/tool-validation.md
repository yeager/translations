# Verktygs- och formatkontroll – batch 0299

- `svlang skrivregler`: inga skrivregelsträffar i de 120 svenska måltexterna.
- `svlang svengelska`: inga anglicismträffar.
- Hunspell flaggade sammansättningen `säkerhetskopieringsfas`; den lades till i `hunspell-sv` med dess vanliga böjningsformer och regressionstäckning. Isofs skrivråd stöder hopskrivna sammansättningar; efter uppdateringen godkänner båda ordböckerna grundform, versalform och böjningar. Hunspell flaggar också engelska kodord och URL-fragment (`button`, `closed`, `command`, `entity`, `number`, `optimistic`, `template`, `templating`, `topic`, `value`); de förekommer enbart i kodexempel och källankare.
- Platshållare: 0 avvikelser i 120 mål; nyckelreferenser: 24/24 live-matchade.
- Lokalise: 120/120 mål API-lästes tillbaka; 22 ändrades; alla 120 har `is_unverified=false`. Sättning av `is_reviewed=true` returnerade 403 (`No permission to update translation status`) och flaggan förblev oförändrad.
- TMX: Home Assistant Core-valideraren godkände 64 432 TU, 1 183 legacy key-ID och 63 249 Lokalise-ID; 23 TMX-filer finns direkt i reporoten och 0 i undermappar.
- `hunspell-sv`: båda ordböckerna godkände `säkerhetskopieringsfas` med fem relevanta former; testsviten passerade 22/22. Ingen paketrelease skapades.
