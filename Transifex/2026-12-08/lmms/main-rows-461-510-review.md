# LMMS — radgranskning 461–510 (2026-12-08)

- Hämtade åter hela svenska huvudresursen från Transifex: 3 048 källsträngar och 3 048 översättningar. Granskade samtliga 50 rader 461–510 mot aktuell engelska källa, svensk text, kontext och källkod.
- Rättade 11 strängar i intervallet samt samma Pitch Stereo Spread-term i en tidigare kontext (rad 1655): 12 måltexter uppladdade.
- API-återläsning av hela resursen bekräftade samtliga 12 måltexter exakt; 3 048/3 048 översättningar finns kvar. Uppdateringarna är inte flaggade som granskade i Transifex (`reviewed=false`).

## Kontroller

- `msgfmt --check-header --check-domain --statistics`: 12 översatta meddelanden, inga headerfel.
- `l10n-lint`: 12 poster, 0 fel och 0 varningar; en informationsnotis om längd på “Synkroniserat” bedömdes som korrekt och begriplig.
- `svlang natural`: alla 12 måltexter 10/10. `svlang skrivregler`: 0 fynd. `svlang svengelska`: inga anglicismfynd.
- Hunspell-SV flaggade bara `LFO:er`, vilket manuellt godkändes som standardförkortning med svensk pluralform. Platshållarkontroll: 0 avvikelser.

## Källkod och terminologi

LMMS-källkoden bekräftar att Spray slumpmässigt ändrar varje korns uppspelningsposition, Jitter varierar tonhöjden och Twitch påverkar när nya korn skapas. Alternativet “40 Seconds (Size and Spray and Jitter)” hade felaktigt angett tonhöjd i stället för spridning. Arpeggiatorns Skip och Miss visas i procent. Läge Sort och Sync är valbara lägen, så de svenska etiketterna är adjektiv. Svensk syntterminologi använder bland annat “envelop” och pluralformen “envelopper”.

- [GranularPitchShifterControls.cpp](https://github.com/LMMS/lmms/blob/master/plugins/GranularPitchShifter/GranularPitchShifterControls.cpp)
- [GranularPitchShifterControlDialog.cpp](https://github.com/LMMS/lmms/blob/master/plugins/GranularPitchShifter/GranularPitchShifterControlDialog.cpp)
- [InstrumentFunctions.cpp](https://github.com/LMMS/lmms/blob/master/src/core/InstrumentFunctions.cpp)
- [InstrumentFunctionViews.cpp](https://github.com/LMMS/lmms/blob/master/src/gui/instrument/InstrumentFunctionViews.cpp)
- [Studiefrämjandets musikordlista](https://www.studieframjandet.se/musikakuten/spela-in/ordlista/)

## Radbeslut

| Rad | Källtext | Före | Efter | Beslut |
|---:|---|---|---|---|
| 461 | Pitch | Tonhöjd | Tonhöjd | Granskad, behållen |
| 462 | Grain Size | Kornstorlek | Kornstorlek | Granskad, behållen |
| 463 | Spray | Spridning | Spridning | Granskad, behållen |
| 464 | Jitter | Darr | Darr | Granskad, behållen |
| 465 | Twitch | Ryck | Ryck | Granskad, behållen |
| 466 | Pitch Stereo Spread | Tonhöjdsskillnad stereo | Tonhöjdsspridning i stereo | Ändrad |
| 467 | Spray Stereo | Spridning i stereo | Spridning i stereo | Granskad, behållen |
| 468 | Shape | Form | Form | Granskad, behållen |
| 469 | Fade Length | Toningslängd | Toningslängd | Granskad, behållen |
| 470 | Feedback | Återkoppling | Återkoppling | Granskad, behållen |
| 471 | Minimum Allowed Latency | Minsta tillåtna latens | Minsta tillåtna latens | Granskad, behållen |
| 472 | Prefilter | Förfilter | Förfilter | Granskad, behållen |
| 473 | Density | Densitet | Densitet | Granskad, behållen |
| 474 | Glide | Glid | Glid | Granskad, behållen |
| 475 | Ring Buffer Length | Ringbuffertlängd | Ringbuffertlängd | Granskad, behållen |
| 476 | 5 Seconds | 5 sekunder | 5 sekunder | Granskad, behållen |
| 477 | 10 Seconds (Size) | 10 sekunder (Storlek) | 10 sekunder (storlek) | Ändrad |
| 478 | 40 Seconds (Size and Pitch) | 40 sekunder (Storlek och Tonhöjd) | 40 sekunder (storlek och tonhöjd) | Ändrad |
| 479 | 40 Seconds (Size and Spray and Jitter) | 40 sekunder (Storlek, Tonhöjd och Jitter) | 40 sekunder (storlek, spridning och darr) | Ändrad |
| 480 | 120 Seconds (All of the above) | 120 sekunder (alla ovanstående) | 120 sekunder (alla ovanstående) | Ändrad |
| 481 | Arpeggio | Arpeggio | Arpeggio | Granskad, behållen |
| 482 | Arpeggio type | Arpeggio-typ | Arpeggio-typ | Granskad, behållen |
| 483 | Arpeggio range | Arpeggio-omfång | Arpeggio-omfång | Granskad, behållen |
| 484 | Note repeats | Upprepningar av not | Upprepningar av not | Granskad, behållen |
| 485 | Cycle steps | Cykelsteg | Cykelsteg | Granskad, behållen |
| 486 | Skip rate | Överhoppshastighet | Andel överhoppade steg | Ändrad |
| 487 | Miss rate | Misshastighet | Andel missade toner | Ändrad |
| 488 | Arpeggio time | Arpeggio-tid | Arpeggio-tid | Granskad, behållen |
| 489 | Arpeggio gate | Arpeggiogrind | Arpeggiogrind | Granskad, behållen |
| 490 | Arpeggio direction | Arpeggio-riktning | Arpeggio-riktning | Granskad, behållen |
| 491 | Arpeggio mode | Arpeggioläge | Arpeggioläge | Granskad, behållen |
| 492 | Up | Upp | Upp | Granskad, behållen |
| 493 | Down | Ner | Ner | Granskad, behållen |
| 494 | Up and down | Upp och ner | Upp och ner | Granskad, behållen |
| 495 | Down and up | Ner och upp | Ner och upp | Granskad, behållen |
| 496 | Random | Slumpmässig | Slumpmässig | Granskad, behållen |
| 497 | Free | Fritt | Fritt | Granskad, behållen |
| 498 | Sort | Sortera | Sorterat | Ändrad |
| 499 | Sync | Synkronisera | Synkroniserat | Ändrad |
| 500 | Chords | Ackord | Ackord | Granskad, behållen |
| 501 | Chord type | Ackordtyp | Ackordtyp | Granskad, behållen |
| 502 | Chord range | Ackordomfång | Ackordomfång | Granskad, behållen |
| 503 | Envelopes/LFOs | Enveloper/LFO:er | Envelopper/LFO:er | Ändrad |
| 504 | Filter type | Filtertyp | Filtertyp | Granskad, behållen |
| 505 | Cutoff frequency | Brytfrekvens | Brytfrekvens | Granskad, behållen |
| 506 | Q/Resonance | Q/Resonans | Q/resonans | Ändrad |
| 507 | Volume | Volym | Volym | Granskad, behållen |
| 508 | Resonance | Resonans | Resonans | Granskad, behållen |
| 509 | Low-pass | Lågpass | Lågpass | Granskad, behållen |
| 510 | Hi-pass | Högpass | Högpass | Granskad, behållen |

| 1655 | Pitch Stereo Spread (upprepad kontext) | Tonhöjdsskillnad stereo | Tonhöjdsspridning i stereo | Ändrad för termkonsekvens |

## Ändringar uppladdade

De 12 värdena återlästes exakt från Transifex-API. Full resurs, före/efter-data, PO-utdrag, verktygsrapporter och API-kvitton ligger i denna katalog.
