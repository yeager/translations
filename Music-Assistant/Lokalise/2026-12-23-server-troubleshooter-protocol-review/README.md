# MA Server – felsökning av adress och uppspelningsprotokoll

Granskade de åtta aktiva, tidigare tomma svenska nycklarna i Lokalise mot MA Server upstream `8f5a6a1211d2f43a35e28cb1ac06144e5dde911e`. Källkodskontexten i `controllers/config/strings.json` och `controllers/config/flows.py` bekräftar att det gäller felsökarens ändring av strömmens adress och protokoll.

Samtliga åtta översättningar skickades till Lokalise först efter kontroll av exakt källtext, tomt mål och `is_unverified=true`. Separat API-readback bekräftade exakt svensk måltext och `is_unverified=false` för alla åtta.

QA-resultat finns i `qa.json`; live-readback i `live-readback.json`; förvillkor i `precondition.json`; inskickade mål i `submitted.json`. `reviewed.sv.po` innehåller de granskade käll-/målparen.
