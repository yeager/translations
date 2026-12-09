# LMMS källkodskontext, rader 1281–1360

Kompressorns parametrar, tooltips, detektormodeller och MIDI-styrenhetsdialog granskades direkt i `CompressorControlDialog.cpp` och `ControllerConnectionDialog.cpp`. Detta bekräftade att `Range` avser maximal förstärknings-/nivåminskning, `RMS Size` storleken på bufferten, ratio kompressionsförhållandet och att MIDI-portmenyn väljer enheter att ta emot händelser från. Cykelvarningen gäller återkoppling i styrenhetskopplingar.
