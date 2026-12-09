# LMMS Swedish line review — rows 961–1010

- Reviewed all 50 sequential catalog rows against English source and product context.
- Also reviewed and synchronized 3 repeated context rows (two Slew Link labels and Multiband).
- 41 translation records changed across the 50 rows and duplicate contexts.
- Clarified soundfont filename error, waveform, SID voice toggle, reverb/chorus controls and Slew Distortion labels. Slew rate, crossover, envelope timing, DC offset, bias, shaping and oversampling labels were checked against plugin code and help.
- Placeholder check: all placeholders preserved. `l10n-lint`: 0 errors, 0 warnings, 1 informational length note for `Split`. `msgfmt`: 41 messages compiled. `svlang`: 0 anglicism and writing-rule findings; 50 naturalness checks scored 10/10. Hunspell candidates were manually reviewed.
- Transifex API upload returned HTTP 200; 41/41 changed records matched on direct readback. Full post-upload readback covered all 3,048 source and translation pairs; no unrelated concurrent updates detected.
