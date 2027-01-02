Textkontroll
============

.. _asset-type-game:

Referens 0
-------------------------

.. _asset-type-music:

Referens 1
-------------------------

.. _asset-type-object:

Referens 2
-------------------------

.. _asset-type-skybox:

Referens 3
-------------------------

.. _asset-type-sound:

Referens 4
-------------------------

.. _asset-type-table:

Referens 5
-------------------------

.. _asset-type-template:

Referens 6
-------------------------

.. _file-type-3d:

Referens 7
-------------------------

.. _file-type-audio:

Referens 8
-------------------------

.. _file-type-image:

Referens 9
-------------------------

.. _file-type-save:

Referens 10
-------------------------

.. _object-type-board:

Referens 11
-------------------------

.. _object-type-card:

Referens 12
-------------------------

.. _object-type-container:

Referens 13
-------------------------

.. _object-type-dice:

Referens 14
-------------------------

.. _object-type-piece:

Referens 15
-------------------------

.. _object-type-speaker:

Referens 16
-------------------------

.. _object-type-timer:

Referens 17
-------------------------

.. _object-type-token:

Referens 18
-------------------------

Resurspaketets struktur

Platser för resurspaket

När Tabletop Club startar söker det efter resurspaket i vissa mappar. Om du vill att spelet ska importera ditt resurspaket behöver du placera det på någon av följande platser:

``<TABLETOPCLUB_INSTALL_FOLDER>/assets/``

``<DOWNLOADS>/TabletopClub/assets/``

``<DOCUMENTS>/TabletopClub/assets/``

``<DESKTOP>/TabletopClub/assets/``

Skapa ett resurspaket

Det är mycket enkelt att skapa ett resurspaket! Skapa bara en mapp i någon av mapparna ovan, så är du klar! Mappens namn blir resurspaketets namn.

Undermappar

Resurserna i varje resurspaket delas upp i olika undermappar beroende på resurstyp och vilken filtyp resurstypen kräver. Ett resurspaket behöver inte innehålla alla dessa undermappar.

Undermapp

Filtyp

Resurstyp

Objekttyp

``boards/``

:ref:`file-type-3d`

:ref:`asset-type-object`

:ref:`object-type-board`

``cards/``

:ref:`file-type-image`

:ref:`object-type-card`

``containers/``

:ref:`object-type-container`

``dice/d4/``

:ref:`object-type-dice`

``dice/d6/``

``dice/d8/``

``dice/d10/``

``dice/d12/``

``dice/d20/``

``games/``

:ref:`file-type-save`

:ref:`asset-type-game`

Ej tillämpligt

``music/``

:ref:`file-type-audio`

:ref:`asset-type-music`

``pieces/``

:ref:`object-type-piece`

``skyboxes/``

:ref:`asset-type-skybox`

``sounds/``

:ref:`asset-type-sound`

``speakers/``

:ref:`object-type-speaker`

``tables/``

:ref:`asset-type-table`

``templates/``

:ref:`file-type-image`, text

:ref:`asset-type-template`

``timers/``

:ref:`object-type-timer`

``tokens/cube/``

:ref:`object-type-token`

``tokens/cylinder/``

Konfigurationsfiler

config.cfg

Varje undermapp kan innehålla den här filen, där du kan ändra egenskaperna för undermappens resurser.

Här är ett exempel på en ``config.cfg``-fil:

Här är hela listan över egenskaper som du kan ändra i ``config.cfg``:

Egenskapsnamn

Datatyp

Används av

Standardvärde

Beskrivning

``author``

Text

Alla

``""``

Namnet på resursens upphovspersoner.

``back_face``

Kort

Filnamnet för kortets baksida. Texturen måste finnas i samma mapp. Om värdet är tomt används ingen textur för baksidan.

``bounce``

Tal

Bord

``0.5``

Anger hur högt objekt studsar från bordet. Värdet måste ligga mellan ``0.0`` (ingen studs) och ``1.0`` (full studs).

``collision_mode``

Objekt, bord

``0``

Bestämmer objektets kollisionsform. Mer information finns i :ref:`file-type-3d`.

``color``

Sträng

Objekt

``#ffffff``

Multiplicerar texturens färg med detta värde.

``com_adjust``

``"volume"``

Anger hur objektets masscentrum justeras automatiskt, om det alls ska justeras. Mer information finns i :ref:`file-type-3d`.

``default``

Booleskt värde

Himmelsbakgrunder, bord

``false``

Om värdet är ``true`` läses resursen in innan spelet startar. Om flera resurser har värdet ``true`` läses en av dem in slumpmässigt.

``desc``

Beskriver resursen mer utförligt.

``face_values``

Ordbok


