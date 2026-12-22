# Hunspell exceptions

The delta was checked with the installed `sv_SE` dictionary. The 25 reported tokens are valid technical identifiers, film-format names, units, project terminology or established compounds:

- Numeric exposure values and unit: `-12.69`, `-19.79`, `-20.69`, `-5.30`, `-8.00`, `-9.00`, `EV`.
- Film formats and trade names: `15-perf`, `16mm`, `35mm`, `4x5`, `5-perf`, `65mm`, `6x6`, `6x7`, `6x9`, `8x10`, `IMAX`, `VistaVision`.
- Program identifiers preserved exactly: `IMAGE.ID`, `IMAGE.ID.NEXT`, `sRGB`.
- Technical/product compounds: `OpenCL-enheter`, `darktable`, `uttoningskant`.

`uttoningskant` follows darktable’s established Swedish usage for “fade-out border”. The full-file Hunspell output is retained as `2026-12-22-darktable-hunspell-full-unknown.txt`; it includes legacy names, code tokens and technical vocabulary from the already-reviewed upstream Swedish catalog.
