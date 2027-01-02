Textkontroll
============

**OpenBSD**

**openSUSE**

**NetBSD**

För ljudstöd kan du välja att installera ``pulseaudio``.

**Solus**

För att kompilera motorn öppnar du en terminal, byter till rotkatalogen för motorns kod och kör:

Om kompileringen lyckas placeras binärfilen i ``godot/bin/`` med namnet ``godot.x11.opt.tools.32`` eller ``godot.x11.opt.tools.64``. Som standard bygger SCons en binärfil för din processorarkitektur. Du kan ändra detta genom att lägga till ``bits=64`` eller ``bits=32`` i kommandot ovan.

Om du vill kompilera med Clang i stället för GCC använder du följande kommando:

Hämta Tabletop Club

Du kan hämta Godot-projektet Tabletop Club på två sätt. Antingen hämtar du en komprimerad kopia av källkoden för en viss version från sidan med `utgåvor <https://github.com/drwhut/tabletop-club/releases>`_ på GitHub och packar upp den. Eller, om du känner dig äventyrlig, hämtar du den senaste källkoden från grenen ``master`` med följande kommando:

Hämta GDNative-insticksmodulen för WebRTC

Eftersom Tabletop Clubs flerspelarläge använder WebRTC behöver du hämta insticksmodulen för WebRTC till Godot. Följ dessa anvisningar för att installera den:

Hämta den senaste utgåvan (inte en förhandsutgåva!) av insticksmodulen från `förrådet <https://github.com/godotengine/webrtc-native/releases>`_. Hämta filen ``gdnative-webrtc_native``, inte ``extension-webrtc_native``.

Öppna den komprimerade filen och placera mappen ``addons/`` i ``tabletop-club/game/``. Därefter ska filen ``tabletop-club/game/addons/webrtc_native/webrtc_native.tres`` finnas.

Köra Tabletop Club i Godots redigerare

Starta den körbara fil du kompilerade i ``godot/bin/`` för att öppna Godots projekthanterare. Importera projektet genom att klicka på knappen :guilabel:`Import` och välja filen ``tabletop-club/game/project.godot``. Nu kan du öppna projektet och spela genom att klicka på uppspelningsknappen uppe till höger (eller trycka på F5)!

Nu kan du ändra spelet så mycket du vill! Titta på scenerna och skripten, prova att justera saker här och där – eller varför inte lägga till något eget?

Exportera spelet

Du kan exportera spelet från redigeraren så att du kan spela utan att köra det via redigeraren. Så här exporterar du projektet:

Klicka på :guilabel:`Project` > :guilabel:`Export...`

Klicka på :guilabel:`Add...` i dialogrutan och välj din plattform.

I menyn till höger anger du redigerarens körbara fil som felsökningsmall. Om du har skapat en utgåvemall anger du även den.

På macOS behöver du inaktivera biblioteksvalideringen enligt bilden nedan. Det hindrar systemet från att kontrollera WebRTC-biblioteket, vilket annars gör att det inte kan läsas in.

Klicka på :guilabel:`Export project`, välj var du vill exportera projektet och om du vill exportera en felsökningsversion eller en utgåveversion. Klicka sedan på :guilabel:`Save`.

Kopiera mappen ``tabletop-club/assets/`` till samma plats som den exporterade binärfilen så att spelet har resurser att importera.

På macOS behöver du lägga mappen i ``.app``-paketet, närmare bestämt i ``Tabletop Club.app/Contents/Resources``.

Nu bör du kunna starta den exporterade körbara filen och spela direkt!

Varför förgrenade ni Godot?

Det finns egentligen bara ett skäl: jag visste att en viss funktion fanns i Godot, men den var inte tillgänglig från det inbyggda skriptspråket GDScript. Funktionen ingick inte heller i utgåvemallarna.

När spelet startar söker det först efter resurspaket i vissa mappar. Om det hittar några importerar det resurser från paketen. Importen fungerar nästan precis som när Godot importerar resurser i redigeraren. Det är möjligt tack vare `en egen modul <https://github.com/drwhut/tabletop_club_godot_module>`_ som jag har skapat. Den använder redigerarens befintliga importkod och låter mig importera resurser som texturer och 3D-modeller från var som helst i filsystemet med en enda funktion i GDScript.

Ett problem uppstod dock när Godot kompilerades med modulen som en utgåvemall. Den kompilerade redigerarkoden ingick inte i utgåvemallarna, så den egna modulen kunde inte importera något. Därför behövde jag ändra delar av redigerarkoden och byggskriptet för SCons så att importkoden togs med i utgåvebyggena. Jag behövde också förhindra kompilerings- och körningsfel när koden plötsligt var frikopplad från resten av redigeraren.

Fotnoter

`Godots dokumentation <https://docs.godotengine.org>`_ är skapad av Juan Linietsky, Ariel Manzur och Godots gemenskap och är licensierad under `CC-BY 3.0-licensen <https://creativecommons.org/licenses/by/3.0/>`_.

Hämta de officiella binärfilerna

Det finns flera sätt att hämta och spela spelet:

Via itch-appen

Det här är det rekommenderade sättet att hämta och spela spelet. Du får uppdateringar automatiskt när de släpps och tillgång till ett stort utbud av fantastiska indiespel från utvecklare som är betydligt mer begåvade än jag!

Du kan hämta itch-appen `här <https://itch.io/app>`_. När du har loggat in söker du efter ”Tabletop Club” för att hämta och installera spelet.

Via Flathub

Om din Linux-distribution har stöd för Flatpak kan du hämta den senaste stabila versionen av spelet direkt från programhanteraren! Sök efter ”Tabletop Club” för att hämta och installera spelet. Du kan också besöka projektsidan på `Flathub <https://flathub.org/apps/net.tabletopclub.TabletopClub>`_.

Om Flathub inte finns i din lista över Flatpak-förråd visas inte spelet. Du kan lägga till Flathub som fjärrförråd genom att följa anvisningarna `på deras webbplats <https://flatpak.org/setup/>`_.

När Flathub har lagts till som fjärrförråd kan du också hämta spelet via kommandoraden:

Som fristående körbar fil

Du kan också hämta spelet som ett fristående program som kan köras var som helst i ditt system från följande webbplatser:

`tabletopclub.net <https://tabletopclub.net/downloads>`_


