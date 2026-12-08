# LMMS — radgranskning 511–560 (2026-12-08)

- Hämtade åter hela svenska huvudresursen från Transifex: 3 048 källsträngar och 3 048 översättningar. Granskade samtliga 50 rader 511–560 mot aktuell källtext, UI-kontext och LMMS-källkod.
- Rättade 10 texter i intervallet och 5 upprepade kontexter: totalt 15 uppdaterade måltexter.
- Alla 15 uppladdningar bekräftades exakt genom en ny hämtning av hela resursen. Ingen sträng saknades; de uppdaterade raderna har fortsatt `reviewed=false` i Transifex.

## Kontroller

- `msgfmt --check-header --check-domain --statistics`: 15 översatta meddelanden; korrekt header.
- `l10n-lint`: 15 poster, 0 fel och 0 varningar. `svlang natural`: alla 15 måltexter 10/10; `svlang skrivregler`: 0 fynd; `svlang svengelska`: 0 anglicismfynd.
- Hunspell-SV flaggade `2x`, `Tripole` och `CC-kontroll`; manuellt godkända som filtermultiplikator, oförändrat algoritmnamn respektive MIDI-CC-term. Platshållarkontroll: 0 avvikelser.

## Källkods- och termbeslut

LMMS-koden placerar filteralternativen i en filtertypslista; `Tripole` är ett filteralgoritmens typnamn och behålls därför oförändrat. Kicker-instrumentets implementation använder notens frekvens som start- respektive slutfrekvens när de två valen är aktiverade. Därför fick de etiketterna svensk innebörd som anger vilken frekvens som används. Källkoden använder också en `Default preset` som standardnamn på instrumentets spår; `Standardförinställning` återger preset-begreppet, och Kicker-kontrollerna fick tydligare distorsions-, envelopp- och frekvenslutningstermer. `Last note` visas på en pianomarkör, så `Sista noten` ersätter felaktiga `Senaste noten`.

- [InstrumentSoundShaping.cpp](https://github.com/LMMS/lmms/blob/master/src/core/InstrumentSoundShaping.cpp)
- [BasicFilters.h](https://github.com/LMMS/lmms/blob/master/include/BasicFilters.h)
- [InstrumentTrack.cpp](https://github.com/LMMS/lmms/blob/master/src/tracks/InstrumentTrack.cpp)
- [Kicker.cpp](https://github.com/LMMS/lmms/blob/master/plugins/Kicker/Kicker.cpp)
- [PianoView.cpp](https://github.com/LMMS/lmms/blob/master/src/gui/instrument/PianoView.cpp)
- [Studiefrämjandets musikordlista](https://www.studieframjandet.se/musikakuten/spela-in/ordlista/)
- Lokal svensk FOSS-termbank: `Flatpak-L10n/KiCad/2026-12-06/swedish-foss-termbank.tsv`

## Radbeslut

| Rad | Källtext | Före | Efter | Beslut |
|---:|---|---|---|---|
| 511 | Band-pass csg | Bandpass csg | Bandpass csg | Granskad, behållen |
| 512 | Band-pass czpg | Bandpass czpg | Bandpass czpg | Granskad, behållen |
| 513 | Notch | Bandspärr | Bandspärr | Granskad, behållen |
| 514 | All-pass | Allpass | Allpass | Granskad, behållen |
| 515 | Moog | Moog | Moog | Granskad, behållen |
| 516 | 2x Low-pass | 2x Lågpass | 2x lågpass | Ändrad |
| 517 | RC Low-pass 12 dB/oct | RC-lågpass 12 dB/oktav | RC-lågpass 12 dB/oktav | Granskad, behållen |
| 518 | RC Band-pass 12 dB/oct | RC-bandpass 12 dB/oktav | RC-bandpass 12 dB/oktav | Granskad, behållen |
| 519 | RC High-pass 12 dB/oct | RC-högpass 12 dB/oktav | RC-högpass 12 dB/oktav | Granskad, behållen |
| 520 | RC Low-pass 24 dB/oct | RC-lågpass 24 dB/oktav | RC-lågpass 24 dB/oktav | Granskad, behållen |
| 521 | RC Band-pass 24 dB/oct | RC-bandpass 24 dB/oktav | RC-bandpass 24 dB/oktav | Granskad, behållen |
| 522 | RC High-pass 24 dB/oct | RC-högpass 24 dB/oktav | RC-högpass 24 dB/oktav | Granskad, behållen |
| 523 | Vocal Formant | Vokalformant | Vokalformant | Granskad, behållen |
| 524 | 2x Moog | 2x Moog | 2x Moog | Granskad, behållen |
| 525 | SV Low-pass | SV-lågpass | SV-lågpass | Granskad, behållen |
| 526 | SV Band-pass | SV-bandpass | SV-bandpass | Granskad, behållen |
| 527 | SV High-pass | SV-högpass | SV-högpass | Granskad, behållen |
| 528 | SV Notch | SV-bandspärr | SV-bandspärr | Granskad, behållen |
| 529 | Fast Formant | Snabbformant | Snabbformant | Granskad, behållen |
| 530 | Tripole | Tripol | Tripole | Ändrad |
| 531 | Default preset | Standardinställning | Standardförinställning | Ändrad |
| 532 | unnamed_track | namnlöst_spår | namnlöst_spår | Granskad, behållen |
| 533 | Base note | Grundton | Grundton | Granskad, behållen |
| 534 | First note | Första noten | Första noten | Granskad, behållen |
| 535 | Last note | Sista noten | Sista noten | Granskad, behållen |
| 536 | Volume | Volym | Volym | Granskad, behållen |
| 537 | Panning | Panorering | Panorering | Granskad, behållen |
| 538 | Pitch | Tonhöjd | Tonhöjd | Granskad, behållen |
| 539 | Pitch range | Tonhöjdsomfång | Tonhöjdsomfång | Granskad, behållen |
| 540 | Mixer channel | Mixerkanal | Mixerkanal | Granskad, behållen |
| 541 | Master pitch | Huvudtonhöjd | Huvudtonhöjd | Granskad, behållen |
| 542 | Enable/Disable MIDI CC | Aktivera/inaktivera MIDI CC | Aktivera/inaktivera MIDI CC | Granskad, behållen |
| 543 | CC Controller %1 | CC-kontroller %1 | CC-kontroll %1 | Ändrad |
| 544 | empty | tom | tom | Granskad, behållen |
| 545 | Start frequency | Startfrekvens | Startfrekvens | Granskad, behållen |
| 546 | End frequency | Slutfrekvens | Slutfrekvens | Granskad, behållen |
| 547 | Length | Längd | Längd | Granskad, behållen |
| 548 | Start distortion | Start för distorsion | Distorsion vid start | Ändrad |
| 549 | End distortion | Slut för distorsion | Distorsion vid slut | Ändrad |
| 550 | Gain | Förstärkning | Förstärkning | Granskad, behållen |
| 551 | Envelope slope | Sluttning kontur | Enveloppens lutning | Ändrad |
| 552 | Noise | Brus | Brus | Granskad, behållen |
| 553 | Click | Klick | Klick | Granskad, behållen |
| 554 | Frequency slope | Sluttning frekvens | Frekvensens lutning | Ändrad |
| 555 | Start from note | Starta från not | Startfrekvens från spelad not | Ändrad |
| 556 | End to note | Sluta på not | Slutfrekvens från spelad not | Ändrad |
| 557 | Depth | Djup | Djup | Granskad, behållen |
| 558 | Time | Tid | Tid | Granskad, behållen |
| 559 | Input Volume | Ingångsvolym | Ingångsvolym | Granskad, behållen |
| 560 | Output Volume | Utgångsvolym | Utgångsvolym | Granskad, behållen |
| 342 | 2x Low-pass (lmms\:\:DualFilterControls) | 2x Lågpass | 2x lågpass | Ändrad för termkonsekvens |
| 356 | Tripole (lmms\:\:DualFilterControls) | Tripol | Tripole | Ändrad för termkonsekvens |
| 2419 | Base note (lmms\:\:gui\:\:PianoView) | Basnot | Grundton | Ändrad för termkonsekvens |
| 2353 | Last note (lmms\:\:gui\:\:PianoRoll) | Senaste noten | Sista noten | Ändrad för termkonsekvens |
| 2421 | Last note (lmms\:\:gui\:\:PianoView) | Senaste noten | Sista noten | Ändrad för termkonsekvens |

## Uppladdning och återläsning

De 15 värdena återlästes exakt från Transifex API. Full resurs, före/efter-data, PO-utdrag, radbeslut, verktygsrapporter och API-kvitton arkiveras i denna katalog.
