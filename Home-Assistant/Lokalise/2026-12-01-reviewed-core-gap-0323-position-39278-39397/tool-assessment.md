# Verktygsunderlag – batch 0323

- **svlang:** radvis skrivregelskoll av batchen; ändringsförslagen gav inga skrivregelfel och inga identifierade svengelska fall. Kvarvarande flaggor var källkodsvärden/termer i teknisk kontext.
- **hunspell-sv:** flaggade `HS-färg`, giltig svensk beteckning för HSV/HS-färgsystemet. Termen lades till i huvud- och utökad ordlista samt regressionstest. `Stegstorleken` undveks genom omformulering till `Stegstorlek`. Hunspell-sv hade 22 godkända tester; ordet verifierades mot båda ordböckerna. Ingen release gjordes.
- **swedish-foss-terminology:** användes som termstöd för Home Assistant/MQTT. Tekniska protokollvärden och kodidentifierare behölls där de utgör literalvärden.
- **swedish-tm:** Home Assistant-TMX uppdaterad retroaktivt för hela batchen, med skillnad mellan ändrade mål och granskade oförändrade mål samt spårbar rapportkälla.
- **Manuell QA:** 120/120 poster, 0 tomma, 0 pluralposter, 0 platshållaravvikelser och 0 `is_unverified=true`; samtliga 28 referensanvändningar har verifierad ägare efter synk.
