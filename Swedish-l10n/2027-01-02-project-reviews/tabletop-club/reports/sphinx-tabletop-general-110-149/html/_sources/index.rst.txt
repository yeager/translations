Textkontroll
============

.. _downloading-tabletop-club-source:

Referens 0
-------------------------

.. _pull-request-workflow:

Referens 1
-------------------------

.. _why-modify-godot:

Referens 2
-------------------------

Om du hittar flera fel ska du skapa ett separat ärende för varje fel! Då kan vi enkelt hänvisa till enskilda fel.

Ta med så mycket information som möjligt i rapporten, bland annat hur felet återskapas och vilken plattform du kör spelet på. Bifoga om möjligt den senaste loggen så att vi kan kontrollera eventuella felmeddelanden. Du hittar spelets loggar i följande mappar:

Windows: ``%APPDATA%/Tabletop Club/logs/``

macOS: ``~/Library/Application Support/Tabletop Club/logs``

Linux: ``~/.local/share/Tabletop Club/logs/``

Om du vill bifoga en skärmbild från spelet som visar felet kan du trycka på :guilabel:`F3` för att visa felsökningsinformation och sedan på :guilabel:`F12` för att ta skärmbilden! Skärmbilder sparas under ``TabletopClub/screenshots`` i dokumentmappen.

Föreslå en funktion

Har du en idé som kan göra spelet bättre? Sök på `ärendesidan <issues page_>`_ på GitHub för att se om någon redan har föreslagit den. Om inte kan du `skapa ett ärende <post an issue_>`_. Beskriv idén, vilket problem den löser och eventuella alternativ du har funderat på. Vi vill göra spelet så bra som möjligt, så berätta gärna om din idé!

Ändra dokumentationen

Om det finns något i dokumentationen som du inte förstår eller som du tycker saknas får du gärna föreslå en ändring:

Du kan `skapa ett ärende <post an issue_>`_ med mallen för dokumentationsändringar och beskriva den ändring du vill ha.

Du kan klicka på GitHub-ikonen längst upp på sidan, klicka på knappen :guilabel:`suggest edit` och skapa en pull-förfrågan med dina ändringar!

Översätta projektet

Om du kan något annat språk än engelska kan du hjälpa till att översätta spelet och dokumentationen. Gå till projektets sida på `Hosted Weblate <https://hosted.weblate.org/engage/tabletop-club/>`_ och föreslå översättningar av projektets strängar till ditt språk!

Om ditt språk saknas i en komponent kan du lägga till det genom att rulla längst ned på komponentens sida och klicka på :guilabel:`Start new translation`.

Manuella pull-förfrågningar med översättningar kommer att stängas. Weblate har en egen förgrening av projektet och vi vill undvika sammanfogningskonflikter.

Översättningsstatus

Har du hittat ett ärende i `GitHub-förrådet <GitHub repository_>`_ som du tror att du kan lösa? Om du vill bidra direkt genom att ändra spelets kod kan du skapa en pull-förfrågan på GitHub för att få ändringarna sammanfogade! Mer information finns på sidan :ref:`pull-request-workflow`.

Föreslå resurser

Om ett ärende i `GitHub-förrådet <GitHub repository_>`_ kräver spelresurser för att lösas kan du svara i ärendet med en resurs. Det kan till exempel vara texturer, 3D-modeller, ljudeffekter eller musik som du har hittat på internet eller skapat själv!

Om resursen inte löser ett ärende men du ändå tror att den skulle vara användbar i Tabletop Club kan du i stället `skapa ett ärende <post an issue_>`_ med mallen för resursförslag!

Oavsett hur du föreslår resursen behöver du ange följande information:

Resursens namn.

Upphovspersonens namn.

Resursens licens. Tänk på att vi bara tar med resurser med öppna licenser, till exempel `CC BY-SA 3.0 <https://creativecommons.org/licenses/by-sa/3.0/>`_.

En URL där resursen kan hämtas. Adressen måste vara tillgänglig för alla och leda till en betrodd webbplats.

Kompilera från källkoden

Hämta Godot-förgreningen

Det första steget när du kompilerar spelet från grunden är att hämta och kompilera spelmotorn det använder: `Godot <https://godotengine.org/>`_. Godot är en fri spelmotor för 2D och 3D med öppen källkod. Den har alla funktioner vi behöver för att göra spelet, utom en…

Om du har använt Godot tidigare kanske du nu undrar: ”Om spelet använder Godot, kan vi inte bara hämta Godot från webbplatsen och importera projektet?” Inte riktigt. Vi har behövt lägga till lite egen kod i den vanliga versionen av Godot, så för att kompilera spelet måste vi hämta och kompilera `en modifierad version av Godot <https://github.com/drwhut/godot>`_. Om du vill veta varför vi har modifierat Godot kan du läsa :ref:`why-modify-godot`.

För att hämta den modifierade versionen av Godot behöver du ha ``git`` installerat på datorn (det kommer till nytta senare också). Använd sedan följande kommando i en terminal för att hämta Godot-förgreningen:

Texten efter ``-b`` anger vilken gren av förgreningen som hämtas. Du kan behöva byta gren beroende på vilken version av Tabletop Club du vill kompilera:

Tabletop Club-version

Godot-version

Git-gren

0.1.x

3.6.3

``tabletop-3.6.3``

0.2.x

Om du har svårt att kompilera Godot eller helt enkelt inte vill göra det finns färdigkompilerade binärfiler av Godot-förgreningen att hämta från dess `GitHub-förråd <https://github.com/drwhut/godot/releases>`_. När Godot är igång kan du gå direkt till :ref:`downloading-tabletop-club-source`.

.. _GitHub repository: https://github.com/drwhut/tabletop-club
.. _issues page: https://github.com/drwhut/tabletop-club/issues
.. _post an issue: https://github.com/drwhut/tabletop-club/issues/new/choose
