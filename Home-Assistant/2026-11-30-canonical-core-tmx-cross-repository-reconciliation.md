# Home Assistant Core TMX-avstämning

Granskningsdagen 2026-11-30 gav två olika kanoniska TMX-filer. translations-backupen innehöll 64 467 enheter och swedish-tm-filen 60 539. De jämfördes per Lokalise-ID, källnyckel och svensk text; 70 TUID-matchade segment hade olika måltext. Alla 70 verifierades mot aktuell Lokalise-API: 62 överensstämde med translations-backupen och åtta med swedish-tm. De åtta live-värdena användes.

Swedish-tm innehöll dessutom 21 aktuella Lokalise-nyckel-ID:n som saknades i backupens fil; dessa lades till efter att nyckel och text verifierats live. Ytterligare 37 äldre TUID-rader hade samma källnyckel och nyckel-ID som en nyare rad i backupen och lades inte till som dubbletter. Batch 213:s 36 API-återlästa värden inkluderades också.

Den kanoniska TMX-filen validerar med 64 516 enheter. Ett manifest med samtliga 65 tillagda eller uppdaterade segment verifierades live mot Lokalise.
