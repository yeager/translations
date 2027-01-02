Textkontroll
============

.. _coding-guidelines:

Referens 0
-------------------------

.. _compiling-from-source:

Referens 1
-------------------------

När du ändrar spelets scener och skript ska du följa både Godots `stilguide för GDScript <GDScript style guide_>`_ och följande riktlinjer. Det ger en enhetlig kod och underlättar för alla:

Använd endast GDScript för skript.

När du skriver kod ska redigeraren (Godots eller en extern redigerare) vara inställd på att använda tabulatorer i stället för mellanslag.

När du skapar ett nytt skript ska du använda mallen ``Copyright Notice`` i ``game/Scripts/Templates/CopyrightNotice.gd``.

Ange typer för variabler, argument och returvärden där det är möjligt.

När du skriver funktioner som varken är inbyggda (till exempel ``_ready()``) eller anropas av signaler (till exempel ``_on_*``) ska du lägga till en kommentar ovanför funktionen. Beskriv vad funktionen gör, dess eventuella returvärde och vilka argument den tar. Till exempel:

Rätta alla varningar som Godot visar i skripten.

När du skriver strängar som ska visas i gränssnittet ska du använda funktionen ``tr()`` så att texten kan översättas.

När du skapar nya scener ska du fylla i rotnodens beskrivning i redigeraren och förklara vad scenen gör. Fyll också i beskrivningar för de noder vars syfte inte är uppenbart.

Bidra

Arbetsflöde för pull-förfrågningar

Om du vill bidra direkt till projektet genom att rätta ett fel eller implementera en funktion behöver du skapa en **pull-förfrågan** i projektets `GitHub-förråd <GitHub repository_>`_. På den här sidan beskrivs stegen för att göra det!

Skapa en förgrening

Du kan tänka på en förgrening som att ta en sidoväg i en vägkorsning. Du arbetar vidare på sidovägen (din förgrening) medan huvudvägen (förrådets gren ``master``) fortsätter. Så småningom ansluter sidovägen till huvudvägen igen (en sammanfogning).

Du skapar en förgrening av Tabletop Clubs förråd på GitHub genom att gå till `GitHub-förrådet <GitHub repository_>`_ och klicka på knappen :guilabel:`Fork` uppe till höger. Då får du en egen kopia av förrådet som det ser ut just då. Du kan sedan klona förrådet till din dator med ``git clone``.

I det klonade förrådet pekar ``origin`` på din förgrening, som inte uppdateras automatiskt från det ursprungliga förrådet. För att kunna hämta uppdateringar därifrån kan du lägga till det ursprungliga förrådet som ett fjärrförråd med följande kommando:

När du behöver uppdatera grenen ``master`` i ditt lokala förråd kan du köra följande kommandon:

Du kan sedan uppdatera din förgrening på GitHub med dessa ändringar:

Hämta och kompilera Godot

Nu när du har en lokal kopia av förgreningen på datorn återstår ett steg innan du kan spela, redigera och testa spelet: hämta och kompilera den modifierade version av Godot som spelet använder. Följ anvisningarna i :ref:`compiling-from-source` fram till avsnittet där du hämtar spelet (det har du redan gjort!) för att få igång Godot.

Göra ändringar

Innan du börjar göra ändringar rekommenderas starkt att du skapar en gren i det lokala förrådet för felet eller funktionen du ska arbeta med:

Nu kan du börja arbeta med koden! I :ref:`coding-guidelines` finns riktlinjer för hur du ska skriva koden.

När du är klar ska du skapa en incheckning med ändringarna och skicka den till din förgrening med följande kommandon:

Skapa en pull-förfrågan

När du har gjort de ändringar du vill göra och testat dem grundligt kan du skicka dem till den egna grenen i din förgrening och skapa en pull-förfrågan!

Börja med att gå till det ursprungliga `GitHub-förrådet <GitHub repository_>`_ och klicka på :guilabel:`Pull requests` > :guilabel:`New pull request`. Kontrollera att du sammanfogar den egna grenen i din förgrening med grenen ``master`` i ``drwhut/tabletop-club``. Om GitHub inte hittar några problem kan du klicka på :guilabel:`Create pull request` och fylla i uppgifterna för pull-förfrågan.

Om pull-förfrågan rättar ett ärende ska du ange ärendenumret i den! Om den till exempel rättar ärende ``69`` kan du skriva: ``This PR fixes #69``.

När du har fyllt i pull-förfrågan kan du skicka in den!

Om vi ber dig att ändra pull-förfrågan kan du göra ändringarna lokalt på datorn och skicka incheckningarna till den egna grenen i din förgrening. De nya incheckningarna visas automatiskt i pull-förfrågan.

Lösa sammanfogningskonflikter

GitHub kanske inte låter oss sammanfoga pull-förfrågan med grenen ``master`` på grund av en konflikt mellan ``master`` och grenen i din förgrening. Gör då följande:

Uppdatera förgreningens gren ``master`` så att den är i fas med originalet:

Sammanfoga grenen ``master`` i ditt lokala förråd med den egna grenen:

Du kan också använda ``rebase`` i stället för ``merge`` här. Vi har ingen preferens, så använd det kommando du känner dig bekvämast med!

Nu uppstår samma sammanfogningskonflikter som hindrade pull-förfrågan från att sammanfogas. Du måste lösa dem innan du fortsätter.

Testa att dina ändringar fortfarande fungerar efter sammanfogningen.

Skicka sammanfogningsincheckningen och eventuella andra incheckningar till din förgrening.

Gå tillbaka till pull-förfrågan på GitHub och kontrollera att det inte finns några sammanfogningskonflikter.

Sätt att bidra

Rapportera ett fel

Kontrollera följande innan du rapporterar ett fel på GitHub:

Felet går att återskapa. Om du inte kan få felet att inträffa igen är det troligt att vi inte heller kan det, och då kan vi inte rätta det!

Felet har inte redan rapporterats. Gå till `ärendesidan <issues page_>`_ på GitHub och sök efter det där.

Rapportera ett fel genom att `skapa ett ärende <post an issue_>`_ på GitHub med mallen för felrapporter.

.. _GDScript style guide: https://docs.godotengine.org/en/stable/getting_started/scripting/gdscript/gdscript_styleguide.html
.. _GitHub repository: https://github.com/drwhut/tabletop-club
.. _issues page: https://github.com/drwhut/tabletop-club/issues
.. _post an issue: https://github.com/drwhut/tabletop-club/issues/new/choose
