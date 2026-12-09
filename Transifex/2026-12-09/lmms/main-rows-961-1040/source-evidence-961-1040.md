## 961. Reverb room size
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: Rumsstorlek för efterklang
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:147`

```text
plugins/Sf2Player/Sf2Player.cpp:147
146: 	m_patchNum( 0, 0, 127, this, tr("Patch") ),
147: 	m_gain( 1.0f, 0.0f, 5.0f, 0.01f, this, tr( "Gain" ) ),
148: 	m_reverbOn( false, this, tr( "Reverb" ) ),
```

## 962. Reverb damping
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: Dämpning av efterklang
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:148`

```text
plugins/Sf2Player/Sf2Player.cpp:148
147: 	m_gain( 1.0f, 0.0f, 5.0f, 0.01f, this, tr( "Gain" ) ),
148: 	m_reverbOn( false, this, tr( "Reverb" ) ),
149: 	m_reverbRoomSize( FLUID_REVERB_DEFAULT_ROOMSIZE, 0, 1.0, 0.01f, this, tr( "Reverb room size" ) ),
```

## 963. Reverb width
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: Efterklangens stereobredd
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:149`

```text
plugins/Sf2Player/Sf2Player.cpp:149
148: 	m_reverbOn( false, this, tr( "Reverb" ) ),
149: 	m_reverbRoomSize( FLUID_REVERB_DEFAULT_ROOMSIZE, 0, 1.0, 0.01f, this, tr( "Reverb room size" ) ),
150: 	m_reverbDamping(FLUID_REVERB_DEFAULT_DAMP, 0, 1.f, 0.01f, this, tr("Reverb damping")),
```

## 964. Reverb level
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: Efterklangsnivå
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:150`

```text
plugins/Sf2Player/Sf2Player.cpp:150
149: 	m_reverbRoomSize( FLUID_REVERB_DEFAULT_ROOMSIZE, 0, 1.0, 0.01f, this, tr( "Reverb room size" ) ),
150: 	m_reverbDamping(FLUID_REVERB_DEFAULT_DAMP, 0, 1.f, 0.01f, this, tr("Reverb damping")),
151: 	m_reverbWidth( FLUID_REVERB_DEFAULT_WIDTH, 0, 1.0, 0.01f, this, tr( "Reverb width" ) ),
```

## 965. Chorus
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: Chorus
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:151`

```text
plugins/Sf2Player/Sf2Player.cpp:151
150: 	m_reverbDamping(FLUID_REVERB_DEFAULT_DAMP, 0, 1.f, 0.01f, this, tr("Reverb damping")),
151: 	m_reverbWidth( FLUID_REVERB_DEFAULT_WIDTH, 0, 1.0, 0.01f, this, tr( "Reverb width" ) ),
152: 	m_reverbLevel( FLUID_REVERB_DEFAULT_LEVEL, 0, 1.0, 0.01f, this, tr( "Reverb level" ) ),
```

- Existing reviewed LMMS TM evidence: “Apply chorus (if supported)” → “Aktivera körklang” in `tools/swedish-tm/sv-transifex-lmms-rows-2560-2639.tmx`.

## 966. Chorus voices
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: Antal röster i chorus
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:152`

```text
plugins/Sf2Player/Sf2Player.cpp:152
151: 	m_reverbWidth( FLUID_REVERB_DEFAULT_WIDTH, 0, 1.0, 0.01f, this, tr( "Reverb width" ) ),
152: 	m_reverbLevel( FLUID_REVERB_DEFAULT_LEVEL, 0, 1.0, 0.01f, this, tr( "Reverb level" ) ),
153: 	m_chorusOn( false, this, tr( "Chorus" ) ),
```

- Existing reviewed LMMS TM evidence: “Apply chorus (if supported)” → “Aktivera körklang” in `tools/swedish-tm/sv-transifex-lmms-rows-2560-2639.tmx`.

## 967. Chorus level
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: Chorusnivå
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:153`

```text
plugins/Sf2Player/Sf2Player.cpp:153
152: 	m_reverbLevel( FLUID_REVERB_DEFAULT_LEVEL, 0, 1.0, 0.01f, this, tr( "Reverb level" ) ),
153: 	m_chorusOn( false, this, tr( "Chorus" ) ),
154: 	m_chorusNum( FLUID_CHORUS_DEFAULT_N, 0, 10.0, 1.0, this, tr( "Chorus voices" ) ),
```

- Existing reviewed LMMS TM evidence: “Apply chorus (if supported)” → “Aktivera körklang” in `tools/swedish-tm/sv-transifex-lmms-rows-2560-2639.tmx`.

## 968. Chorus speed
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: Chorushastighet
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:154`

```text
plugins/Sf2Player/Sf2Player.cpp:154
153: 	m_chorusOn( false, this, tr( "Chorus" ) ),
154: 	m_chorusNum( FLUID_CHORUS_DEFAULT_N, 0, 10.0, 1.0, this, tr( "Chorus voices" ) ),
155: 	m_chorusLevel(FLUID_CHORUS_DEFAULT_LEVEL, 0, 10.f, 0.01f, this, tr("Chorus level")),
```

- Existing reviewed LMMS TM evidence: “Apply chorus (if supported)” → “Aktivera körklang” in `tools/swedish-tm/sv-transifex-lmms-rows-2560-2639.tmx`.

## 969. Chorus depth
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: Chorusdjup
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:155`

```text
plugins/Sf2Player/Sf2Player.cpp:155
154: 	m_chorusNum( FLUID_CHORUS_DEFAULT_N, 0, 10.0, 1.0, this, tr( "Chorus voices" ) ),
155: 	m_chorusLevel(FLUID_CHORUS_DEFAULT_LEVEL, 0, 10.f, 0.01f, this, tr("Chorus level")),
156: 	m_chorusSpeed(FLUID_CHORUS_DEFAULT_SPEED, 0.29f, 5.f, 0.01f, this, tr("Chorus speed")),
```

- Existing reviewed LMMS TM evidence: “Apply chorus (if supported)” → “Aktivera körklang” in `tools/swedish-tm/sv-transifex-lmms-rows-2560-2639.tmx`.

## 970. A soundfont %1 could not be loaded.
- Context: `lmms\:\:Sf2Instrument`
- Live target before review: SoundFont-filen %1 kunde inte läsas in.
- Occurrences: `../../plugins/Sf2Player/Sf2Player.cpp:409`

```text
plugins/Sf2Player/Sf2Player.cpp:409
408: 
409: 	bool loaded = false;
410: 	if (fluid_is_soundfont(filePath.c_str()))
```

## 971. Wave
- Context: `lmms\:\:SfxrInstrument`
- Live target before review: Vågform
- Occurrences: `../../plugins/Sfxr/Sfxr.cpp:345`

```text
plugins/Sfxr/Sfxr.cpp:345
344: 	m_hpFilCutSweepModel(0.0f, this, "HP Filter Cutoff Sweep"),
345: 	m_waveFormModel( static_cast<int>(SfxrWave::Square), 0, NumSfxrWaves-1, this, tr( "Wave" ) )
346: {
```

## 972. Cutoff frequency
- Context: `lmms\:\:SidInstrument`
- Live target before review: Brytfrekvens
- Occurrences: `../../plugins/Sid/SidInstrument.cpp:121`

```text
plugins/Sid/SidInstrument.cpp:121
120: 	// filter
121: 	m_filterFCModel( 1024.0f, 0.0f, 2047.0f, 1.0f, this, tr( "Cutoff frequency" ) ),
122: 	m_filterResonanceModel( 8.0f, 0.0f, 15.0f, 1.0f, this, tr( "Resonance" ) ),
```

## 973. Resonance
- Context: `lmms\:\:SidInstrument`
- Live target before review: Resonans
- Occurrences: `../../plugins/Sid/SidInstrument.cpp:122`

```text
plugins/Sid/SidInstrument.cpp:122
121: 	m_filterFCModel( 1024.0f, 0.0f, 2047.0f, 1.0f, this, tr( "Cutoff frequency" ) ),
122: 	m_filterResonanceModel( 8.0f, 0.0f, 15.0f, 1.0f, this, tr( "Resonance" ) ),
123: 	m_filterModeModel( static_cast<int>(FilterType::LowPass), 0, NumFilterTypes-1, this, tr( "Filter type" )),
```

## 974. Filter type
- Context: `lmms\:\:SidInstrument`
- Live target before review: Filtertyp
- Occurrences: `../../plugins/Sid/SidInstrument.cpp:123`

```text
plugins/Sid/SidInstrument.cpp:123
122: 	m_filterResonanceModel( 8.0f, 0.0f, 15.0f, 1.0f, this, tr( "Resonance" ) ),
123: 	m_filterModeModel( static_cast<int>(FilterType::LowPass), 0, NumFilterTypes-1, this, tr( "Filter type" )),
124: 
```

## 975. Voice 3 off
- Context: `lmms\:\:SidInstrument`
- Live target before review: Stäng av röst 3
- Occurrences: `../../plugins/Sid/SidInstrument.cpp:126`

```text
plugins/Sid/SidInstrument.cpp:126
125: 	// misc
126: 	m_voice3OffModel( false, this, tr( "Voice 3 off" ) ),
127: 	m_volumeModel( 15.0f, 0.0f, 15.0f, 1.0f, this, tr( "Volume" ) ),
```

## 976. Volume
- Context: `lmms\:\:SidInstrument`
- Live target before review: Volym
- Occurrences: `../../plugins/Sid/SidInstrument.cpp:127`

```text
plugins/Sid/SidInstrument.cpp:127
126: 	m_voice3OffModel( false, this, tr( "Voice 3 off" ) ),
127: 	m_volumeModel( 15.0f, 0.0f, 15.0f, 1.0f, this, tr( "Volume" ) ),
128: 	m_chipModel( static_cast<int>(ChipModel::MOS8580), 0, NumChipModels-1, this, tr( "Chip model" ) )
```

## 977. Chip model
- Context: `lmms\:\:SidInstrument`
- Live target before review: Chipmodell
- Occurrences: `../../plugins/Sid/SidInstrument.cpp:128`

```text
plugins/Sid/SidInstrument.cpp:128
127: 	m_volumeModel( 15.0f, 0.0f, 15.0f, 1.0f, this, tr( "Volume" ) ),
128: 	m_chipModel( static_cast<int>(ChipModel::MOS8580), 0, NumChipModels-1, this, tr( "Chip model" ) )
129: {
```

## 978. Type 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Typ 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:37`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:37
36: 	m_effect(effect),
37: 	m_distType1Model(this, tr("Type 1")),
38: 	m_distType2Model(this, tr("Type 2")),
```

## 979. Type 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Typ 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:38`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:38
37: 	m_distType1Model(this, tr("Type 1")),
38: 	m_distType2Model(this, tr("Type 2")),
39: 	m_drive1Model(0.0f, -24.f, 24.0f, 0.0001f, this, tr("Drive 1")),
```

## 980. Drive 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Drivning 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:39`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:39
38: 	m_distType2Model(this, tr("Type 2")),
39: 	m_drive1Model(0.0f, -24.f, 24.0f, 0.0001f, this, tr("Drive 1")),
40: 	m_drive2Model(0.0f, -24.f, 24.0f, 0.0001f, this, tr("Drive 2")),
```

## 981. Drive 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Drivning 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:40`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:40
39: 	m_drive1Model(0.0f, -24.f, 24.0f, 0.0001f, this, tr("Drive 1")),
40: 	m_drive2Model(0.0f, -24.f, 24.0f, 0.0001f, this, tr("Drive 2")),
41: 	m_slewUp1Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Up 1")),
```

## 982. Slew Up 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Stighastighet 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:41`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:41
40: 	m_drive2Model(0.0f, -24.f, 24.0f, 0.0001f, this, tr("Drive 2")),
41: 	m_slewUp1Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Up 1")),
42: 	m_slewUp2Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Up 2")),
```

## 983. Slew Up 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Stighastighet 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:42`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:42
41: 	m_slewUp1Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Up 1")),
42: 	m_slewUp2Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Up 2")),
43: 	m_slewDown1Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Down 1")),
```

## 984. Slew Down 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Fallhastighet 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:43`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:43
42: 	m_slewUp2Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Up 2")),
43: 	m_slewDown1Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Down 1")),
44: 	m_slewDown2Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Down 2")),
```

## 985. Slew Down 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Fallhastighet 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:44`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:44
43: 	m_slewDown1Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Down 1")),
44: 	m_slewDown2Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Down 2")),
45: 	m_bias1Model(0.0f, -2.0f, 2.0f, 0.0001f, this, tr("Bias 1")),
```

## 986. Bias 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Signalförskjutning 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:45`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:45
44: 	m_slewDown2Model(6.0f, -96.f, 6.0f, 0.0001f, this, tr("Slew Down 2")),
45: 	m_bias1Model(0.0f, -2.0f, 2.0f, 0.0001f, this, tr("Bias 1")),
46: 	m_bias2Model(0.0f, -2.0f, 2.0f, 0.0001f, this, tr("Bias 2")),
```

## 987. Bias 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Signalförskjutning 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:46`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:46
45: 	m_bias1Model(0.0f, -2.0f, 2.0f, 0.0001f, this, tr("Bias 1")),
46: 	m_bias2Model(0.0f, -2.0f, 2.0f, 0.0001f, this, tr("Bias 2")),
47: 	m_warp1Model(0.0f, 0.0f, 0.99f, 0.0001f, this, tr("Warp 1")),
```

## 988. Warp 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Kurvformning 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:47`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:47
46: 	m_bias2Model(0.0f, -2.0f, 2.0f, 0.0001f, this, tr("Bias 2")),
47: 	m_warp1Model(0.0f, 0.0f, 0.99f, 0.0001f, this, tr("Warp 1")),
48: 	m_warp2Model(0.0f, 0.0f, 0.99f, 0.0001f, this, tr("Warp 2")),
```

## 989. Warp 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Kurvformning 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:48`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:48
47: 	m_warp1Model(0.0f, 0.0f, 0.99f, 0.0001f, this, tr("Warp 1")),
48: 	m_warp2Model(0.0f, 0.0f, 0.99f, 0.0001f, this, tr("Warp 2")),
49: 	m_crush1Model(0.0f, 0.0f, 24.0f, 0.0001f, this, tr("Crush 1")),
```

## 990. Crush 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Krossningsgrad 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:49`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:49
48: 	m_warp2Model(0.0f, 0.0f, 0.99f, 0.0001f, this, tr("Warp 2")),
49: 	m_crush1Model(0.0f, 0.0f, 24.0f, 0.0001f, this, tr("Crush 1")),
50: 	m_crush2Model(0.0f, 0.0f, 24.0f, 0.0001f, this, tr("Crush 2")),
```

## 991. Crush 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Krossningsgrad 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:50`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:50
49: 	m_crush1Model(0.0f, 0.0f, 24.0f, 0.0001f, this, tr("Crush 1")),
50: 	m_crush2Model(0.0f, 0.0f, 24.0f, 0.0001f, this, tr("Crush 2")),
51: 	m_outVol1Model(0.0f, -24.0f, 24.0f, 0.0001f, this, tr("Out Vol 1")),
```

## 992. Out Vol 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Utgångsvolym 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:51`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:51
50: 	m_crush2Model(0.0f, 0.0f, 24.0f, 0.0001f, this, tr("Crush 2")),
51: 	m_outVol1Model(0.0f, -24.0f, 24.0f, 0.0001f, this, tr("Out Vol 1")),
52: 	m_outVol2Model(0.0f, -24.0f, 24.0f, 0.0001f, this, tr("Out Vol 2")),
```

## 993. Out Vol 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Utgångsvolym 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:52`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:52
51: 	m_outVol1Model(0.0f, -24.0f, 24.0f, 0.0001f, this, tr("Out Vol 1")),
52: 	m_outVol2Model(0.0f, -24.0f, 24.0f, 0.0001f, this, tr("Out Vol 2")),
53: 	m_attack1Model(2.0f, 0.01f, 200.0f, 0.01f, this, tr("Attack 1")),
```

## 994. Attack 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Attacktid 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:53`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:53
52: 	m_outVol2Model(0.0f, -24.0f, 24.0f, 0.0001f, this, tr("Out Vol 2")),
53: 	m_attack1Model(2.0f, 0.01f, 200.0f, 0.01f, this, tr("Attack 1")),
54: 	m_attack2Model(2.0f, 0.01f, 200.0f, 0.01f, this, tr("Attack 2")),
```

## 995. Attack 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Attacktid 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:54`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:54
53: 	m_attack1Model(2.0f, 0.01f, 200.0f, 0.01f, this, tr("Attack 1")),
54: 	m_attack2Model(2.0f, 0.01f, 200.0f, 0.01f, this, tr("Attack 2")),
55: 	m_release1Model(20.0f, 0.01f, 800.0f, 0.01f, this, tr("Release 1")),
```

## 996. Release 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Utklingningstid 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:55`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:55
54: 	m_attack2Model(2.0f, 0.01f, 200.0f, 0.01f, this, tr("Attack 2")),
55: 	m_release1Model(20.0f, 0.01f, 800.0f, 0.01f, this, tr("Release 1")),
56: 	m_release2Model(20.0f, 0.01f, 800.0f, 0.01f, this, tr("Release 2")),
```

## 997. Release 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Utklingningstid 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:56`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:56
55: 	m_release1Model(20.0f, 0.01f, 800.0f, 0.01f, this, tr("Release 1")),
56: 	m_release2Model(20.0f, 0.01f, 800.0f, 0.01f, this, tr("Release 2")),
57: 	m_dynamics1Model(0.0f, 0.0f, 1.0f, 0.0001f, this, tr("Dynamics 1")),
```

## 998. Dynamics 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Dynamik 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:57`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:57
56: 	m_release2Model(20.0f, 0.01f, 800.0f, 0.01f, this, tr("Release 2")),
57: 	m_dynamics1Model(0.0f, 0.0f, 1.0f, 0.0001f, this, tr("Dynamics 1")),
58: 	m_dynamics2Model(0.0f, 0.0f, 1.0f, 0.0001f, this, tr("Dynamics 2")),
```

## 999. Dynamics 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Dynamik 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:58`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:58
57: 	m_dynamics1Model(0.0f, 0.0f, 1.0f, 0.0001f, this, tr("Dynamics 1")),
58: 	m_dynamics2Model(0.0f, 0.0f, 1.0f, 0.0001f, this, tr("Dynamics 2")),
59: 	m_dynamicSlew1Model(0.0f, -8.0f, 8.0f, 0.0001f, this, tr("Dynamic Slew 1")),
```

## 1000. Dynamic Slew 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Dynamisk ändringshastighet 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:59`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:59
58: 	m_dynamics2Model(0.0f, 0.0f, 1.0f, 0.0001f, this, tr("Dynamics 2")),
59: 	m_dynamicSlew1Model(0.0f, -8.0f, 8.0f, 0.0001f, this, tr("Dynamic Slew 1")),
60: 	m_dynamicSlew2Model(0.0f, -8.0f, 8.0f, 0.0001f, this, tr("Dynamic Slew 2")),
```

## 1001. Dynamic Slew 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Dynamisk ändringshastighet 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:60`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:60
59: 	m_dynamicSlew1Model(0.0f, -8.0f, 8.0f, 0.0001f, this, tr("Dynamic Slew 1")),
60: 	m_dynamicSlew2Model(0.0f, -8.0f, 8.0f, 0.0001f, this, tr("Dynamic Slew 2")),
61: 	m_dcRemoveModel(true, this, tr("DC Offset Remover")),
```

## 1002. DC Offset Remover
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Ta bort likspänningsförskjutning
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:61`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:61
60: 	m_dynamicSlew2Model(0.0f, -8.0f, 8.0f, 0.0001f, this, tr("Dynamic Slew 2")),
61: 	m_dcRemoveModel(true, this, tr("DC Offset Remover")),
62: 	m_multibandModel(false, this, tr("Multiband")),
```

## 1003. Multiband
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Flerbandsläge
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:62`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:62
61: 	m_dcRemoveModel(true, this, tr("DC Offset Remover")),
62: 	m_multibandModel(false, this, tr("Multiband")),
63: 	m_oversamplingModel(0, 0, SLEWDIST_MAX_OVERSAMPLE_STAGES, this, tr("Oversample")),
```

## 1004. Oversample
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Översampling
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:63`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:63
62: 	m_multibandModel(false, this, tr("Multiband")),
63: 	m_oversamplingModel(0, 0, SLEWDIST_MAX_OVERSAMPLE_STAGES, this, tr("Oversample")),
64: 	m_splitModel(200.0f, 100.0f, 20000.0f, 0.1f, this, tr("Split")),
```

## 1005. Split
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Delningsfrekvens
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:64`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:64
63: 	m_oversamplingModel(0, 0, SLEWDIST_MAX_OVERSAMPLE_STAGES, this, tr("Oversample")),
64: 	m_splitModel(200.0f, 100.0f, 20000.0f, 0.1f, this, tr("Split")),
65: 	m_mix1Model(1.0f, 0.0f, 1.0f, 0.0001f, this, tr("Mix 1")),
```

## 1006. Mix 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Blandning 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:65`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:65
64: 	m_splitModel(200.0f, 100.0f, 20000.0f, 0.1f, this, tr("Split")),
65: 	m_mix1Model(1.0f, 0.0f, 1.0f, 0.0001f, this, tr("Mix 1")),
66: 	m_mix2Model(1.0f, 0.0f, 1.0f, 0.0001f, this, tr("Mix 2")),
```

## 1007. Mix 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Blandning 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:66`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:66
65: 	m_mix1Model(1.0f, 0.0f, 1.0f, 0.0001f, this, tr("Mix 1")),
66: 	m_mix2Model(1.0f, 0.0f, 1.0f, 0.0001f, this, tr("Mix 2")),
67: 	m_slewLink1Model(true, this, tr("Slew Link 1")),
```

## 1008. Slew Link 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Länka stig- och fallhastighet 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:67`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:67
66: 	m_mix2Model(1.0f, 0.0f, 1.0f, 0.0001f, this, tr("Mix 2")),
67: 	m_slewLink1Model(true, this, tr("Slew Link 1")),
68: 	m_slewLink2Model(true, this, tr("Slew Link 2"))
```

## 1009. Slew Link 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Länka stig- och fallhastighet 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:68`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:68
67: 	m_slewLink1Model(true, this, tr("Slew Link 1")),
68: 	m_slewLink2Model(true, this, tr("Slew Link 2"))
69: {
```

## 1010. Hard Clip
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Hård klippning
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:84;../../plugins/SlewDistortion/SlewDistortionControls.cpp:95`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:84
83: 	
84: 	m_distType1Model.addItem(tr("Hard Clip"));
85: 	m_distType1Model.addItem(tr("Tanh"));
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:95
94: 	
95: 	m_distType2Model.addItem(tr("Hard Clip"));
96: 	m_distType2Model.addItem(tr("Tanh"));
```

## 1011. Tanh
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Tanh
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:85;../../plugins/SlewDistortion/SlewDistortionControls.cpp:96`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:85
84: 	m_distType1Model.addItem(tr("Hard Clip"));
85: 	m_distType1Model.addItem(tr("Tanh"));
86: 	m_distType1Model.addItem(tr("Fast Soft Clip 1"));
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:96
95: 	m_distType2Model.addItem(tr("Hard Clip"));
96: 	m_distType2Model.addItem(tr("Tanh"));
97: 	m_distType2Model.addItem(tr("Fast Soft Clip 1"));
```

## 1012. Fast Soft Clip 1
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Snabb mjuk klippning 1
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:86;../../plugins/SlewDistortion/SlewDistortionControls.cpp:97`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:86
85: 	m_distType1Model.addItem(tr("Tanh"));
86: 	m_distType1Model.addItem(tr("Fast Soft Clip 1"));
87: 	m_distType1Model.addItem(tr("Fast Soft Clip 2"));
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:97
96: 	m_distType2Model.addItem(tr("Tanh"));
97: 	m_distType2Model.addItem(tr("Fast Soft Clip 1"));
98: 	m_distType2Model.addItem(tr("Fast Soft Clip 2"));
```

## 1013. Fast Soft Clip 2
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Snabb mjuk klippning 2
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:87;../../plugins/SlewDistortion/SlewDistortionControls.cpp:98`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:87
86: 	m_distType1Model.addItem(tr("Fast Soft Clip 1"));
87: 	m_distType1Model.addItem(tr("Fast Soft Clip 2"));
88: 	m_distType1Model.addItem(tr("Sinusoidal"));
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:98
97: 	m_distType2Model.addItem(tr("Fast Soft Clip 1"));
98: 	m_distType2Model.addItem(tr("Fast Soft Clip 2"));
99: 	m_distType2Model.addItem(tr("Sinusoidal"));
```

## 1014. Sinusoidal
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Sinusformad klippning
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:88;../../plugins/SlewDistortion/SlewDistortionControls.cpp:99`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:88
87: 	m_distType1Model.addItem(tr("Fast Soft Clip 2"));
88: 	m_distType1Model.addItem(tr("Sinusoidal"));
89: 	m_distType1Model.addItem(tr("Foldback"));
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:99
98: 	m_distType2Model.addItem(tr("Fast Soft Clip 2"));
99: 	m_distType2Model.addItem(tr("Sinusoidal"));
100: 	m_distType2Model.addItem(tr("Foldback"));
```

## 1015. Foldback
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Vikningsdistorsion
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:89;../../plugins/SlewDistortion/SlewDistortionControls.cpp:100`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:89
88: 	m_distType1Model.addItem(tr("Sinusoidal"));
89: 	m_distType1Model.addItem(tr("Foldback"));
90: 	m_distType1Model.addItem(tr("Full Rectify"));
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:100
99: 	m_distType2Model.addItem(tr("Sinusoidal"));
100: 	m_distType2Model.addItem(tr("Foldback"));
101: 	m_distType2Model.addItem(tr("Full Rectify"));
```

## 1016. Full Rectify
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Helvågslikriktning
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:90;../../plugins/SlewDistortion/SlewDistortionControls.cpp:101`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:90
89: 	m_distType1Model.addItem(tr("Foldback"));
90: 	m_distType1Model.addItem(tr("Full Rectify"));
91: 	m_distType1Model.addItem(tr("Half Rectify"));
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:101
100: 	m_distType2Model.addItem(tr("Foldback"));
101: 	m_distType2Model.addItem(tr("Full Rectify"));
102: 	m_distType2Model.addItem(tr("Half Rectify"));
```

## 1017. Half Rectify
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Halvvågslikriktning
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:91;../../plugins/SlewDistortion/SlewDistortionControls.cpp:102`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:91
90: 	m_distType1Model.addItem(tr("Full Rectify"));
91: 	m_distType1Model.addItem(tr("Half Rectify"));
92: 	m_distType1Model.addItem(tr("Smooth Rectify"));
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:102
101: 	m_distType2Model.addItem(tr("Full Rectify"));
102: 	m_distType2Model.addItem(tr("Half Rectify"));
103: 	m_distType2Model.addItem(tr("Smooth Rectify"));
```

## 1018. Smooth Rectify
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Mjuk helvågslikriktning
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:92;../../plugins/SlewDistortion/SlewDistortionControls.cpp:103`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:92
91: 	m_distType1Model.addItem(tr("Half Rectify"));
92: 	m_distType1Model.addItem(tr("Smooth Rectify"));
93: 	m_distType1Model.addItem(tr("Bitcrush"));
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:103
102: 	m_distType2Model.addItem(tr("Half Rectify"));
103: 	m_distType2Model.addItem(tr("Smooth Rectify"));
104: 	m_distType2Model.addItem(tr("Bitcrush"));
```

## 1019. Bitcrush
- Context: `lmms\:\:SlewDistortionControls`
- Live target before review: Bitdjupsreducering
- Occurrences: `../../plugins/SlewDistortion/SlewDistortionControls.cpp:93;../../plugins/SlewDistortion/SlewDistortionControls.cpp:104`

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:93
92: 	m_distType1Model.addItem(tr("Smooth Rectify"));
93: 	m_distType1Model.addItem(tr("Bitcrush"));
94: 	
```

```text
plugins/SlewDistortion/SlewDistortionControls.cpp:104
103: 	m_distType2Model.addItem(tr("Smooth Rectify"));
104: 	m_distType2Model.addItem(tr("Bitcrush"));
105: }
```

## 1020. Note threshold
- Context: `lmms\:\:SlicerT`
- Live target before review: Tröskelvärde för noter
- Occurrences: `../../plugins/SlicerT/SlicerT.cpp:60`

```text
plugins/SlicerT/SlicerT.cpp:60
59: SlicerT::SlicerT(InstrumentTrack* instrumentTrack)
60: 	: Instrument(instrumentTrack, &slicert_plugin_descriptor)
61: 	, m_noteThreshold(0.6f, 0.0f, 2.0f, 0.01f, this, tr("Note threshold"))
```

## 1021. FadeOut
- Context: `lmms\:\:SlicerT`
- Live target before review: Uttoningstid
- Occurrences: `../../plugins/SlicerT/SlicerT.cpp:61`

```text
plugins/SlicerT/SlicerT.cpp:61
60: 	: Instrument(instrumentTrack, &slicert_plugin_descriptor)
61: 	, m_noteThreshold(0.6f, 0.0f, 2.0f, 0.01f, this, tr("Note threshold"))
62: 	, m_fadeOutFrames(10.0f, 0.0f, 100.0f, 0.1f, this, tr("FadeOut"))
```

## 1022. Original bpm
- Context: `lmms\:\:SlicerT`
- Live target before review: Ljudfilens ursprungliga tempo
- Occurrences: `../../plugins/SlicerT/SlicerT.cpp:62`

```text
plugins/SlicerT/SlicerT.cpp:62
61: 	, m_noteThreshold(0.6f, 0.0f, 2.0f, 0.01f, this, tr("Note threshold"))
62: 	, m_fadeOutFrames(10.0f, 0.0f, 100.0f, 0.1f, this, tr("FadeOut"))
63: 	, m_originalBPM(1, 1, 999, this, tr("Original bpm"))
```

## 1023. Slice snap
- Context: `lmms\:\:SlicerT`
- Live target before review: Snäppstorlek
- Occurrences: `../../plugins/SlicerT/SlicerT.cpp:63`

```text
plugins/SlicerT/SlicerT.cpp:63
62: 	, m_fadeOutFrames(10.0f, 0.0f, 100.0f, 0.1f, this, tr("FadeOut"))
63: 	, m_originalBPM(1, 1, 999, this, tr("Original bpm"))
64: 	, m_sliceSnap(this, tr("Slice snap"))
```

## 1024. BPM sync
- Context: `lmms\:\:SlicerT`
- Live target before review: BPM-synkronisering
- Occurrences: `../../plugins/SlicerT/SlicerT.cpp:64`

```text
plugins/SlicerT/SlicerT.cpp:64
63: 	, m_originalBPM(1, 1, 999, this, tr("Original bpm"))
64: 	, m_sliceSnap(this, tr("Slice snap"))
65: 	, m_enableSync(false, this, tr("BPM sync"))
```

## 1025. Sample not found: %1
- Context: `lmms\:\:SlicerT`
- Live target before review: Ljudfilen hittades inte: %1
- Occurrences: `../../plugins/SlicerT/SlicerT.cpp:359`

```text
plugins/SlicerT/SlicerT.cpp:359
358: }
359: 
360: void SlicerT::loadSettings(const QDomElement& element)
```

## 1026. Tempo
- Context: `lmms\:\:Song`
- Live target before review: Tempo
- Occurrences: `../../src/core/Song.cpp:72`

```text
src/core/Song.cpp:72
71: 								this ) ) ),
72: 	m_tempoModel( DefaultTempo, MinTempo, MaxTempo, this, tr( "Tempo" ) ),
73: 	m_timeSigModel( this ),
```

## 1027. Master volume
- Context: `lmms\:\:Song`
- Live target before review: Huvudvolym
- Occurrences: `../../src/core/Song.cpp:75`

```text
src/core/Song.cpp:75
74: 	m_oldTicksPerBar( DefaultTicksPerBar ),
75: 	m_masterVolumeModel( 100, 0, 200, this, tr( "Master volume" ) ),
76: 	m_masterPitchModel( 0, -12, 12, this, tr( "Master pitch" ) ),
```

## 1028. Master pitch
- Context: `lmms\:\:Song`
- Live target before review: Huvudtonhöjd
- Occurrences: `../../src/core/Song.cpp:76`

```text
src/core/Song.cpp:76
75: 	m_masterVolumeModel( 100, 0, 200, this, tr( "Master volume" ) ),
76: 	m_masterPitchModel( 0, -12, 12, this, tr( "Master pitch" ) ),
77: 	m_nLoadingTrack( 0 ),
```

## 1029. Aborting project load
- Context: `lmms\:\:Song`
- Live target before review: Avbryter inläsning av projekt
- Occurrences: `../../src/core/Song.cpp:1040`

```text
src/core/Song.cpp:1040
1039: 		if (dataFile.hasLocalPlugins())
1040: 		{
1041: 			cantLoadProject = true;
```

## 1030. Project file contains local paths to plugins, which could be used to run malicious code.
- Context: `lmms\:\:Song`
- Live target before review: Projektfilen innehåller lokala sökvägar till insticksmoduler som kan användas för att köra skadlig kod.
- Occurrences: `../../src/core/Song.cpp:1041`

```text
src/core/Song.cpp:1041
1040: 		{
1041: 			cantLoadProject = true;
1042: 
```

## 1031. Can't load project: Project file contains local paths to plugins.
- Context: `lmms\:\:Song`
- Live target before review: Det går inte att läsa in projektet: Projektfilen innehåller lokala sökvägar till insticksmoduler.
- Occurrences: `../../src/core/Song.cpp:1046`

```text
src/core/Song.cpp:1046
1045: 				QMessageBox::critical(nullptr, tr("Aborting project load"),
1046: 					tr("Project file contains local paths to plugins, which could be used to "
1047: 						"run malicious code."));
```

## 1032. LMMS Error report
- Context: `lmms\:\:Song`
- Live target before review: LMMS-felrapport
- Occurrences: `../../src/core/Song.cpp:1198`

```text
src/core/Song.cpp:1198
1197: 
1198: 	if ( hasErrors())
1199: 	{
```

## 1033.  (repeated %1 times)
- Context: `lmms\:\:Song`
- Live target before review:  (upprepas %1 gånger)
- Occurrences: `../../src/core/Song.cpp:1491`

```text
src/core/Song.cpp:1491
1490: }
1491: 
1492: 
```

## 1034. The following errors occurred while loading: 
- Context: `lmms\:\:Song`
- Live target before review: Följande fel inträffade vid inläsningen: 
- Occurrences: `../../src/core/Song.cpp:1498`

```text
src/core/Song.cpp:1498
1497: }
1498: 
1499: 
```

## 1035. Width
- Context: `lmms\:\:StereoEnhancerControls`
- Live target before review: Bredd
- Occurrences: `../../plugins/StereoEnhancer/StereoEnhancerControls.cpp:37`

```text
plugins/StereoEnhancer/StereoEnhancerControls.cpp:37
36: 		m_effect( _eff ),
37: 		m_widthModel(0.0f, 0.0f, 180.0f, 1.0f, this, tr( "Width" ) )
38: {
```

## 1036. Left to Left
- Context: `lmms\:\:StereoMatrixControls`
- Live target before review: Vänster till vänster
- Occurrences: `../../plugins/StereoMatrix/StereoMatrixControls.cpp:37`

```text
plugins/StereoMatrix/StereoMatrixControls.cpp:37
36: 		m_effect( _eff ),
37: 		m_llModel( 1.0f, -1.0f, 1.0f, 0.01f, this, tr( "Left to Left" ) ),
38: 		m_lrModel( 0.0f, -1.0f, 1.0f, 0.01f, this, tr( "Left to Right" ) ),
```

## 1037. Left to Right
- Context: `lmms\:\:StereoMatrixControls`
- Live target before review: Vänster till höger
- Occurrences: `../../plugins/StereoMatrix/StereoMatrixControls.cpp:38`

```text
plugins/StereoMatrix/StereoMatrixControls.cpp:38
37: 		m_llModel( 1.0f, -1.0f, 1.0f, 0.01f, this, tr( "Left to Left" ) ),
38: 		m_lrModel( 0.0f, -1.0f, 1.0f, 0.01f, this, tr( "Left to Right" ) ),
39: 		m_rlModel( 0.0f, -1.0f, 1.0f, 0.01f, this, tr( "Right to Left" ) ),
```

## 1038. Right to Left
- Context: `lmms\:\:StereoMatrixControls`
- Live target before review: Höger till vänster
- Occurrences: `../../plugins/StereoMatrix/StereoMatrixControls.cpp:39`

```text
plugins/StereoMatrix/StereoMatrixControls.cpp:39
38: 		m_lrModel( 0.0f, -1.0f, 1.0f, 0.01f, this, tr( "Left to Right" ) ),
39: 		m_rlModel( 0.0f, -1.0f, 1.0f, 0.01f, this, tr( "Right to Left" ) ),
40: 		m_rrModel( 1.0f, -1.0f, 1.0f, 0.01f, this, tr( "Right to Right" ) )
```

## 1039. Right to Right
- Context: `lmms\:\:StereoMatrixControls`
- Live target before review: Höger till höger
- Occurrences: `../../plugins/StereoMatrix/StereoMatrixControls.cpp:40`

```text
plugins/StereoMatrix/StereoMatrixControls.cpp:40
39: 		m_rlModel( 0.0f, -1.0f, 1.0f, 0.01f, this, tr( "Right to Left" ) ),
40: 		m_rrModel( 1.0f, -1.0f, 1.0f, 0.01f, this, tr( "Right to Right" ) )
41: {
```

## 1040. Mute
- Context: `lmms\:\:Track`
- Live target before review: Tysta
- Occurrences: `../../src/core/Track.cpp:54`

```text
src/core/Track.cpp:54
53: 	, m_trackContainer(tc)
54: 	, m_type(type)
55: 	, m_name()
```

## Extra DSP evidence for Drive and Bias

The control definitions set Drive in dB and Bias in the range −2…2 in `plugins/SlewDistortion/SlewDistortionControls.cpp`. The DSP multiplies the signal by Drive, adds Bias, then performs wave shaping:

```text

493: 	const std::array<float, 4> drive = {drive1, drive1, drive2, drive2};

520: 		const std::array<float, 4> bias = {m_trueBias1, m_trueBias1, m_trueBias2, m_trueBias2};

566: 				float biasedIn = m_slewOut[i] * drive[i] + bias[i];

567: 				float distIn = (biasedIn - std::copysign(warp[i] / crush[i], biasedIn)) / (1.f - warp[i]);

```

