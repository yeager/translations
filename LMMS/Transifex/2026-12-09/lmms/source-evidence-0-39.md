# Source evidence — LMMS rows 0–39

- About-dialogue text is defined in `src/gui/modals/about_dialog.ui`. The website link is a URL, so the Swedish target preserves the exact `https://lmms.io` address and the source HTML structure. The version line retains all five placeholders and its final period.
- The language notice means that the selected locale either lacks translation or is English. The revised Swedish wording keeps both sentences and clarifies that English is the native language.
- `include/AudioDummy.h` names a silent `AudioDummy` backend. `Tyst (ingen ljudutmatning)` describes its behavior in Swedish.
- `src/core/InstrumentFunctions.cpp` maps the note-stacking labels to chord intervals. Common shorthand such as `Maj7`, `m7`, and `sus4` is retained as music notation; the full labels `Major` and `minor` use Swedish `Dur` and `moll`.
- `Contributors ordered by number of commits` refers to Git commits; the translation uses the termbank-supported `incheckningar`.
