# Källkodskontext – LMMS-poster 1920–1999

- `plugins/Lb302/Lb302.cpp`: vågformsval och verktygstips; `White noise wave` används för två knappar vars verktygstips anger exponentialvåg respektive vitt brus. LFO-panelens vågformer och förkortade reglageetiketter finns i `src/gui/LfoControllerDialog.cpp`.
- `src/core/main.cpp`: återställningsdialogen erbjuder att återställa projektet eller kasta bort återställningsdata; åtgärden tar bort återställda filer och kan inte ångras.
- `src/gui/MainWindow.cpp`: initiering av plugin- och filbläddrarens sidopanel, katalogerna Mina projekt, Mina samplingar, Mina förinställningar, Min hemmapp, samt Arkiv-menyns öppna/spara/import/export.
- `src/core/ConfigManager.cpp`: felmeddelanden vid tolkning och skrivning av konfigurationsfil.

Källor: https://github.com/LMMS/lmms/blob/master/plugins/Lb302/Lb302.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/LfoControllerDialog.cpp ; https://github.com/LMMS/lmms/blob/master/src/core/main.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/MainWindow.cpp ; https://github.com/LMMS/lmms/blob/master/src/core/ConfigManager.cpp
