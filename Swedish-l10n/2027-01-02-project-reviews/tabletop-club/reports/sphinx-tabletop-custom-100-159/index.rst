Textkontroll
============

.. _asset-type-table:

Referens 0
-------------------------

.. _asset-type-template:

Referens 1
-------------------------

.. _object-type-card:

Referens 2
-------------------------

.. _object-type-dice:

Referens 3
-------------------------

.. _object-type-token:

Referens 4
-------------------------

Tärningar

``{}``

Anger vilka rotationer som motsvarar vilka värden på tärningens sidor. Mer information finns i :ref:`object-type-dice`.

``hands``

Fält

``[]``

Positionerna för spelarnas korthänder runt bordet. Mer information finns i :ref:`asset-type-table`.

``ignore``

Om värdet är ``true`` ignorerar spelet den här resursen när resurspaketet importeras.

``license``

Licensen som resursen distribueras under.

``main_menu``

Musik, objekt

Om värdet är ``true`` kan objekt dyka upp i huvudmenyn och musik spelas där.

``mass``

``1.0``

Objektets massa i gram (g) när det skapas i spelet. Ange gärna detta värde för mer realistiska kollisioner i fysiksimuleringen.

``modified_by``

Namnen på de personer som har ändrat resursen.

``name``

``<FILE_NAME>``

Resursens namn. Måste vara unikt inom resurstypen.

``paint_plane``

Vector2

``Vector2(100.0, 100.0)``

Längden och bredden på det plan där spelarna kan måla på bordet. Planet har sitt centrum i origo.

``rotation``

Vector3

Himmelsbakgrunder

``Vector3(0.0, 0.0, 0.0)``

Roterar himmelsbakgrunden ett antal grader runt X-, Y- och Z-axlarna.

``scale``

Objekt (utom kort)

``Vector3(1.0, 1.0, 1.0)``

Skalar objektet längs X- (bredd), Y- (höjd) och Z-axeln (tjocklek) i centimeter (cm). För objekt som använder egna 3D-modeller motsvarar detta värde oftast inte objektets slutliga storlek.

``Vector2(1.0, 1.0)``

Skalar kortet längs X- (bredd) och Z-axeln (höjd) i centimeter (cm).

``sfx``

``"generic"``

Bestämmer hur objektet låter när det kolliderar med bordet. Möjliga värden är: ``"generic"``, ``"glass"``, ``"glass_heavy"``, ``"glass_light"``, ``"metal"``, ``"metal_heavy"``, ``"metal_light"``, ``"soft"``, ``"soft_heavy"``, ``"tin"``, ``"wood"``, ``"wood_heavy"``, ``"wood_light"``.

``shakable``

Behållare

Om värdet är ``true`` släpper behållaren ut slumpmässiga föremål när den skakas med öppningen nedåt.

``strength``

Styrkan på omgivningsljuset från himmelsbakgrunden.

``suit``, ``value``

Tal, text

Kort, spelmarker

``null``

Ett värde för ett stapelbart objekt som gör att det kan sorteras i en hög.

``textboxes``

Mallar

Används för att skapa textrutor i bildmallar. Mer information finns i :ref:`asset-type-template`.

``url``

URL:en som resursen ursprungligen kommer från.

stacks.cfg

För objekt av typerna :ref:`object-type-card` och :ref:`object-type-token` kan du lägga till den här filen för att skapa färdiga högar av objekten i resurspaketet. Ett bra exempel är att lägga till färdiga kortlekar i spelet.

Här är ett exempel på en ``stacks.cfg``-fil:

Översättningar

Du kan också översätta namn och beskrivningar för resurserna i resurspaketet! Använd separata konfigurationsfiler för varje språk. Filnamnet ska vara ``config.<locale>.cfg``, där ``<locale>`` är språkets `lokalkod <https://docs.godotengine.org/en/stable/tutorials/i18n/locales.html>`_.


