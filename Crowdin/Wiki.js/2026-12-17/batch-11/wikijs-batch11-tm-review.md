# Manuell TM-granskning – Wiki.js batch 11

Skannade 572 `swedish-tm`-filer (85 399 enheter). Nio exakta träffar hittades och ingen tillämpades automatiskt.

- `Subject` → `Rubrik`: avvisad; JWT-anspråket `sub` anger subjektet, inte en rubrik.
- `Key` → `PRIVATNYCKEL`: avvisad; här kan nyckeln vara en delad hemlighet eller publik nyckel, och versalerna är omotiverade.
- `info` → `Information`: avvisad; knappen/etiketten `Info` är en kort UI-etikett och betyder inte att informationen ska visas.
- `Hex` → `Hexadecimal`/`Hexadecimalt`: avvisad; `Hex` är det korta formatnamnet i formatväljaren.
- De övriga exakta träffarna var dubbletter av ovanstående.
