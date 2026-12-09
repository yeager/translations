# LMMS source context review — rows 1011–1060

The Slew Distortion source and built-in help describe the distortion types and their audio behavior: Tanh, two fast soft-clip curves, sinusoidal wrapping, foldback, full/half/smooth rectification, and bit-depth reduction. The SlicerT code shows Note threshold, FadeOut duration, sample BPM, and a Slice snap selector with Off and beat divisions from 1/1 to 1/32. The stereo matrix exposes separate left/right channel coefficients. Track mute/solo are Boolean controls. The Vibed instrument has per-string volume/stiffness and pick-position controls.

Project loading and import messages were reviewed as user-facing status/errors. Preserved source punctuation, the leading/trailing spaces in concatenated strings, line breaks, and all `%1`/`%2`/`%3` placeholders. Synchronized the repeated Slice snap UI context. Other repeated exact strings in the inspected batch already had consistent translations.

Primary implementation references: LMMS `plugins/SlewDistortion/SlewDistortionControlDialog.cpp`, `plugins/SlewDistortion/SlewDistortionControls.cpp`, `plugins/SlicerT/SlicerT.cpp`, `plugins/StereoMatrix/StereoMatrixControls.cpp`, `src/core/Track.cpp`, and `plugins/Vibed/Vibed.cpp` on upstream master.
