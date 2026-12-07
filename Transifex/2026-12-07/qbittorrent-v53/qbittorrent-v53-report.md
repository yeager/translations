# qBittorrent 5.3 – svensk radgranskning

Granskade alla 4009 rader i de två nya resurserna. 2897 rader hade samma källtext, kontext och översättning som redan granskad 5.2-text. Resterande källor och nya kontexter bedömdes separat. Rättade 60 översättningsformer. Alla 4009 rader lästes tillbaka från Transifex och resursstatistiken bekräftar att 4009 av 4009 är översatta.

Transifex nekade granskningsmarkeringen på båda resurserna med 403 permission_denied; 0 rader är markerade granskade.

QA: l10n-lint rapporterade 5 fel/38 varningar. De fem platshållarfelen för Qt-formaten %1s, %1d %2h och %1y %2d är falsklarm: %1/%2 är argument och efterföljande bokstäver är enhetsförkortningar. Alla platshållare jämfördes manuellt. svlang skrivregler och svengelska kördes; Hunspell flaggade inga nya vanliga svenska stavfel. msgfmt godkändes för 4009 poster.
