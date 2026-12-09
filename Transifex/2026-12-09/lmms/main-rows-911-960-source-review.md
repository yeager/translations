# LMMS source review — rows 911–960

Full line-by-line review against current English source and product context. Sources:

- [ReverbSC source](https://github.com/LMMS/lmms/blob/master/plugins/ReverbSC/ReverbSCControls.cpp) and [official manual](https://docs.lmms.io/user-manual/effects/reverbsc): Size adjusts the amount of reverberation; input/output controls are gains; Color is a low-pass cutoff control.
- [Spectrum Analyzer source](https://github.com/LMMS/lmms/blob/master/plugins/SpectrumAnalyzer/SaControls.cpp): frequency and amplitude choices are separate; High is the frequency-band option (diskant); Loud/Silent are amplitude-range options.
- [Official Spectrum Analyzer manual](https://docs.lmms.io/user-manual/effects/spectrum-analyzer): confirms averaging, stereo, peak hold, axis ranges, FFT settings, peak-envelope resolution, spectrum curve resolution, peak falloff, averaging weight, waterfall time history, overlap and zero padding.
- [SoundFont player source](https://github.com/LMMS/lmms/blob/master/plugins/Sf2Player/Sf2Player.cpp): Reverb is the SoundFont player's effect toggle; Bank and Patch are SoundFont controls.

Reviewed 50 sequential entries plus repeated context labels at rows 2460 (Size) and 2468 (Reference freeze), to avoid inconsistent duplicate UI text. Obsolete strings were not touched.
