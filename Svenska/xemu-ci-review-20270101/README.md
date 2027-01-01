# xemu – Windows ARM64

CI-körning 53102264463 misslyckades vid kompilering av ui/xui/misc.hh. Verktygskedjan deklarerade snprintf globalt men saknade std::snprintf. Headern använder nu stdio.h och global snprintf för båda anropen.

Ändringen skickades till PR 2837. Ett lokalt C++17-test av formateringsfunktionen passerade med -Wall -Wextra -Werror. Windows ARM64 kunde inte byggas lokalt. Ny CI behöver verifiera ändringen på Windows.
