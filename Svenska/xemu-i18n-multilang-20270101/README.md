# xemu – flerspråkighet och uppslagsmätning

Testet använder den oförändrade i18n.cc från ab2789c och projektets kataloggenerator. Svenska och en syntetisk zz-katalog byggdes från samma 300 källtexter. Testet verifierade svenska, syntetiska, engelska och okända språk samt återgång vid okänd text.

Windows-API:t simulerades på Linux. Uppslagsmätningen använder 41 unika menytexter från menubar.cc, 30 000 upprepningar och en identitetsfunktion som baslinje. results.txt innehåller mätningen. Detta är ett mikrotest av uppslagen. Det mäter ingen faktisk Windows- eller bildruteåtergivning.

Kör från katalogen med GNU C++, Python och msgfmt.

    python3 embed-mo-catalog.py msgfmt sv.po zz.po embedded.cc
    g++ -std=c++17 -O2 -D_WIN32 -I. i18n.cc embedded.cc test.cc -o test
    for lang in sv-SE zz en-US fr-FR; do ./test "$lang"; done
