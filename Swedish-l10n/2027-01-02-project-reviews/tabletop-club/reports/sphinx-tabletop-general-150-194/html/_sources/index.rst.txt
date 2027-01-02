Textkontroll
============

Dessa byggen har inte officiellt stöd. De är byggartefakter från förgreningens GitHub Actions och kommer inte från det officiella byggflödet. Därför rekommenderas att du om möjligt kompilerar Godot från källkoden i stället.

Kompilera Godot

Du kompilerar Godots källkod på samma sätt som vanligt. Dokumentationen finns `här <https://docs.godotengine.org/en/stable/development/compiling/index.html>`_. För enkelhetens skull har anvisningarna från Godots dokumentation kopierats, anpassats något och samlats här för varje plattform [#godot-doc-license]_.

På alla plattformar behöver du *minst* följande:

`Python 3.5+ <https://www.python.org/downloads/>`_. Kontrollera att Python har lagts till i miljövariabeln ``PATH``.

`SCons 3.0+ <https://www.scons.org/>`_.

Du kan kontrollera att Python och SCons är korrekt installerade genom att köra:

Kompilera Godot för Windows

Krav

För att kompilera Godot för Windows behöver du också följande:

`Visual Studio Community <https://visualstudio.microsoft.com/vs/community/>`_ version 2017 eller senare. Installera det med stöd för C++. Om du redan har installerat Visual Studio utan C++-stöd kan du köra installationsprogrammet igen och klicka på :guilabel:`Modify` för att installera C++-verktygen.

`MinGW-w64 <http://mingw-w64.org/doku.php>`_ med GCC kan användas som alternativ till Visual Studio. Du behöver konfigurera det för trådmodellen ``posix``.

Kompilering

För att kompilera motorn öppnar du en kommandotolk, byter till rotkatalogen för motorns kod (med ``cd``) och kör:

``-j8`` innebär att SCons använder åtta trådar för att kompilera Godot. För snabbast kompilering bör antalet motsvara antalet logiska kärnor i din processor.

Om kompileringen lyckas placeras binärfilen i ``godot/bin/`` med namnet ``godot.windows.opt.tools.32.exe`` eller ``godot.windows.opt.tools.64.exe``. Som standard bygger SCons en binärfil för din processorarkitektur. Du kan ändra detta genom att lägga till ``bits=64`` eller ``bits=32`` i kommandot ovan.

Skapa ett Visual Studio-projekt

Om du i stället vill skapa en Visual Studio-lösning för att kompilera Godot kan du köra SCons med parametern ``vsproj=yes``. Det kan vara praktiskt om du tänker ändra Godots källkod:

Bygga en exportmall

Om du vill kompilera en exportmall för att exportera en utgåveversion av spelet från redigeraren kan du använda följande kommando:

Kompilera Godot för macOS

För att kompilera Godot för macOS behöver du också `Xcode <https://apps.apple.com/us/app/xcode/id497799835>`_.

Öppna en terminal och gå till rotkatalogen för motorns kod.

För att kompilera för Intel-processorer (x86_64) använder du:

För att kompilera för Apple Silicon-processorer (ARM64) använder du:

För att stödja båda arkitekturerna i en enda ”Universal 2”-binärfil kör du de två kommandona ovan och använder sedan ``lipo`` för att slå ihop filerna:

Om kompileringen lyckas placeras binärfilen i ``godot/bin/``.

För att skapa ett ``.app``-paket som i de officiella byggena behöver du använda mallen i ``misc/dist/osx_tools.app``:

Om du vill kompilera en exportmall för att exportera en utgåveversion av spelet från redigeraren kan du använda följande kommandon:

Kompilera Godot för Linux / \*BSD

För att kompilera Godot för Linux och andra Unix-system behöver du också följande:

GCC 7+ eller Clang 6+.

pkg-config.

Utvecklingsbibliotek för X11, Xcursor, Ximerama, Xi och XRandR.

Utvecklingsbibliotek för MesaGL.

Utvecklingsbibliotek för ALSA.

Utvecklingsbibliotek för PulseAudio.

Distributionsspecifika enradskommandon

**Alpine Linux**

**Arch Linux**

**Debian** / **Ubuntu**

**Fedora**

**FreeBSD**

**Gentoo**

**Mageia**


.. [#godot-doc-license] Referens.
