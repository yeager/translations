# LMMS source evidence, rows 641–720

Transifex resource: `o:lmms:p:lmms:r:lmms`; Swedish language `l:sv`.

The live Transifex resource inventory supplied source IDs, strings, component contexts and source locations. The 80 rows match appearance positions 640–719, and each target was read back from the API after review.

## Primary upstream sources

- [Mallets.cpp](https://github.com/LMMS/lmms/blob/master/plugins/Stk/Mallets/Mallets.cpp) defines the Mallets parameters and named sound models. `Glass` is a model choice in the bar-resonator instrument, not the separate instrument glasharmonika.
- [Microtuner.cpp](https://github.com/LMMS/lmms/blob/master/src/core/Microtuner.cpp) selects a `Keymap` and uses it to map incoming MIDI keys to scale degrees; “keyboard mapping” is not a physical keyboard layout.
- [MidiPort.cpp](https://github.com/LMMS/lmms/blob/master/src/core/midi/MidiPort.cpp) defines MIDI input/output controls and fixed velocity/note parameters.
- [MidiImport.cpp](https://github.com/LMMS/lmms/blob/master/plugins/MidiImport/MidiImport.cpp) explains that SoundFont2 provides default sound for imported MIDI content.
- [Swedish LMMS Mallets manual](https://docs.lmms.io/user-manual/instruments/mallets) identifies percussion, tubular bell and bowed-bar control groups.

## API mutations

Rows 657, 664 and 669 were corrected, submitted through the Transifex API and read back exactly. No reviewer/proofreader flags were set.
