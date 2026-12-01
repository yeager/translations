# Verktygsunderlag – batch 0326

- **svlang:** `skrivregler` och `svengelska` kördes på batchens 120 API-lästa svenska mål; inga träffar.
- **hunspell-sv:** flaggade inga vanliga svenska ord efter uppdateringen. Övriga träffar är källkodsvärden/identifierare (`available`, `unknown`, `state`, `subdir` m.fl.) samt fragmenten `-tillstånd.` och `öknings-`. `TOTP` och `TOTP-hemlighet` var verkliga lexikonluckor; akronymen och singular-/pluralformerna lades till i båda ordböckerna och regressionstesterna. 22 tester passerade.
- **swedish-foss-terminology:** kontrollerade bland annat `Payload` → `Nyttolast`, `Topic` → `Ämne`, `shared secret` → `Delad hemlighet` och `subdirectory` → `Underkatalog`; förslagen prövades mot respektive UI-/protokollkontext.
- **swedish-tm:** den gamla MQTT-översättningen `Nyttolasten att utlösa på.` var felaktig. Den aktiva legacy-nyckeln och aktuell nyckel har nu samma granskade svenska. Ett inaktuellt TMX-mål för TOTP-referensen rättades retroaktivt mot dess aktuella Lokalise-ägare (`delade hemligheten`).
- **Format och API:** 120/120 poster återlästa; 0 tomma, 0 pluralposter, 0 platshållaravvikelser och 0 `is_unverified=true`. TMX/XML och provenance kontrollerades separat.
