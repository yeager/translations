# Källkodskontext – LMMS-rad 881–960

- TripleOscillator anger grov och fin tonhöjdsförskjutning i cents, separat för vänster/höger kanal, plus fasförskjutning och stereofasförskjutning.
- Peak Controller jämnar ut den senaste signalens topp med attack- och release-koefficienter; reglagen gäller attacktid och utklingning. Mute är en växel för utsignalen.
- ReverbSC:s `Size` är ett reglage för rummets storlek.
- Spektrumanalysatorn har vattenfallsvisning, topphållning, FFT-fönster och separata upplösnings-/historikreglage. Frekvens- och amplitudintervall är separata listor.
- Källor: https://github.com/LMMS/lmms/blob/master/plugins/TripleOscillator/TripleOscillator.cpp, https://github.com/LMMS/lmms/blob/master/src/core/PeakController.cpp, https://github.com/LMMS/lmms/blob/master/plugins/PeakControllerEffect/PeakControllerEffectControls.cpp, https://github.com/LMMS/lmms/blob/master/plugins/ReverbSC/ReverbSCControls.cpp och https://github.com/LMMS/lmms/blob/master/plugins/SpectrumAnalyzer/SaControls.cpp.
