# LMMS source evidence for rows 401–480

- EQ filter slopes and analyzer booleans: [EqControls.cpp](https://github.com/LMMS/lmms/blob/master/plugins/Eq/EqControls.cpp). `Analyse IN` and `Analyse OUT` are Boolean signal analyzer controls.
- Flanger amount: [FlangerControls.cpp](https://github.com/LMMS/lmms/blob/master/plugins/Flanger/FlangerControls.cpp) maps `Amount` to `m_lfoAmountModel`; [FlangerEffect.cpp](https://github.com/LMMS/lmms/blob/master/plugins/Flanger/FlangerEffect.cpp) uses it as the amplitude for LFO-controlled delay modulation.
- FreeBoy sweep controls: [FreeBoy.cpp](https://github.com/LMMS/lmms/blob/master/plugins/FreeBoy/FreeBoy.cpp) maps the repeated step-length label to the channel volume-sweep controls and maps the shift amount to the frequency sweep-rate register.
- Granular controls: [GranularPitchShifterControls.cpp](https://github.com/LMMS/lmms/blob/master/plugins/GranularPitchShifter/GranularPitchShifterControls.cpp) and [GranularPitchShifterEffect.cpp](https://github.com/LMMS/lmms/blob/master/plugins/GranularPitchShifter/GranularPitchShifterEffect.cpp) confirm the control parameter meanings.
