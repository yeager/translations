# Källkodskontext – LMMS-poster 1760–1839

- `src/gui/instrument/InstrumentTuningView.cpp` visar skalor, tangentmappningar och notintervall; `src/core/Microtuner.cpp` använder skalans intervall och tangentmappningens grundton. Hjälptexten i GUI anger att första, sista och grundnoten importeras från tangentmappningen.
- `plugins/Kicker/Kicker.cpp` använder start-/slutfrekvens, frekvenslutning, envelopplängd och envelopplutning för kickljudets syntes.
- `plugins/LOMM/LOMMControlDialog.cpp` visar kompressionsmängd, attack-/återhämtningstid, in-/utgångsvolym, uppåt-/nedåtkomprimering, delningsfrekvenser, band och respektive tröskelvärde, kompressionsgrad, attack och release.

Källor: https://github.com/LMMS/lmms/blob/master/src/gui/instrument/InstrumentTuningView.cpp ; https://github.com/LMMS/lmms/blob/master/src/core/Microtuner.cpp ; https://github.com/LMMS/lmms/blob/master/plugins/Kicker/Kicker.cpp ; https://github.com/LMMS/lmms/blob/master/plugins/LOMM/LOMMControlDialog.cpp
