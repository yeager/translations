Textkontroll
============

.. _config-cfg:

Referens 0
-------------------------

.. _file-type-audio:

Referens 1
-------------------------

.. _file-type-image:

Referens 2
-------------------------

.. _object-type-card:

Referens 3
-------------------------

.. _object-type-speaker:

Referens 4
-------------------------

.. _object-type-timer:

Referens 5
-------------------------

.. _object-type-token:

Referens 6
-------------------------

.. _stacks-cfg:

Referens 7
-------------------------

.. _tutorial-adding-3d-models:

Referens 8
-------------------------

.. _tutorial-creating-asset-pack:

Referens 9
-------------------------

Lägga till ljudspår

Det är enkelt att lägga till egna ljudfiler i ett resurspaket. Skapa bara en mapp med namnet ``music`` eller ``sounds`` och lägg ljudfilerna i den. Därefter kan resurspaketet se ut ungefär så här:

Det finns en liten skillnad mellan ``music`` och ``sounds``: spår i ``music`` upprepas när de tar slut, men det gör inte spår i ``sounds``.

När spåren har importerats kan du spela upp dem i spelet via :ref:`object-type-speaker` eller :ref:`object-type-timer`.

Mer information finns i :ref:`file-type-audio`.

Lägga till bilder som kort och spelmarker

Den här handledningen visar hur du lägger till bilder i ett resurspaket för att skapa kort och spelmarker. Det är objekt i spelet som kan staplas på varandra. Om du vill lägga till en annan objekttyp kan du läsa :ref:`tutorial-adding-3d-models`.

Kort eller spelmarker?

Både kort och spelmarker kan staplas, men deras övriga funktioner skiljer sig lite åt. Om du är osäker på vilken objekttyp du vill skapa kan du läsa :ref:`object-type-card` och :ref:`object-type-token`.

Förbereda bilden

Innan vi lägger till bilden i resurspaketet behöver vi förbereda den så att den visas korrekt i spelet.

Förbereda kortbilder

Kortbilder kräver som tur är inte mycket förberedelse, eftersom bilden visas som den är i spelet! Det enda kravet är att varje kort har en egen bild. Det gäller även kortens baksidor.

Förbereda bilder för spelmarker

För spelmarker avbildas bilden på en 3D-form, antingen en kub eller en cylinder. Därför behöver du anpassa bilden till en så kallad UV-avbildning. Den färdiga bilden behöver alltså se ut så här:

**Kub:**

**Cylinder:**

Den färdiga bildens upplösning spelar ingen roll. Det är bara *proportionerna* som är viktiga. Mer information finns i :ref:`file-type-image`.

Lägga till bilderna i resurspaketet

När bilderna är förberedda kan vi lägga till dem i resurspaketet! Om du inte redan har ett kan du läsa :ref:`tutorial-creating-asset-pack`.

Skapa en mapp med namnet ``cards`` eller ``tokens`` i resurspaketet. För spelmarker behöver du också skapa en undermapp med namnet ``cube`` eller ``cylinder``, beroende på spelmarkens form. När mapparna finns kopierar du bara bilderna till respektive mapp, så här:

Konfigurera objektets storlek

Nu kan du starta spelet och se objekt med dina bilder på, men de har troligen fel storlek. Om du inte anger något annat antar spelet att objektet är 1 cm × 1 cm × 1 cm.

Vi kan ange objektets rätta storlek genom att skapa en :ref:`config-cfg`-fil bredvid bilderna i resursmappen. Skapa en fil med det namnet i filhanteraren och öppna den i valfri textredigerare! Här är några exempel på hur du anger objektens storlek:

Kort har alltid samma tjocklek, så ``scale`` för kort är alltid en ``Vector2`` med två tal i stället för en ``Vector3``.

På Windows kan du behöva kontrollera att filändelsen verkligen är ``.cfg`` och inte ``.txt``, eftersom Windows döljer filändelser som standard.

**Windows 10:** Klicka på :guilabel:`Visa` i Utforskaren och markera kryssrutan :guilabel:`Filnamnstillägg`.

**Windows 11:** Klicka på :guilabel:`Visa` i Utforskaren och sedan på menyn :guilabel:`Visa`. Kontrollera att kryssrutan :guilabel:`Filnamnstillägg` är markerad.

Konfigurera kortens baksidor

I filen :ref:`config-cfg` kan du också ange vilken bild spelet ska använda för kortens baksidor. Här används ``Back.png`` som exempel:

Grattis! Nu har du dina egna kort och spelmarker i spelet!

Om du vill konfigurera objekten ytterligare kan du läsa :ref:`object-type-card`, :ref:`object-type-token` och :ref:`config-cfg`.

Om du vill lägga till färdiga högar med kort och spelmarker i resurspaketet kan du läsa :ref:`stacks-cfg`.

Lägga till mallar för anteckningsboken

I Tabletop Club kan du hålla reda på exempelvis poäng eller rollpersoners egenskaper i anteckningsboken. Den lagrar text som finns kvar efter att du har avslutat spelet. Den här handledningen visar hur du skapar en mall som kan väljas när en ny sida läggs till i anteckningsboken.

Det finns två slags mallar för anteckningsboken: **textbaserade** och **bildbaserade**. Textbaserade sidor fungerar ungefär som vanliga textfiler. Spelaren får obegränsat med utrymme att skriva i, men sidorna kan vara mindre intuitiva att använda. Bildbaserade sidor har en bild i bakgrunden och ett antal fördefinierade textrutor i förgrunden som kan fyllas i var för sig.

Lägga till en textbaserad mall

Textbaserade mallar är mycket enkla att skapa. Du behöver bara en textfil (``.txt``) med önskad text, som du placerar i resurspaketets mapp ``templates``, så här:

Det är allt! Nu kan du öppna anteckningsboken i spelet och skapa en ny sida med mallen. Textfilens innehåll bör då visas på sidan.

Lägga till en bildbaserad mall


