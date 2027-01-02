Textkontroll
============

.. _asset-type-table:

Referens 0
-------------------------

.. _config-cfg:

Referens 1
-------------------------

.. _custom-asset-tutorials:

Referens 2
-------------------------

.. _file-type-3d:

Referens 3
-------------------------

.. _object-type-board:

Referens 4
-------------------------

.. _object-type-container:

Referens 5
-------------------------

.. _object-type-dice:

Referens 6
-------------------------

.. _object-type-piece:

Referens 7
-------------------------

.. _object-type-speaker:

Referens 8
-------------------------

.. _object-type-timer:

Referens 9
-------------------------

.. _tutorial-adding-images:

Referens 10
-------------------------

.. _tutorial-creating-asset-pack:

Referens 11
-------------------------

Ljud

Tabletop Club stöder för närvarande följande ljudformat:

MP3 (``.mp3``)

Vorbis (``.ogg``)

Waveform (``.wav``)

Du kan läsa om vilket format som passar dig bäst på `sidan om ljudimport <https://docs.godotengine.org/en/stable/getting_started/workflow/assets/importing_audio_samples.html>`_ i Godots dokumentation.

Sparfil

Sparfiler används för att återställa ett sparat tillstånd i Tabletop Club. De har filändelsen ``.tc``.

För att skapa en sparfil i spelet öppnar du menyn och klickar på :guilabel:`Spara spelet`. Välj sedan ett namn för filen. Du kan läsa in tillståndet igen genom att klicka på :guilabel:`Läs in spelet` i samma meny.

När du sparar lägger spelet sparfilen i mappen ``<DOCUMENTS>/TabletopClub/saves`` tillsammans med en skärmbild som tas vid spartillfället.

Om du vill att skärmbilden ska vara utan gränssnittet kan du dölja det före sparningen genom att trycka på :guilabel:`F9`.

Resurspaket

För att göra egna resurser enklare att hantera och dela samlas de i **resurspaket**. Det är i princip mappar med en särskild struktur. Det här kapitlet beskriver specifikationen för egna resurser och resurspaketen som innehåller dem.

Om du bara vill hämta och installera resurspaket som andra har skapat kan du besöka det `officiella forumet <https://forum.tabletopclub.net/c/asset-packs>`_. Installationsanvisningar för resurspaket finns `här <https://forum.tabletopclub.net/t/about-the-asset-packs-category/13>`_.

Som referens kan du titta på resurspaketet Tabletop Club, som följer med spelet.

Lättbegripliga handledningar om att skapa resurser och resurspaket finns i :ref:`custom-asset-tutorials`.

Lägga till 3D-modeller som objekt

Den här handledningen visar hur du exporterar 3D-modeller från `Blender <https://www.blender.org/>`_ och lägger till dem i spelet. Om du vill lägga till stapelbara objekt som kort eller spelmarker kan du läsa :ref:`tutorial-adding-images`.

Om Blender

I den här handledningen används Blender för att exportera en modell som spelet kan använda. Om du redan använder ett annat program för 3D-modellering går det lika bra, så länge det kan exportera modellen till något av formaten i :ref:`file-type-3d`.

Om du inte har något program för 3D-modellering installerat rekommenderar jag varmt Blender. Det passar inte bara den här handledningen: det är gratis och enligt min ödmjuka åsikt ett av de bästa program med öppen källkod som någonsin har skapats! Du kan hämta det `på webbplatsen <https://www.blender.org/download/>`_.

Förbereda modellen

Vi utgår från att du redan har en 3D-modell i Blender. Om du inte har det kan du skapa en eller importera en modell från spelets mapp ``assets`` genom att gå till :guilabel:`File` > :guilabel:`Import`!

Det är mappen ``assets`` bredvid spelets körbara fil, inte den i din dokumentmapp.

När modellen visas i Blender börjar vi med att skala den till de mått vi vill ha i spelet. Grundregeln är:

**En enhet i Blender = 1 cm i Tabletop Club.**

Markera objektet i objektläge. Du kan sedan ange objektets skala i Blender på två sätt:

Tryck på :guilabel:`S` och flytta musen eller skriv ett tal för att ändra storleken. Du kan också trycka på :guilabel:`X`, :guilabel:`Y` eller :guilabel:`Z` för att ändra skalan längs en viss axel.

Dra ut pilen på höger sida vid axelverktyget i huvudvyn för att visa transformationsmenyn. Längst ned bör det finnas tre värden för objektets mått som du kan ändra.

Enheterna i transformationsmenyn påverkar inte den exporterade modellens storlek.

Ytterligare förberedelser för bord

Om modellen är en :ref:`asset-type-table` behöver vi till sist justera dess position i scenen.

Positionen spelar bara roll för bord. Objekt kan placeras var som helst i scenen, eftersom spelet centrerar dem automatiskt vid import.

Placera bordet genom att markera det i objektläge och trycka på :guilabel:`G`. Tryck sedan på :guilabel:`X`, :guilabel:`Y` eller :guilabel:`Z` innan du flyttar musen för att flytta bordet längs den axeln. Tänk på följande när du placerar det:

Bordet ska stå i scenens mitt.

Bordets yta ska ligga så nära ``z = 0`` som möjligt.

Exportera modellen

När du exporterar modeller kan du välja mellan flera format. För Tabletop Club rekommenderas glTF 2.0, både binärt (``.glb``) och separat (``.gltf``). Det finns dock fler alternativ. Alla format som stöds finns i :ref:`file-type-3d`.

Exportera modellen genom att klicka på :guilabel:`File` > :guilabel:`Export` > :guilabel:`glTF 2.0 (.glb/.gltf)`. Gå sedan till din resurspaketsmapp i dialogrutan (se :ref:`tutorial-creating-asset-pack` om du inte har någon). Vilken mapp du skapar och lägger den exporterade modellen i beror på vilka funktioner objektet ska ha:

:ref:`object-type-board`: ``MyAssetPack/boards``

:ref:`object-type-container`: ``MyAssetPack/containers``

:ref:`object-type-dice`: ``MyAssetPack/dice`` och sedan en undermapp efter tärningens antal sidor: ``d4``, ``d6``, ``d8``, ``d10``, ``d12`` eller ``d20``.

:ref:`object-type-piece`: ``MyAssetPack/pieces``

:ref:`object-type-speaker`: ``MyAssetPack/speakers``

:ref:`asset-type-table`: ``MyAssetPack/tables``

:ref:`object-type-timer`: ``MyAssetPack/timers``

Om du är osäker på vilken objekttyp modellen ska ha är :ref:`object-type-piece` ett säkert standardval, eftersom den inte har några specialfunktioner.

Läs mer

Nästa gång du startar spelet bör du nu kunna skapa din 3D-modell i spelet via menyn :guilabel:`Objekt`!

Om du vill konfigurera dina nya objekt kan du läsa :ref:`file-type-3d` och :ref:`config-cfg`.


