# Källgranskning: LMMS 611–660

Granskad mot aktuell LMMS-källkod och användarmanual.

- LB302: https://github.com/LMMS/lmms/blob/master/plugins/Lb302/Lb302.cpp och https://docs.lmms.io/user-manual/instruments/lb302
- Mallets: https://github.com/LMMS/lmms/blob/master/plugins/Stk/Mallets/Mallets.cpp och https://github.com/LMMS/lmms/blob/master/plugins/Stk/Mallets/Mallets.h; manual: https://docs.lmms.io/user-manual/instruments/mallets
- STK ModalBar: https://github.com/thestk/stk/blob/master/src/ModalBar.cpp
- STK BandedWG: https://github.com/thestk/stk/blob/master/src/BandedWG.cpp
- STK TubeBell: https://github.com/thestk/stk/blob/master/src/TubeBell.cpp

Källan visar att LB302 har VCF-envelopmodulering och avklingning, glidning samt ett 24 dB/oktavfilter. `Dead` väljer dead-note-beteende. Mallets använder klubbhårdhet, slagposition, vibratoamplitud och direkt klubbljudsmix. BandedWG:s etiketter Pressure, Motion och Speed avser stråktryck, stråkrörelse och stråkhastighet. `Spread` används som fördröjning mellan vänster och höger utgång och skapar stereobredd. STK:s presetkommentarer och modfrekvenser styr översättningarna av Beats, Two fixed och Clump; BandedWG anger uttryckligen Glass Harmonica och Tibetan Bowl.

Hela svenska huvudresursen hämtades via Transifex API till `main-rows-611-660-api-before-full.json` (3 048 poster). Raderna 611–660 granskades sekventiellt; relaterade UI-etiketter och hinttexter för samma kontroller synkroniserades i ändringsmängden. Fullständiga beslut finns i `main-rows-611-660-review-ledger.json`.

Terminologiuppföljning: yeager/swedish-foss-terminology termbanken innehåller de exakta VCF-posterna `VCF Envelope Mod` → `VCF-konturmod.` och `VCF Envelope Decay` → `VCF-konturavsänkning`, samt andra ljudkonturtermer som `A-B Mix envelope decay` → `A-B-mix konturavklingning`. Därför använder de slutliga fullständiga etiketterna `VCF-konturmodulering` och `VCF-konturavklingning`; GUI-etiketterna samordnas till `Konturmod.` och `Konturavklingning:`.

Vid färsk fullhämtning syntes 14 liveändringar utanför raderna 611–660 jämfört med den första API-snapshoten. De låg utanför denna batch och bevarades; den avslutande fullständiga PO-filen återger livevärdena exakt.
