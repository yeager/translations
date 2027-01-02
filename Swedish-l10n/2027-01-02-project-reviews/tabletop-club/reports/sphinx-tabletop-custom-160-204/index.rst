Textkontroll
============

.. _config-cfg:

Referens 0
-------------------------

.. _file-type-save:

Referens 1
-------------------------

.. _object-type-piece:

Referens 2
-------------------------

.. _object-type-speaker:

Referens 3
-------------------------

.. _object-type-timer:

Referens 4
-------------------------

.. _translating-the-project:

Referens 5
-------------------------

Listan över språk som spelet stöder finns i projektets `README-fil <https://github.com/drwhut/tabletop-club#languages>`_.

Om språket du översätter till inte finns i listan kan du tyvärr inte se resultatet i spelet. Du kan däremot hjälpa till att översätta hela projektet så att ditt språk får stöd! Mer information finns i :ref:`translating-the-project`.

De här översättningsfilerna hanteras annorlunda än andra konfigurationsfiler. Du kan bara ändra resursernas egenskaper ``name`` och ``desc`` i dem. Du kan inte heller använda jokertecken för att översätta flera resurser samtidigt.

Här är ett exempel på en norsk översättningsfil med namnet ``config.nb.cfg``:

Resurstyper

Objekt

Ett objekt i Tabletop Club är något i spelet som är dynamiskt, det vill säga styrs av fysikmotorn. Det finns flera olika objekttyper med egna specialfunktioner:

Spelbräde

Ett tomt schackbräde på ett bord.

Spelbräden är vanliga objekt utan specialfunktioner. De motsvarar därför :ref:`object-type-piece`, men har en egen kategori i objektmenyn.

Kort

Fem kort ligger i rad i en vit rektangel som föreställer spelarens
hand. Från vänster visas klöveress, ruteress, hjärteress, spaderess
och ett kort med baksidan uppåt. Texten ”player” visas framför
handen.

Kort är platta, rektangulära objekt som kan staplas. Deras särskilda funktion är att de kan läggas på en spelares hand, där bara den spelaren kan se kortets framsida.

Till skillnad från andra objekt kräver kort två separata texturer: en för framsidan och en för baksidan. Spelet registrerar varje textur i mappen ``cards/`` som ett korts framsida, men du måste ange var baksidan finns i filen ``config.cfg``.

Kort har också en fast tjocklek, så du behöver bara ange bredd och höjd.

Här är ett enkelt exempel som ger alla kort i mappen en textur för baksidan (i det här fallet ``BackFace.png``):

När kort ligger på andra spelares händer täcks framsidan med färgen från pixeln längst upp till vänster. Om dina kort har olika bakgrundsfärger kan du lägga till en ram längs framsidans kant så att andra spelare inte kan skilja korten åt.

Behållare

En röd plastmugg står nära hörnet på ett bord.

Behållare är särskilda objekt som kan rymma obegränsat många andra objekt, även andra behållare! De är ogenomskinliga, så du kan inte se objekten inuti dem. Du kan däremot titta i en behållare genom att högerklicka på den och välja :guilabel:`Titta inuti`. Då öppnas en dialogruta som visar innehållet.

Du lägger ett objekt i en behållare genom att röra vid behållaren med objektet. För att ta ut ett slumpmässigt objekt drar du snabbt från behållaren.

Behållare kan också ställas in så att de släpper ut föremål när de skakas med öppningen nedåt. Ange då ``shakable = true`` i filen :ref:`config-cfg`.

På bordet ligger tärningar i olika färger och med olika antal sidor.

Tärningar är objekt som får en slumpmässig orientering när de skakas.

De kan också ställas in så att de rapporterar olika värden beroende på orienteringen. Använd egenskapen ``face_values`` i filen :ref:`config-cfg`:

Om sidornas värden är korrekt konfigurerade kan spelaren enkelt kontrollera summan för flera kastade tärningar genom att markera och sedan högerklicka på dem. Summan visas överst i snabbmenyn.

Om ``face_values`` inte är konfigurerat rapporterar tärningen alltid värdet ``0``.

Spelpjäs

På bordet står två schackpjäser: en vit bonde och en svart drottning.

Spelpjäser är vanliga objekt utan specialfunktioner.

Högtalare

Vid bordets hörn står en stor grammofon i metall.

Högtalare är objekt som kan spela upp ljudspår. De kan ställas in för positionsbaserat ljud, så att ljudet varierar beroende på högtalarens placering i förhållande till kameran.

Tidtagare

Tidtagare är objekt som kan användas för nedräkning, som stoppur eller för att visa systemtiden. Om ett ljudspår har lästs in spelas det automatiskt upp när nedräkningen når 0.

Spelmark

På bordet ligger olika höga staplar av pokermarker
med värdena 1, 5, 10, 25 och 100.

Spelmarker är objekt som kan staplas vertikalt. De fogas samman när deras över- och undersidor rör vid varandra, på samma sätt som kort.

Ljud

Ljud kan spelas upp via antingen :ref:`object-type-speaker` eller :ref:`object-type-timer`.

Musik

Musikspår fungerar som ljud, men kan också ställas in för uppspelning i huvudmenyn. Se egenskapen ``main_menu`` i :ref:`config-cfg`.

Spel

Ett spel är en :ref:`file-type-save` som har förberetts så att spelarna direkt kan ställa i ordning bordet för ett visst spel.

Om en bild med samma namn finns bredvid sparfilen visas den bredvid sparfilen i spelet.


