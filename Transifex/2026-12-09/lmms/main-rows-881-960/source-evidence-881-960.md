## 881. Osc %1 volume

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Volym för oscillator %1
- Occurrences: `../../plugins/Organic/Organic.cpp:541;../../plugins/TripleOscillator/TripleOscillator.cpp:74`

```text
plugins/Organic/Organic.cpp:541
540: 	m_volModel( 100.0f, 0.0f, 100.0f, 1.0f,
541: 			this, tr( "Osc %1 volume" ).arg( _index + 1 ) ),
542: 	m_panModel( DefaultPanning, PanningLeft, PanningRight, 1.0f,
```

```text
plugins/TripleOscillator/TripleOscillator.cpp:74
73: 	m_volumeModel( DefaultVolume / NUM_OF_OSCILLATORS, MinVolume,
74: 			MaxVolume, 1.0f, this, tr( "Osc %1 volume" ).arg( _idx+1 ) ),
75: 	m_panModel( DefaultPanning, PanningLeft, PanningRight, 1.0f, this,
```

## 882. Osc %1 panning

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Panorering för oscillator %1
- Occurrences: `../../plugins/Organic/Organic.cpp:543;../../plugins/TripleOscillator/TripleOscillator.cpp:76`

```text
plugins/Organic/Organic.cpp:543
542: 	m_panModel( DefaultPanning, PanningLeft, PanningRight, 1.0f,
543: 			this, tr( "Osc %1 panning" ).arg( _index + 1 ) ),
544: 	m_detuneModel( 0.0f, -1200.0f, 1200.0f, 1.0f,
```

```text
plugins/TripleOscillator/TripleOscillator.cpp:76
75: 	m_panModel( DefaultPanning, PanningLeft, PanningRight, 1.0f, this,
76: 			tr( "Osc %1 panning" ).arg( _idx+1 ) ),
77: 	m_coarseModel( -_idx*KeysPerOctave,
```

## 883. Osc %1 stereo detuning

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Stereotonhöjdsförskjutning för oscillator %1
- Occurrences: `../../plugins/Organic/Organic.cpp:545`

```text
plugins/Organic/Organic.cpp:545
544: 	m_detuneModel( 0.0f, -1200.0f, 1200.0f, 1.0f,
545: 			this, tr( "Osc %1 stereo detuning" ).arg( _index + 1 ) )
546: {
```

## 884. Osc %1 coarse detuning

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Grov tonhöjdsförskjutning för oscillator %1
- Occurrences: `../../plugins/TripleOscillator/TripleOscillator.cpp:79`

```text
plugins/TripleOscillator/TripleOscillator.cpp:79
78: 			-2 * KeysPerOctave, 2 * KeysPerOctave, 1.0f, this,
79: 			tr( "Osc %1 coarse detuning" ).arg( _idx+1 ) ),
80: 	m_fineLeftModel( 0.0f, -100.0f, 100.0f, 1.0f, this,
```

## 885. Osc %1 fine detuning left

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Fin tonhöjdsförskjutning för vänster kanal, oscillator %1
- Occurrences: `../../plugins/TripleOscillator/TripleOscillator.cpp:81`

```text
plugins/TripleOscillator/TripleOscillator.cpp:81
80: 	m_fineLeftModel( 0.0f, -100.0f, 100.0f, 1.0f, this,
81: 			tr( "Osc %1 fine detuning left" ).arg( _idx+1 ) ),
82: 	m_fineRightModel( 0.0f, -100.0f, 100.0f, 1.0f, this,
```

## 886. Osc %1 fine detuning right

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Fin tonhöjdsförskjutning för höger kanal, oscillator %1
- Occurrences: `../../plugins/TripleOscillator/TripleOscillator.cpp:83`

```text
plugins/TripleOscillator/TripleOscillator.cpp:83
82: 	m_fineRightModel( 0.0f, -100.0f, 100.0f, 1.0f, this,
83: 			tr( "Osc %1 fine detuning right" ).arg( _idx + 1 ) ),
84: 	m_phaseOffsetModel( 0.0f, 0.0f, 360.0f, 1.0f, this,
```

## 887. Osc %1 phase-offset

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Fasförskjutning för oscillator %1
- Occurrences: `../../plugins/TripleOscillator/TripleOscillator.cpp:85`

```text
plugins/TripleOscillator/TripleOscillator.cpp:85
84: 	m_phaseOffsetModel( 0.0f, 0.0f, 360.0f, 1.0f, this,
85: 			tr( "Osc %1 phase-offset" ).arg( _idx+1 ) ),
86: 	m_stereoPhaseDetuningModel( 0.0f, 0.0f, 360.0f, 1.0f, this,
```

## 888. Osc %1 stereo phase-detuning

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Stereofasförskjutning för oscillator %1
- Occurrences: `../../plugins/TripleOscillator/TripleOscillator.cpp:87`

```text
plugins/TripleOscillator/TripleOscillator.cpp:87
86: 	m_stereoPhaseDetuningModel( 0.0f, 0.0f, 360.0f, 1.0f, this,
87: 			tr( "Osc %1 stereo phase-detuning" ).arg( _idx+1 ) ),
88: 	m_waveShapeModel( static_cast<int>(Oscillator::WaveShape::Sine), 0,
```

## 889. Osc %1 wave shape

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Vågform för oscillator %1
- Occurrences: `../../plugins/TripleOscillator/TripleOscillator.cpp:90`

```text
plugins/TripleOscillator/TripleOscillator.cpp:90
89: 			Oscillator::NumWaveShapes-1, this,
90: 			tr( "Osc %1 wave shape" ).arg( _idx+1 ) ),
91: 	m_modulationAlgoModel( static_cast<int>(Oscillator::ModulationAlgo::SignalMix), 0,
```

## 890. Modulation type %1

- Transifex context: `lmms\:\:OscillatorObject`
- Live target before review: Moduleringstyp för oscillator %1
- Occurrences: `../../plugins/TripleOscillator/TripleOscillator.cpp:93`

```text
plugins/TripleOscillator/TripleOscillator.cpp:93
92: 				Oscillator::NumModulationAlgos-1, this,
93: 				tr( "Modulation type %1" ).arg( _idx+1 ) ),
94: 	m_useWaveTableModel(true),
```

## 891. Amplitude

- Transifex context: `lmms\:\:OscilloscopeControls`
- Live target before review: Amplitud
- Occurrences: `../../plugins/Oscilloscope/OscilloscopeControls.cpp:36`

```text
plugins/Oscilloscope/OscilloscopeControls.cpp:36
35: 	EffectControls(effect),
36: 	m_ampModel(100.0f, 0.0f, 1000.0f, 0.00001f, this, tr("Amplitude")),
37: 	m_lengthModel(500.0f, 1.0f, gui::OscilloscopeGraph::MaxBufferLengthSeconds * 1000, 0.001f, this, tr("Length")),
```

## 892. Length

- Transifex context: `lmms\:\:OscilloscopeControls`
- Live target before review: Längd
- Occurrences: `../../plugins/Oscilloscope/OscilloscopeControls.cpp:37`

```text
plugins/Oscilloscope/OscilloscopeControls.cpp:37
36: 	m_ampModel(100.0f, 0.0f, 1000.0f, 0.00001f, this, tr("Amplitude")),
37: 	m_lengthModel(500.0f, 1.0f, gui::OscilloscopeGraph::MaxBufferLengthSeconds * 1000, 0.001f, this, tr("Length")),
38: 	m_phaseModel(1.0f, 0.0f, 1.0f, 0.00001f, this, tr("Phase")),
```

## 893. Phase

- Transifex context: `lmms\:\:OscilloscopeControls`
- Live target before review: Fas
- Occurrences: `../../plugins/Oscilloscope/OscilloscopeControls.cpp:38`

```text
plugins/Oscilloscope/OscilloscopeControls.cpp:38
37: 	m_lengthModel(500.0f, 1.0f, gui::OscilloscopeGraph::MaxBufferLengthSeconds * 1000, 0.001f, this, tr("Length")),
38: 	m_phaseModel(1.0f, 0.0f, 1.0f, 0.00001f, this, tr("Phase")),
39: 	m_pauseModel(false, this, tr("Pause")),
```

## 894. Pause

- Transifex context: `lmms\:\:OscilloscopeControls`
- Live target before review: Pausa
- Occurrences: `../../plugins/Oscilloscope/OscilloscopeControls.cpp:39`

```text
plugins/Oscilloscope/OscilloscopeControls.cpp:39
38: 	m_phaseModel(1.0f, 0.0f, 1.0f, 0.00001f, this, tr("Phase")),
39: 	m_pauseModel(false, this, tr("Pause")),
40: 	m_stereoModel(false, this, tr("Stereo")),
```

## 895. Stereo

- Transifex context: `lmms\:\:OscilloscopeControls`
- Live target before review: Stereo
- Occurrences: `../../plugins/Oscilloscope/OscilloscopeControls.cpp:40`

```text
plugins/Oscilloscope/OscilloscopeControls.cpp:40
39: 	m_pauseModel(false, this, tr("Pause")),
40: 	m_stereoModel(false, this, tr("Stereo")),
41: 	m_effect(effect)
```

## 896. Pattern %1

- Transifex context: `lmms\:\:PatternTrack`
- Live target before review: Mönster %1
- Occurrences: `../../src/tracks/PatternTrack.cpp:49`

```text
src/tracks/PatternTrack.cpp:49
48: 
49: 	setName(tr("Pattern %1").arg(patternNum));
50: 	Engine::patternStore()->createClipsForPattern(patternNum);
```

## 897. Clone of %1

- Transifex context: `lmms\:\:PatternTrack`
- Live target before review: Kopia av %1
- Occurrences: `../../src/tracks/PatternTrack.cpp:197`

```text
src/tracks/PatternTrack.cpp:197
196: 		}
197: 		setName( tr( "Clone of %1" ).arg(
198: 					_this.parentNode().toElement().attribute( "name" ) ) );
```

## 898. Peak Controller

- Transifex context: `lmms\:\:PeakController`
- Live target before review: Toppnivåstyrenhet
- Occurrences: `../../src/core/PeakController.cpp:48`

```text
src/core/PeakController.cpp:48
47: 		PeakControllerEffect * _peak_effect ) :
48: 	Controller( ControllerType::Peak, _parent, tr( "Peak Controller" ) ),
49: 	m_peakEffect( _peak_effect ),
```

## 899. Peak Controller Bug

- Transifex context: `lmms\:\:PeakController`
- Live target before review: Fel i toppnivåstyrenheten
- Occurrences: `../../src/core/PeakController.cpp:213`

```text
src/core/PeakController.cpp:213
212: 			msgBox.setIcon( QMessageBox::Information );
213: 			msgBox.setWindowTitle( tr("Peak Controller Bug") );
214: 			msgBox.setText( tr("Due to a bug in older version of LMMS, the peak "
```

## 900. Due to a bug in older version of LMMS, the peak controllers may not be connect properly. Please ensure that peak controllers are connected properly and re-save this file. Sorry for any inconvenience caused.

- Transifex context: `lmms\:\:PeakController`
- Live target before review: På grund av ett fel i äldre versioner av LMMS kan toppnivåstyrenheterna vara felaktigt anslutna. Kontrollera att de är korrekt anslutna och spara filen på nytt. Vi ber om ursäkt för besväret.
- Occurrences: `../../src/core/PeakController.cpp:214`

```text
src/core/PeakController.cpp:214
213: 			msgBox.setWindowTitle( tr("Peak Controller Bug") );
214: 			msgBox.setText( tr("Due to a bug in older version of LMMS, the peak "
215: 							   "controllers may not be connect properly. "
```

## 901. Base value

- Transifex context: `lmms\:\:PeakControllerEffectControls`
- Live target before review: Basvärde
- Occurrences: `../../plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:42`

```text
plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:42
41: 	m_effect( _eff ),
42: 	m_baseModel(0.5f, 0.f, 1.f, 0.001f, this, tr("Base value")),
43: 	m_amountModel(1.f, -1.f, 1.f, 0.005f, this, tr("Modulation amount")),
```

## 902. Modulation amount

- Transifex context: `lmms\:\:PeakControllerEffectControls`
- Live target before review: Moduleringsmängd
- Occurrences: `../../plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:43`

```text
plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:43
42: 	m_baseModel(0.5f, 0.f, 1.f, 0.001f, this, tr("Base value")),
43: 	m_amountModel(1.f, -1.f, 1.f, 0.005f, this, tr("Modulation amount")),
44: 	m_attackModel(0, 0, 0.999f, 0.001f, this, tr("Attack")),
```

## 903. Attack

- Transifex context: `lmms\:\:PeakControllerEffectControls`
- Live target before review: Attacktid
- Occurrences: `../../plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:44`

```text
plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:44
43: 	m_amountModel(1.f, -1.f, 1.f, 0.005f, this, tr("Modulation amount")),
44: 	m_attackModel(0, 0, 0.999f, 0.001f, this, tr("Attack")),
45: 	m_decayModel(0, 0, 0.999f, 0.001f, this, tr("Release")),
```

## 904. Release

- Transifex context: `lmms\:\:PeakControllerEffectControls`
- Live target before review: Utklingningstid
- Occurrences: `../../plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:45`

```text
plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:45
44: 	m_attackModel(0, 0, 0.999f, 0.001f, this, tr("Attack")),
45: 	m_decayModel(0, 0, 0.999f, 0.001f, this, tr("Release")),
46: 	m_tresholdModel(0, 0, 1.f, 0.001f, this, tr("Treshold")),
```

## 905. Treshold

- Transifex context: `lmms\:\:PeakControllerEffectControls`
- Live target before review: Tröskelvärde
- Occurrences: `../../plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:46`

```text
plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:46
45: 	m_decayModel(0, 0, 0.999f, 0.001f, this, tr("Release")),
46: 	m_tresholdModel(0, 0, 1.f, 0.001f, this, tr("Treshold")),
47: 	m_muteModel( false, this, tr( "Mute output" ) ),
```

## 906. Mute output

- Transifex context: `lmms\:\:PeakControllerEffectControls`
- Live target before review: Tysta utsignalen
- Occurrences: `../../plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:47`

```text
plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:47
46: 	m_tresholdModel(0, 0, 1.f, 0.001f, this, tr("Treshold")),
47: 	m_muteModel( false, this, tr( "Mute output" ) ),
48: 	m_absModel( true, this, tr("Absolute value") ),
```

## 907. Absolute value

- Transifex context: `lmms\:\:PeakControllerEffectControls`
- Live target before review: Absolut värde
- Occurrences: `../../plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:48`

```text
plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:48
47: 	m_muteModel( false, this, tr( "Mute output" ) ),
48: 	m_absModel( true, this, tr("Absolute value") ),
49: 	m_amountMultModel(1.f, 0, 32, 0.2f, this, tr("Amount multiplicator"))
```

## 908. Amount multiplicator

- Transifex context: `lmms\:\:PeakControllerEffectControls`
- Live target before review: Multiplikator för moduleringsmängd
- Occurrences: `../../plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:49`

```text
plugins/PeakControllerEffect/PeakControllerEffectControls.cpp:49
48: 	m_absModel( true, this, tr("Absolute value") ),
49: 	m_amountMultModel(1.f, 0, 32, 0.2f, this, tr("Amount multiplicator"))
50: {
```

## 909. Plugin not found

- Transifex context: `lmms\:\:Plugin`
- Live target before review: Insticksmodulen hittades inte
- Occurrences: `../../src/core/Plugin.cpp:219`

```text
src/core/Plugin.cpp:219
218: 	else
219: 	{
220: 		auto instantiationHook = reinterpret_cast<InstantiationHook>(pi.library->resolve("lmms_plugin_main"));
```

## 910. The plugin "%1" wasn't found or could not be loaded!
Reason: "%2"

- Transifex context: `lmms\:\:Plugin`
- Live target before review: Insticksmodulen "%1" hittades inte eller kunde inte läsas in! Orsak: "%2"
- Occurrences: `../../src/core/Plugin.cpp:220`

```text
src/core/Plugin.cpp:220
219: 	{
220: 		auto instantiationHook = reinterpret_cast<InstantiationHook>(pi.library->resolve("lmms_plugin_main"));
221: 		if (instantiationHook)
```

## 911. Error while loading plugin

- Transifex context: `lmms\:\:Plugin`
- Live target before review: Fel vid inläsning av insticksmodulen
- Occurrences: `../../src/core/Plugin.cpp:241`

```text
src/core/Plugin.cpp:241
240: 
241: 	return inst;
242: }
```

## 912. Failed to load plugin "%1"!

- Transifex context: `lmms\:\:Plugin`
- Live target before review: Det gick inte att läsa in insticksmodulen "%1"!
- Occurrences: `../../src/core/Plugin.cpp:242`

```text
src/core/Plugin.cpp:242
241: 	return inst;
242: }
243: 
```

## 913. Input gain

- Transifex context: `lmms\:\:ReverbSCControls`
- Live target before review: Ingångsförstärkning
- Occurrences: `../../plugins/ReverbSC/ReverbSCControls.cpp:38`

```text
plugins/ReverbSC/ReverbSCControls.cpp:38
37: 	m_effect( effect ),
38: 	m_inputGainModel( 0.0f, -60.0f, 15, 0.1f, this, tr( "Input gain" ) ),
39: 	m_sizeModel( 0.89f, 0.0f, 1.0f, 0.01f, this, tr( "Size" ) ),
```

## 914. Size

- Transifex context: `lmms\:\:ReverbSCControls`
- Live target before review: Rumsstorlek
- Occurrences: `../../plugins/ReverbSC/ReverbSCControls.cpp:39`

```text
plugins/ReverbSC/ReverbSCControls.cpp:39
38: 	m_inputGainModel( 0.0f, -60.0f, 15, 0.1f, this, tr( "Input gain" ) ),
39: 	m_sizeModel( 0.89f, 0.0f, 1.0f, 0.01f, this, tr( "Size" ) ),
40: 	m_colorModel( 10000.0f, 100.0f, 15000.0f, 0.1f, this, tr( "Color" ) ),
```

## 915. Color

- Transifex context: `lmms\:\:ReverbSCControls`
- Live target before review: Färg
- Occurrences: `../../plugins/ReverbSC/ReverbSCControls.cpp:40`

```text
plugins/ReverbSC/ReverbSCControls.cpp:40
39: 	m_sizeModel( 0.89f, 0.0f, 1.0f, 0.01f, this, tr( "Size" ) ),
40: 	m_colorModel( 10000.0f, 100.0f, 15000.0f, 0.1f, this, tr( "Color" ) ),
41: 	m_outputGainModel( 0.0f, -60.0f, 15, 0.1f, this, tr( "Output gain" ) )
```

## 916. Output gain

- Transifex context: `lmms\:\:ReverbSCControls`
- Live target before review: Utgångsförstärkning
- Occurrences: `../../plugins/ReverbSC/ReverbSCControls.cpp:41`

```text
plugins/ReverbSC/ReverbSCControls.cpp:41
40: 	m_colorModel( 10000.0f, 100.0f, 15000.0f, 0.1f, this, tr( "Color" ) ),
41: 	m_outputGainModel( 0.0f, -60.0f, 15, 0.1f, this, tr( "Output gain" ) )
42: {
```

## 917. Pause

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Pausa
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:41`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:41
40: 	// initialize bool models and set default values
41: 	m_pauseModel(false, this, tr("Pause")),
42: 	m_refFreezeModel(false, this, tr("Reference freeze")),
```

## 918. Reference freeze

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Frys referensen
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:42`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:42
41: 	m_pauseModel(false, this, tr("Pause")),
42: 	m_refFreezeModel(false, this, tr("Reference freeze")),
43: 
```

## 919. Waterfall

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Vattenfallsvisning
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:44`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:44
43: 
44: 	m_waterfallModel(false, this, tr("Waterfall")),
45: 	m_smoothModel(false, this, tr("Averaging")),
```

## 920. Averaging

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Medelvärdesbildning
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:45`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:45
44: 	m_waterfallModel(false, this, tr("Waterfall")),
45: 	m_smoothModel(false, this, tr("Averaging")),
46: 	m_stereoModel(false, this, tr("Stereo")),
```

## 921. Stereo

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Stereo
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:46`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:46
45: 	m_smoothModel(false, this, tr("Averaging")),
46: 	m_stereoModel(false, this, tr("Stereo")),
47: 	m_peakHoldModel(false, this, tr("Peak hold")),
```

## 922. Peak hold

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Håll kvar toppvärdet
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:47`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:47
46: 	m_stereoModel(false, this, tr("Stereo")),
47: 	m_peakHoldModel(false, this, tr("Peak hold")),
48: 
```

## 923. Logarithmic frequency

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Logaritmisk frekvens
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:49`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:49
48: 
49: 	m_logXModel(true, this, tr("Logarithmic frequency")),
50: 	m_logYModel(true, this, tr("Logarithmic amplitude")),
```

## 924. Logarithmic amplitude

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Logaritmisk amplitud
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:50`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:50
49: 	m_logXModel(true, this, tr("Logarithmic frequency")),
50: 	m_logYModel(true, this, tr("Logarithmic amplitude")),
51: 
```

## 925. Frequency range

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Frekvensområde
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:53`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:53
52: 	// default values of combo boxes are set after they are populated
53: 	m_freqRangeModel(this, tr("Frequency range")),
54: 	m_ampRangeModel(this, tr("Amplitude range")),
```

## 926. Amplitude range

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Amplitudomfång
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:54`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:54
53: 	m_freqRangeModel(this, tr("Frequency range")),
54: 	m_ampRangeModel(this, tr("Amplitude range")),
55: 	m_blockSizeModel(this, tr("FFT block size")),
```

## 927. FFT block size

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Blockstorlek för FFT
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:55`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:55
54: 	m_ampRangeModel(this, tr("Amplitude range")),
55: 	m_blockSizeModel(this, tr("FFT block size")),
56: 	m_windowModel(this, tr("FFT window type")),
```

## 928. FFT window type

- Transifex context: `lmms\:\:SaControls`
- Live target before review: FFT-fönstertyp
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:56`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:56
55: 	m_blockSizeModel(this, tr("FFT block size")),
56: 	m_windowModel(this, tr("FFT window type")),
57: 
```

## 929. Peak envelope resolution

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Upplösning för toppens envelop
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:59`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:59
58: 	// Advanced settings knobs
59: 	m_envelopeResolutionModel(0.25f, 0.1f, 3.0f, 0.05f, this, tr("Peak envelope resolution")),
60: 	m_spectrumResolutionModel(1.5f, 0.1f, 3.0f, 0.05f, this, tr("Spectrum display resolution")),
```

## 930. Spectrum display resolution

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Spektrumvisningens upplösning
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:60`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:60
59: 	m_envelopeResolutionModel(0.25f, 0.1f, 3.0f, 0.05f, this, tr("Peak envelope resolution")),
60: 	m_spectrumResolutionModel(1.5f, 0.1f, 3.0f, 0.05f, this, tr("Spectrum display resolution")),
61: 	m_peakDecayFactorModel(0.992f, 0.95f, 0.999f, 0.001f, this, tr("Peak decay multiplier")),
```

## 931. Peak decay multiplier

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Multiplikator för toppens avklingning
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:61`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:61
60: 	m_spectrumResolutionModel(1.5f, 0.1f, 3.0f, 0.05f, this, tr("Spectrum display resolution")),
61: 	m_peakDecayFactorModel(0.992f, 0.95f, 0.999f, 0.001f, this, tr("Peak decay multiplier")),
62: 	m_averagingWeightModel(0.15f, 0.01f, 0.5f, 0.01f, this, tr("Averaging weight")),
```

## 932. Averaging weight

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Vikt för medelvärdesbildning
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:62`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:62
61: 	m_peakDecayFactorModel(0.992f, 0.95f, 0.999f, 0.001f, this, tr("Peak decay multiplier")),
62: 	m_averagingWeightModel(0.15f, 0.01f, 0.5f, 0.01f, this, tr("Averaging weight")),
63: 	m_waterfallHeightModel(300.0f, 50.0f, 1000.0f, 50.0f, this, tr("Waterfall history size")),
```

## 933. Waterfall history size

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Vattenfallshistorikens längd
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:63`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:63
62: 	m_averagingWeightModel(0.15f, 0.01f, 0.5f, 0.01f, this, tr("Averaging weight")),
63: 	m_waterfallHeightModel(300.0f, 50.0f, 1000.0f, 50.0f, this, tr("Waterfall history size")),
64: 	m_waterfallGammaModel(0.30f, 0.10f, 1.00f, 0.05f, this, tr("Waterfall gamma correction")),
```

## 934. Waterfall gamma correction

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Vattenfallsvisningens gammakorrigering
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:64`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:64
63: 	m_waterfallHeightModel(300.0f, 50.0f, 1000.0f, 50.0f, this, tr("Waterfall history size")),
64: 	m_waterfallGammaModel(0.30f, 0.10f, 1.00f, 0.05f, this, tr("Waterfall gamma correction")),
65: 	m_windowOverlapModel(2.0f, 1.0f, 4.0f, 1.0f, this, tr("FFT window overlap")),
```

## 935. FFT window overlap

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Överlapp mellan FFT-fönster
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:65`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:65
64: 	m_waterfallGammaModel(0.30f, 0.10f, 1.00f, 0.05f, this, tr("Waterfall gamma correction")),
65: 	m_windowOverlapModel(2.0f, 1.0f, 4.0f, 1.0f, this, tr("FFT window overlap")),
66: 	m_zeroPaddingModel(2.0f, 0.0f, 4.0f, 1.0f, this, tr("FFT zero padding"))
```

## 936. FFT zero padding

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Nollutfyllnad för FFT
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:66`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:66
65: 	m_windowOverlapModel(2.0f, 1.0f, 4.0f, 1.0f, this, tr("FFT window overlap")),
66: 	m_zeroPaddingModel(2.0f, 0.0f, 4.0f, 1.0f, this, tr("FFT zero padding"))
67: {
```

## 937. Full (auto)

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Hela området (automatiskt)
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:70;../../plugins/SpectrumAnalyzer/SaControls.cpp:75`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:70
69: 	// FrequencyRange and AmplitudeRange defined in SaControls.h
70: 	m_freqRangeModel.addItem(tr("Full (auto)"));
71: 	m_freqRangeModel.addItem(tr("Audible"));
```

```text
plugins/SpectrumAnalyzer/SaControls.cpp:75
74: 	m_freqRangeModel.addItem(tr("High"));
75: 	m_freqRangeModel.setValue(m_freqRangeModel.findText(tr("Full (auto)")));
76: 
```

## 938. Audible

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Hörbart frekvensområde
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:71;../../plugins/SpectrumAnalyzer/SaControls.cpp:78;../../plugins/SpectrumAnalyzer/SaControls.cpp:81`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:71
70: 	m_freqRangeModel.addItem(tr("Full (auto)"));
71: 	m_freqRangeModel.addItem(tr("Audible"));
72: 	m_freqRangeModel.addItem(tr("Bass"));
```

```text
plugins/SpectrumAnalyzer/SaControls.cpp:78
77: 	m_ampRangeModel.addItem(tr("Extended"));
78: 	m_ampRangeModel.addItem(tr("Audible"));
79: 	m_ampRangeModel.addItem(tr("Loud"));
```

```text
plugins/SpectrumAnalyzer/SaControls.cpp:81
80: 	m_ampRangeModel.addItem(tr("Silent"));
81: 	m_ampRangeModel.setValue(m_ampRangeModel.findText(tr("Audible")));
82: 
```

## 939. Bass

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Bas
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:72`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:72
71: 	m_freqRangeModel.addItem(tr("Audible"));
72: 	m_freqRangeModel.addItem(tr("Bass"));
73: 	m_freqRangeModel.addItem(tr("Mids"));
```

## 940. Mids

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Mellanregister
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:73`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:73
72: 	m_freqRangeModel.addItem(tr("Bass"));
73: 	m_freqRangeModel.addItem(tr("Mids"));
74: 	m_freqRangeModel.addItem(tr("High"));
```

## 941. High

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Diskant
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:74`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:74
73: 	m_freqRangeModel.addItem(tr("Mids"));
74: 	m_freqRangeModel.addItem(tr("High"));
75: 	m_freqRangeModel.setValue(m_freqRangeModel.findText(tr("Full (auto)")));
```

## 942. Extended

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Utökat
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:77`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:77
76: 
77: 	m_ampRangeModel.addItem(tr("Extended"));
78: 	m_ampRangeModel.addItem(tr("Audible"));
```

## 943. Loud

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Hög ljudnivå
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:79`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:79
78: 	m_ampRangeModel.addItem(tr("Audible"));
79: 	m_ampRangeModel.addItem(tr("Loud"));
80: 	m_ampRangeModel.addItem(tr("Silent"));
```

## 944. Silent

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Låg ljudnivå
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:80`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:80
79: 	m_ampRangeModel.addItem(tr("Loud"));
80: 	m_ampRangeModel.addItem(tr("Silent"));
81: 	m_ampRangeModel.setValue(m_ampRangeModel.findText(tr("Audible")));
```

## 945. (High time res.)

- Transifex context: `lmms\:\:SaControls`
- Live target before review: (Hög tidsupplösning)
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:89`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:89
88: 		{
89: 			m_blockSizeModel.addItem((std::to_string(FFT_BLOCK_SIZES[i]) + " ").c_str() + tr("(High time res.)"));
90: 		}
```

## 946. (High freq. res.)

- Transifex context: `lmms\:\:SaControls`
- Live target before review: (Hög frekvensupplösning)
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:93`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:93
92: 		{
93: 			m_blockSizeModel.addItem((std::to_string(FFT_BLOCK_SIZES[i]) + " ").c_str() + tr("(High freq. res.)"));
94: 		}
```

## 947. Rectangular (Off)

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Rektangulär (Av)
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:103`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:103
102: 	// Window type order must match FFTWindow defined in fft_helpers.h
103: 	m_windowModel.addItem(tr("Rectangular (Off)"));
104: 	m_windowModel.addItem(tr("Blackman-Harris (Default)"));
```

## 948. Blackman-Harris (Default)

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Blackman-Harris (Standard)
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:104;../../plugins/SpectrumAnalyzer/SaControls.cpp:107`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:104
103: 	m_windowModel.addItem(tr("Rectangular (Off)"));
104: 	m_windowModel.addItem(tr("Blackman-Harris (Default)"));
105: 	m_windowModel.addItem(tr("Hamming"));
```

```text
plugins/SpectrumAnalyzer/SaControls.cpp:107
106: 	m_windowModel.addItem(tr("Hanning"));
107: 	m_windowModel.setValue(m_windowModel.findText(tr("Blackman-Harris (Default)")));
108: 
```

## 949. Hamming

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Hamming
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:105`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:105
104: 	m_windowModel.addItem(tr("Blackman-Harris (Default)"));
105: 	m_windowModel.addItem(tr("Hamming"));
106: 	m_windowModel.addItem(tr("Hanning"));
```

## 950. Hanning

- Transifex context: `lmms\:\:SaControls`
- Live target before review: Hanning
- Occurrences: `../../plugins/SpectrumAnalyzer/SaControls.cpp:106`

```text
plugins/SpectrumAnalyzer/SaControls.cpp:106
105: 	m_windowModel.addItem(tr("Hamming"));
106: 	m_windowModel.addItem(tr("Hanning"));
107: 	m_windowModel.setValue(m_windowModel.findText(tr("Blackman-Harris (Default)")));
```

## 951. Sample not found

- Transifex context: `lmms\:\:SampleClip`
- Live target before review: Ljudfilen hittades inte
- Occurrences: `../../src/core/SampleClip.cpp:330`

```text
src/core/SampleClip.cpp:330
329: 		_this.setAttribute("data", m_sample.toBase64());
330: 	}
331: 
```

## 952. Volume

- Transifex context: `lmms\:\:SampleTrack`
- Live target before review: Volym
- Occurrences: `../../src/tracks/SampleTrack.cpp:49`

```text
src/tracks/SampleTrack.cpp:49
48: 	Track(Track::Type::Sample, tc),
49: 	m_volumeModel(DefaultVolume, MinVolume, MaxVolume, 0.1f, this, tr("Volume")),
50: 	m_panningModel(DefaultPanning, PanningLeft, PanningRight, 0.1f, this, tr("Panning")),
```

## 953. Panning

- Transifex context: `lmms\:\:SampleTrack`
- Live target before review: Panorering
- Occurrences: `../../src/tracks/SampleTrack.cpp:50`

```text
src/tracks/SampleTrack.cpp:50
49: 	m_volumeModel(DefaultVolume, MinVolume, MaxVolume, 0.1f, this, tr("Volume")),
50: 	m_panningModel(DefaultPanning, PanningLeft, PanningRight, 0.1f, this, tr("Panning")),
51: 	m_mixerChannelModel(this),
```

## 954. Mixer channel

- Transifex context: `lmms\:\:SampleTrack`
- Live target before review: Mixerkanal
- Occurrences: `../../src/tracks/SampleTrack.cpp:51`

```text
src/tracks/SampleTrack.cpp:51
50: 	m_panningModel(DefaultPanning, PanningLeft, PanningRight, 0.1f, this, tr("Panning")),
51: 	m_mixerChannelModel(this),
52: 	m_audioBusHandle(tr("Sample track"), true, &m_volumeModel, &m_panningModel, &m_mutedModel),
```

## 955. Sample track

- Transifex context: `lmms\:\:SampleTrack`
- Live target before review: Ljudspår
- Occurrences: `../../src/tracks/SampleTrack.cpp:52;../../src/tracks/SampleTrack.cpp:55`

```text
src/tracks/SampleTrack.cpp:52
51: 	m_mixerChannelModel(this),
52: 	m_audioBusHandle(tr("Sample track"), true, &m_volumeModel, &m_panningModel, &m_mutedModel),
53: 	m_isPlaying(false)
```

```text
src/tracks/SampleTrack.cpp:55
54: {
55: 	setName(tr("Sample track"));
56: 	m_panningModel.setCenterValue(DefaultPanning);
```

## 956. empty

- Transifex context: `lmms\:\:Scale`
- Live target before review: tom
- Occurrences: `../../src/core/Scale.cpp:76`

```text
src/core/Scale.cpp:76
75: Scale::Scale() :
76: 	m_description(tr("empty"))
77: {
```

## 957. Bank

- Transifex context: `lmms\:\:Sf2Instrument`
- Live target before review: Bank
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:143`

```text
plugins/Sf2Player/Sf2Player.cpp:143
142: 	m_lastMidiPitch( -1 ),
143: 	m_lastMidiPitchRange( -1 ),
144: 	m_channel( 1 ),
```

## 958. Patch

- Transifex context: `lmms\:\:Sf2Instrument`
- Live target before review: Ljudprogram
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:144`

```text
plugins/Sf2Player/Sf2Player.cpp:144
143: 	m_lastMidiPitchRange( -1 ),
144: 	m_channel( 1 ),
145: 	m_bankNum( 0, 0, 999, this, tr("Bank") ),
```

## 959. Gain

- Transifex context: `lmms\:\:Sf2Instrument`
- Live target before review: Förstärkning
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:145`

```text
plugins/Sf2Player/Sf2Player.cpp:145
144: 	m_channel( 1 ),
145: 	m_bankNum( 0, 0, 999, this, tr("Bank") ),
146: 	m_patchNum( 0, 0, 127, this, tr("Patch") ),
```

## 960. Reverb

- Transifex context: `lmms\:\:Sf2Instrument`
- Live target before review: Efterklang
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:146`

```text
plugins/Sf2Player/Sf2Player.cpp:146
145: 	m_bankNum( 0, 0, 999, this, tr("Bank") ),
146: 	m_patchNum( 0, 0, 127, this, tr("Patch") ),
147: 	m_gain( 1.0f, 0.0f, 5.0f, 0.01f, this, tr( "Gain" ) ),
```

