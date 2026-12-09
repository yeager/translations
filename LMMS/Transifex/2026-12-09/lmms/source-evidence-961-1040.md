# Källkodskontext – LMMS-rad 961–1040

- SoundFont-spelarens reglage följer SF2-instrumentets reverb- och chorus-parametrar.
- SID-inställningarna avser chipmodell, filter och SID-röster.
- SlewDistortion implementerar två signalvägar med bias, warp, crush, attack/release, dynamisk slew, likspänningsförskjutningsborttagning, delning och mix. Namnen i gränssnittet är kontroller vars parametrar framgår av `SlewDistortionControls`.
- SlicerT omfattar tröskel, uttoning, ursprungligt BPM och synkronisering av slicar.
- Song-varningen hänvisar till insticksmoduler; spårnamn och stereomatrisens kanalmappning behölls där svenska mål redan var korrekta.
- Källor: https://github.com/LMMS/lmms/tree/master/plugins/Sf2Player, https://github.com/LMMS/lmms/tree/master/plugins/SID, https://github.com/LMMS/lmms/tree/master/plugins/SlewDistortion, https://github.com/LMMS/lmms/tree/master/plugins/SlicerT och https://github.com/LMMS/lmms/tree/master/src/core.
