# Home Assistant och Music Assistant — Lokalise liveavstämning

Kontrollerad 2026-12-23 00:58 UTC. Källrevisionerna: Home Assistant Core `454105a479c32624746b2b963a4a0a572799637b`, MA Frontend `1523fd9a57235dc83201520cf70d079005b4050b`, MA Server `95fe1049afc1bde31916df5e3d5ea7e18df807b4`.

## Home Assistant Core

Färsk Lokalise-export innehöll 81 178 nycklar. 50 642 aktuella, icke-referensbaserade strängar granskades. 203 saknade nycklar hoppades över och två källavvikelser exkluderades.

`l10n-lint` gav 12 fel, alla skillnader i antal escaped radbrytningar som beror på HA-/Lokalise-normalisering, samt 2 692 varningar. Ingen översättnings- eller platshållardefekt bekräftades. Verktygets termvarning om `otydligt` kontra `luddig` är falskt positiv i meningen om otydliga dokumentationsfält. `svlang` hittade fyra tekniska namn (`www` två gånger, `WattTime` två gånger); konsistenskontrollen passerade. Hunspell-kandidaterna består till stor del av produktnamn, identifierare och tekniska termer.

Råreferenskontrollen hittade 20 420 källreferenser: 20 403 svenska råmål matchar referensen exakt. 17 referensmål saknar svensk måltext i Lokalise och lämnas orörda. Därutöver finns 141 svenska referenser i vanliga källsträngar. Alla 141 målnycklar finns; 90 engelska källor matchar målnyckeln exakt och de återstående 51 är granskade sammansatta eller närliggande etiketter. Inget felaktigt mål bekräftades.

## Music Assistant

Live-status: frontend 3 436, mobil 774, server 3 438 och desktop 182 nycklar; inga tomma, fuzzy eller unverified svenska mål. Frontend och server matchar aktuell engelsk källtext utan saknade nycklar. 28 frontend- och 40 servermål skiljer sig från incheckade svenska JSON-snapshots; de finns i Lokalise utan reviewerflaggor.

`l10n-lint`: frontend 3 382 poster och server 3 415 poster, båda 0 fel/0 varningar med HA/MA-TM och FOSS-pluginterminologi. `svlang` skrivregler och konsistens passerade. Hunspell-flaggor domineras av produktnamn och tekniska termer. FOSS-termförslag för `Loudness` bedömdes mot MA:s kanoniska TM, som behåller funktionsnamnet; `Track artist` motsvaras av `Spårartist`.

Ingen Lokalise-text ändrades under denna avstämning.
