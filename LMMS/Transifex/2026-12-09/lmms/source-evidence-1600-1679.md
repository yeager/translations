# Källkodskontext – LMMS-poster 1600–1679

- `plugins/FreeBoy/FreeBoy.cpp` anger SO1 som höger utgång och SO2 som vänster i textetiketterna och tillhörande routning.
- `plugins/FrequencyShifter/FrequencyShifterControlDialog.cpp` visar hjälpen som HTML. Översättningen bevarar alla taggar, attribut, radbrytningar och tekniska parameternamn; `insticksmodul` följer projektets termval.
- `plugins/GigPlayer/GigPlayer.cpp` kopplar patch till MIDI-programnummer 0–127, därför översätts `Choose patch` som `Välj ljudprogram`.
- `plugins/GranularPitchShifter/GranularPitchShifterControls.cpp` och `GranularPitchShifterEffect.cpp`: `Spray` flyttar slumpmässig läspunkt, `Jitter` varierar kornens hastighet, `Twitch` varierar tiden mellan nya korn, och `Spray Stereo` separerar deras slumpmässiga positioner mellan kanalerna.
- `src/gui/GuiApplication.cpp` använder `Preparing controller rack` vid uppstart.
- `src/gui/instrument/InstrumentFunctionViews.cpp` ger fulla hjälpetiketter för arpeggio-reglagen. `src/core/InstrumentFunctions.cpp` bekräftar att `Skip` hoppar över toner, `Miss` ändrar riktningen till slumpmässig och `Gate` bestämmer andelen av notintervallet då varje ton spelas.

Källor: https://github.com/LMMS/lmms/blob/master/plugins/FreeBoy/FreeBoy.cpp ; https://github.com/LMMS/lmms/blob/master/plugins/GigPlayer/GigPlayer.cpp ; https://github.com/LMMS/lmms/blob/master/plugins/GranularPitchShifter/GranularPitchShifterControls.cpp ; https://github.com/LMMS/lmms/blob/master/plugins/GranularPitchShifter/GranularPitchShifterEffect.cpp ; https://github.com/LMMS/lmms/blob/master/src/gui/instrument/InstrumentFunctionViews.cpp ; https://github.com/LMMS/lmms/blob/master/src/core/InstrumentFunctions.cpp
