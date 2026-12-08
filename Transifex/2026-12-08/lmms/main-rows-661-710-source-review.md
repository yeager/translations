# LMMS source review — rows 661–710

The active English source and UI context were checked against the current LMMS source tree. Source was also checked in the upstream repository while reviewing this batch.

- [Microtuner.cpp](https://github.com/LMMS/lmms/blob/master/src/core/Microtuner.cpp): the component selects a tuning scale and keyboard mapping, confirming the approved term-bank translations “Mikrostämmare”, “Vald skala” and “Vald tangentbordsmappning”.
- [MidiController.cpp](https://github.com/LMMS/lmms/blob/master/src/core/MidiController.cpp): the default “unnamed_midi_controller” is a display name for the controller model; the class consumes MIDI Control Change messages. This supports translating the default name and rendering the input controller setting as a MIDI control.
- [MidiPort.cpp](https://github.com/LMMS/lmms/blob/master/src/core/midi/MidiPort.cpp): input/output controller values, fixed input/output velocity, fixed note, output program and base velocity are explicit MIDI-port models. Processing code applies fixed velocity to MIDI note events and sends MIDI program-change events. Swedish uses “anslagsstyrka” for note velocity.
- [MidiImport.cpp](https://github.com/LMMS/lmms/blob/master/plugins/MidiImport/MidiImport.cpp): the numerator and denominator strings label automation clips for the imported MIDI time signature; tempo and track labels are separate.
- [Monstro.cpp](https://github.com/LMMS/lmms/blob/master/plugins/Monstro/Monstro.cpp): constructor labels confirm oscillator volume, panning, coarse/fine detuning, stereo phase offset, pulse width, sync-on-rise/fall and waveform controls. The FOSS terminology bank has exact reviewed entries for the detuning and phase labels, which were retained.
- [FxMixer.cpp](https://sources.debian.org/src/lmms/1.1.3-7/src/core/FxMixer.cpp): an FX route’s amount controls how much signal from one channel is sent to another, supporting “Sändningsnivå från kanal %1 till kanal %2”.

Term-bank lookups confirmed the approved Microtuner and Monstro terms. Hunspell and svlang results are recorded in the sibling QA receipts. The existing TM has no LMMS-specific TMX; terminology was checked against available reviewed Swedish music-software entries without copying unrelated context blindly.
