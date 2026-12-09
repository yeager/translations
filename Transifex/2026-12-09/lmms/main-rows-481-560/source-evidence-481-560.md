# LMMS source evidence for rows 481–560

- [LMMS InstrumentFunctions.cpp](https://github.com/LMMS/lmms/blob/master/src/core/InstrumentFunctions.cpp) defines `Arpeggio time` and `Arpeggio gate`; the implementation uses the first as the note interval and the second as the percentage of that interval for which a note sounds.
- A Swedish synthesizer manual describes Arpeggiator Gate Time as note duration: [Focusrite/Novation UltraNova Swedish manual](https://fael-downloads-prod.focusrite.com/customer/prod/downloads/UltraNova%20User%20Guide%20-%20SV.pdf#page=29).
- The LMMS terms `Envelopes/LFOs` and `InstrumentSoundShaping` occur in [InstrumentSoundShaping.cpp](https://github.com/LMMS/lmms/blob/master/src/core/InstrumentSoundShaping.cpp); Swedish audio course material uses `envelop` and `envelopper` in the same sense: [Linköping University audio course material](https://www.itn.liu.se/~nikro27/tnm103-2022/ml1.pdf).
