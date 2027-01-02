# Strukturerad fallback, tredje gruppen

Tio Popcon-prioriterade paket granskades mot exakt engelsk text från signerad Debian-release. Slutlig översikt är `DDTP-fallback-structured-reviewed-003-v3.json`; femverktygsrapporten har 10/10 aktuella rader och inga lintfel. Malins oberoende hashbundna rapport `malin-independent-fallback-structured-003-v3.json` bedömer nio som likvärdiga och `amanda-client` som osäker.

Två konkreta betydelseproblem som Malin fann rättades före v3: `recursive-descent parsers` blev `rekursivt nedstigande syntaxanalysatorer`, och Icingas avisering om larm fick en formulering utan felvänd riktning. `amanda-client` har en lång, delvis felaktig ursprungskälla och kvarvarande numerisk/versalspecifik triage; den hålls utanför all köläggning tills en separat kontroll har avgjort innehållet.

De nio verifierade raderna extraherades oförändrade till `DDTP-fallback-structured-reviewed-003-v3-queue9.json`. Alla nio käll- och kandidathashar matchar Malins radvisa attest. Ny femverktygs-QA för den filtrerade filen gav 9/9 aktuella, noll lintfel och två rådgivande ordvarningar om `plugin` som förekommer i oförändrade paket-/literalnamn. Identifierartriage gav inga frågor. `ddtp_enqueue_structured.py` lade exakt dessa nio i lokal `model_pending` den 2 januari 2027.

Modellens separata semantiska jämförelse och senare live-förhandskontroller återstår. **Inga DDTSS-skrivningar eller kontogodkännanden har gjorts här.**
