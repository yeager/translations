# Källkodskontext – LMMS-poster 2160–2239

- `src/gui/MicrotunerConfig.cpp`: Scala-filer för skaldefinitioner och tangentmappningar, med filändelserna `.scl` och `.kbm`.
- `src/gui/clips/MidiClipView.cpp`: MIDI-klippets sammanhangsmeny för pianorulle, spökklipp, sammanslagning, noter utanför omfång och stegkloning.
- `src/gui/MixerChannelView.cpp`: mixerkanalens meny och slumpad färg. `Mute` och `Solo` styr kanalens ljud.
- `plugins/Monstro/Monstro.cpp`: oscillatorer, frekvens- och amplitudmodulering samt två LFO:er och två envelopper. LFO-perioden anges i millisekunder; enveloppen har pre-delay, attack, hold, decay, sustain, release och slope.

Källor: https://github.com/LMMS/lmms/blob/master/src/gui/MicrotunerConfig.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/clips/MidiClipView.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/MixerChannelView.cpp ; https://github.com/LMMS/lmms/blob/master/plugins/Monstro/Monstro.cpp
