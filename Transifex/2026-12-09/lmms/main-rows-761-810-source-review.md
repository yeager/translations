# LMMS source review — rows 761–810

- Official [Monstro manual](https://docs.lmms.io/user-manual/instruments/monstro): the matrix connects modulators (LFOs/envelopes) to oscillator targets; phase, pitch, and pulse width are distinct controls. Oscillator 3 SUB linearly interpolates between two selected waveforms. This supports translating `Phs`, `Pit`, `PW`, and `Sub` distinctly and correcting “underoscillatormix” to “vågformsblandning”.
- Current [Monstro.cpp](https://github.com/LMMS/lmms/blob/master/plugins/Monstro/Monstro.cpp) declares the exact matrix IDs and source labels (`m_phs*`, `m_pit*`, `m_pw*`, `m_sub*`) and shows `sub` interpolating between waveform generators.
- The saved `swedish-foss-terminology` bank was queried for waveform and sub-mix labels; exact matches are recorded in `main-rows-761-810-terminology-audit.json`. The available saved TMX was checked; exact source matches are recorded in `main-rows-761-810-tm-matches.json`.
- Nine previously reviewed labels were included as consistency follow-ups. No exact-source duplicates exist for any changed label.
