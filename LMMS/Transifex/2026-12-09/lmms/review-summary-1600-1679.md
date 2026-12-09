# LMMS Transifex – post 1600–1679

Alla 80 poster i uttaget har granskats rad för rad mot LMMS-källkoden och befintlig svensk terminologi. 16 måltexter korrigerades i Transifex API och lästes tillbaka en och en. Korrigeringarna gäller FreeBoy-volymetiketter, SO1/SO2-riktningar, frekvensförskjutarens omfattande HTML-hjälp, GIG-patch, granularreglage, controller rack och arpeggioetiketter.

Källkodsgranskningen bekräftade att FreeBoy använder SO1 för höger kanal och SO2 för vänster, GIG-patch är MIDI-ljudprogram, granularreglagen styr slumpad startposition, uppspelningshastighet och tidsintervall mellan ljudkorn, och arpeggiots GATE styr noternas längd. HTML-taggar och attribut i hjälptexten matchar källan; alla platshållare är bevarade.

QA: `msgfmt --check` lyckades; l10n-lint rapporterar 0 fel och 0 varningar (en informationsnotis om blandade citattecken avser HTML-attribut); svlang hittar inga anglicismer eller skrivregelfel. Hunspell lämnar tekniska produktnamn, etablerade musiktermer och ett antal sammansättningar att känna igen som fackord; inga uppenbara stavfel hittades.
