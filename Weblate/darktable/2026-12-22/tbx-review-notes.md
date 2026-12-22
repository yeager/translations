# TM and TBX review

The three available Swedish TMX files (`sv-weblate.tmx`, `sv-gnome.tmx`, `sv-crowdin.tmx`) were scanned for exact source matches to the 24 new strings. No exact matches were found; no uncertain TM suggestions were used.

The global Swedish FOSS TBX was parsed. Relevant exact term entries include `Image ID` → `Bild-ID`, `Memory` → `Minne`, `Safety margin` → `Säkerhetsmarginal`, and `GPU` → `Grafikprocessor`. `Bild-ID`, `minne` and `säkerhetsmarginal` are used. The acronym `GPU` is retained because it is a technical identifier and is used consistently throughout darktable’s existing Swedish UI; the English string `OpenCL` is likewise preserved. Film-format labels remain standardized technical names.
