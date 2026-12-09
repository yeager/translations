# Källkodskontext – LMMS-poster 1680–1759

- `src/gui/instrument/InstrumentFunctionViews.cpp` ger fulla hjälptexter för arpeggio- och ackordreglagen; `src/core/InstrumentFunctions.cpp` bekräftar att `Skip` hoppar över en not, `Miss` kan ändra riktningen till slumpmässig och `Gate` sätter notens spelade längd i procent av arpeggiointervallet.
- `src/gui/instrument/InstrumentMidiIOView.cpp` definierar in-/utgång för MIDI, korta LCD-etiketter, programnummer och MIDI velocity. MIDI velocity motsvarar notens anslagsstyrka.
- `src/gui/instrument/InstrumentSoundShapingView.cpp` anger `TARGET` som enveloppens/LFO:ns mål och `CUTOFF` som filterbrytfrekvens; `Q/RESO` står för Q-faktor/resonans.
- `src/gui/instrument/InstrumentTrackWindow.cpp` använder `cents` som enhet för tonhöjdsreglaget, och `src/gui/instrument/InstrumentTuningView.cpp` styr global transponering.
- `src/gui/tracks/InstrumentTrackView.cpp` öppnar/stänger MIDI CC Rack; `src/gui/MidiCCRackView.cpp` visar rackets MIDI CC-reglage.
- `src/gui/instrument/InstrumentTrackWindow.cpp` visar att save-knappen skapar en XML-förinställning med ändelsen `.xpf`.

Källor: https://github.com/LMMS/lmms/blob/master/src/gui/instrument/InstrumentFunctionViews.cpp ; https://github.com/LMMS/lmms/blob/master/src/core/InstrumentFunctions.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/instrument/InstrumentMidiIOView.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/instrument/InstrumentSoundShapingView.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/instrument/InstrumentTrackWindow.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/instrument/InstrumentTuningView.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/tracks/InstrumentTrackView.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/MidiCCRackView.cpp
