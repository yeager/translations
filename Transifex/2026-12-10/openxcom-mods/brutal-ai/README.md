# OpenXcom Mods — Brutal AI svenskgranskning

- Resurs: `o:openxcom:p:openxcom-mods:r:brutal-ai`
- Radvis granskade: 118 av 118.
- 115 tidigare tomma måltexter kompletterades; de 3 befintliga översättningarna behölls.
- Alla 118 måltexter lästes tillbaka från Transifex API och stämmer exakt.
- API:t avvisade uppdatering av granskningsflaggorna med HTTP 403. Kontot kan översätta men saknar granskarbehörighet för resursen; 0 av 118 rader har därför Transifex-flaggan `reviewed`.
- TMX innehåller 113 unika engelsk-svenska par. Identiska par har slagits samman, och samtliga 118 Transifex-strängs-ID:n finns kvar som metadata.
- Bevarade formatteringsmarkörer och källkodstoken, inklusive `{ALT}`, `{NEWLINE}`, `Sqrt(T.Accuracy)*3` och `terrainMeleeExtended`.
- Återanvände OpenXcoms svenska speltermer för bland annat `Träffsäkerhet`, `Förbered granat`, `Rörelsekänslig granat` och `Vapenplattform`.
- Källkodens innebörd kontrollerades för `Default Remain Autocombat`: inställningen gäller övriga enheter utöver spelarenheter, fientliga enheter och neutrala enheter.
- QA: `msgfmt` godkände 118 översatta meddelanden; `svlang` hittade inga skrivregelfel eller anglicismer; `l10n-lint` hittade inga problem.
- Hunspell markerade fem spelrelaterade sammansättningar som okända: `förstörbarhet`, `kasthastighet`, `utrustningsfasen`, `hangartyp` och `hangartyper`. De har granskats i sammanhang och är korrekta svenska sammansättningar; de lades inte till i ordlistan utan separat verktygsändring.
- Källfilen innehöll stavfelen `consideres`, `it's`, `largests` och `consumation`; betydelsen återges på korrekt svenska.

Filerna `readback.json`, `api-summary.json`, `qa-report.json` och `final-audit.json` innehåller maskinläsbara kvitton. `brutal-ai-reviewed.sv.po` är en PO-export med strängnycklar som kontext.
