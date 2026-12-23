# MA Server – felsökning av adress och uppspelningsprotokoll

Granskade de åtta aktiva, tidigare tomma svenska nycklarna i Lokalise mot MA Server upstream `8f5a6a1211d2f43a35e28cb1ac06144e5dde911e`. Källkodskontexten i `controllers/config/strings.json` och `controllers/config/flows.py` bekräftar att det gäller felsökarens ändring av strömmens adress och protokoll.

Samtliga åtta översättningar skickades till Lokalise först efter kontroll av exakt källtext, tomt mål och `is_unverified=true`. Separat API-readback bekräftade exakt svensk måltext och `is_unverified=false` för alla åtta.

QA-resultat finns i `qa.json`; live-readback i `live-readback.json`; förvillkor i `precondition.json`; inskickade mål i `submitted.json`. `reviewed.sv.po` innehåller de granskade käll-/målparen.

Frontend-sammanhang kontrollerades också mot `music-assistant/frontend` commit `e3ae56f5c3184b53f92b90ed6cb59e06a33cc254`: `streams_saved` lades till i `TROUBLESHOOT_FIXED_STEP_IDS`, och `SetupFlowDialog.vue` visar serverns finish-stegs titel och beskrivning. Det bekräftar att `Sparat` och den granskade beskrivningen används som framgångsmeddelande i det nya felsökarflödet.
