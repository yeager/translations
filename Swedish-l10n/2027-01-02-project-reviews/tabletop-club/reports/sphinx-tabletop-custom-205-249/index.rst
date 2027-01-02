Textkontroll
============

.. _config-cfg:

Referens 0
-------------------------

.. _file-type-3d:

Referens 1
-------------------------

.. _file-type-image:

Referens 2
-------------------------

.. _object-type-card:

Referens 3
-------------------------

Himmelsbakgrund

Himmelsbakgrunder är särskilda texturer som bestämmer hur miljön runt bordet ser ut.

Himmelsbakgrunder i Tabletop Club använder ekvirektangulär avbildning i stället för kubavbildning med sex bilder. Godot rekommenderar `det här verktyget <https://danilw.github.io/GLSL-howto/cubemap_to_panorama_js/cubemap_to_panorama.html>`_ för att omvandla kubavbildade himmelsbakgrunder till ekvirektangulära.

För bästa ljuskvalitet rekommenderas ett HDR-panorama. Tabletop Club stöder formaten Radiance HDR (``.hdr``) och OpenEXR (``.exr``).

Om himmelsbakgrunden är för ljus eller för mörk kan du ändra styrkan på omgivningsljuset från den. Ange värdet ``strength`` i filen :ref:`config-cfg`.

Bord

Ett bord är en :ref:`file-type-3d` som placeras i spelvärldens mitt och som spelarna kan lägga objekt på.

Till skillnad från egna objekt spelar den exporterade modellens position och skala roll. Tänk på följande när du exporterar modeller som ska användas som bord:

En enhet i den exporterade modellen = en centimeter (cm) i spelet.

Den lägsta vertikala position som kameran kan zooma till är ``0`` (på y- eller z-axeln beroende på vilket program du använder).

Bord har också ett antal handpositioner som servern tilldelar spelarna när de ansluter till spelet. Dessa handpositioner kan anges i filen ``config.cfg``:

Spelarna kan också måla på borden! Du kan ange storleken på målningsytan med egenskapen ``paint_plane`` i filen :ref:`config-cfg`.

Mall

Ett exempel på en mall i anteckningsboken som håller reda på
spelarnas poäng under flera omgångar.

En mall är en färdig sida för anteckningsboken i spelet. Den kan vara antingen en :ref:`file-type-image` eller en textfil (``.txt``).

Om mallen är en textfil liknar även själva sidan en textfil. Om den är en bild kan du skapa textrutor i filen ``config.cfg`` så att spelaren kan spara text ovanpå bilden.

Du kan välja mallen när du skapar en ny sida i anteckningsboken.

Textrutor i bildmallar kan konfigureras på följande sätt:

Filtyper

Bild

Format som stöds

Som standard stöder Tabletop Club alla bildformat som Godot stöder. En lista finns `här <https://docs.godotengine.org/en/stable/getting_started/workflow/assets/importing_images.html>`_.

UV-avbildningar

Varje objekt som använder en bild har något som kallas UV-avbildning. Den beskriver hur bilden ”viks” runt 3D-objektet. Minns du hur du fick vika ut olika former till plana mönster på matematiken? Det här är i princip motsatsen! Du behöver känna till UV-avbildningarna för att objektet ska se rätt ut i spelet!

Bildernas bredd och höjd spelar ingen roll så länge proportionerna är rätt!

Till skillnad från andra objekt använder kort två bilder, en för varje sida. Mer information finns i :ref:`object-type-card`.

Kub

Cylinder

3D-modell

3D-modeller kan exporteras från nästan alla program för 3D-modellering, bland annat Blender och Maya.

Tabletop Club stöder för närvarande följande 3D-filformat:

Collada (``.dae``)

glTF 2.0 (``.glb``, ``.gltf``)

Wavefront (``.obj``)

För enkelhetens skull anger spelet automatiskt objektets masscentrum (COM) när det importeras. Du kan dock bestämma hur masscentrum ska justeras i filen :ref:`config-cfg`.

``com_adjust = "off"``: Spelet justerar inte masscentrum. Det ligger vid (0, 0, 0).

``com_adjust = "volume"`` *(standard)*: Spelet använder mittpunkten i modellens omslutande låda som masscentrum. Den omslutande lådan, eller volymen, är det minsta rätblock som innehåller alla modellens hörnpunkter.

``com_adjust = "geometry"``: Spelet använder medelvärdet av alla modellens hörnpunkter som masscentrum.

Du kan också ange hur exakt modellens kollisionsform ska vara med egenskapen ``collision_mode`` i filen :ref:`config-cfg`.

``collision_mode = 0`` *(standard)*: Kollisionen använder en *konvex* form, vilket är enklast men också minst exakt. Om modellen är ihålig kan andra objekt inte komma in i den i det här läget.

``collision_mode = 1``: Kollisionen består av *flera konvexa* former. Det är något mer exakt men påverkar prestandan, beroende på modellens komplexitet.

Om modellens kollisioner inte fungerar som du förväntar dig rekommenderas att du byter till det här läget.

``collision_mode = 2``: Kollisionen använder en *konkav* form, vilket är helt exakt men också mest krävande för prestandan. På grund av begränsningar i spelmotorn kan konkava modeller inte kollidera med varandra.

Det här läget rekommenderas för modeller som ska låsas på en plats, till exempel miljöobjekt eller byggnader.

När du exporterar 3D-modeller med texturer ska texturerna finnas i samma mapp som den exporterade modellen. Du kan också behöva redigera filen manuellt för att kontrollera att texturerna inte läses in via en absolut sökväg. Annars fungerar inte texturerna när modellen importeras!


