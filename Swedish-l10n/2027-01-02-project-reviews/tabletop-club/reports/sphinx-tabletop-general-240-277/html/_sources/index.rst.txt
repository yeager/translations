Textkontroll
============

.. _upgrading-installation:

Referens 0
-------------------------

`github.com <https://github.com/drwhut/tabletop-club/releases>`_

`itch.io <https://drwhut.itch.io/tabletop-club>`_

När du har hämtat spelet återstår bara några få steg innan du kan spela (se nedan)!

I de flesta fall bör du hämta den senaste *stabila* versionen av spelet. Betaversioner har nya funktioner och är till stor hjälp för att få återkoppling från spelare, men innehåller oftare fel. Om du vill prova något mer experimentellt kan du välja den allra senaste versionen!

Om du har hämtat Tabletop Club tidigare och vill hämta en nyare version ska du följa :ref:`upgrading-installation` innan du fortsätter här.

Verifiera hämtningen

Det här steget är helt frivilligt, men det är bra att kontrollera att den hämtade filen innehåller det vi förväntar oss. Vi gör det genom att beräkna filens `SHA512-hash <https://en.wikipedia.org/wiki/SHA-2>`_ och kontrollera att den matchar originalets.

Hämta filen ``TabletopClub_vX.X.X_SHA512.txt`` från utgåvesidan på GitHub. Textfilen innehåller SHA512-hashvärdena för alla hämtningsbara filer.

Öppna en kommandotolk eller terminal och gå till mappen där den komprimerade binärfilen finns.

Ange kommandot för din plattform och anpassa filnamnet vid behov:

Jämför resultatet från föregående kommando med motsvarande rad i SHA512-textfilen. Om hashvärdena inte matchar behöver du hämta binärfilen igen.

Nästa steg skiljer sig lite beroende på vilken plattform du använder:

Hämta för Windows

Kontrollera att du har hämtat den komprimerade filen. Den bör heta något i stil med ``TabletopClub_vX.X.X_Windows_64.zip``.

Högerklicka på den hämtade filen i Utforskaren och klicka på :guilabel:`Extrahera alla...`

En dialogruta bör öppnas där du får välja var filerna ska packas upp. Du kan placera spelfilerna var du vill, till exempel i ``Desktop/TabletopClub``. Klicka sedan på :guilabel:`Extrahera` för att packa upp filerna där.

**(Endast Windows 11)** Högerklicka på den körbara filen ``TabletopClub`` och gå till :guilabel:`Egenskaper`. Markera kryssrutan :guilabel:`Avblockera` längst ned i fönstret för att kunna starta spelet.

Gå till mappen där du packade upp filerna och dubbelklicka på den körbara filen ``TabletopClub.exe`` för att starta spelet!

Spelets binärfiler för Windows är för närvarande inte signerade. Därför visas troligen en varning om att utgivaren inte är betrodd när du försöker starta spelet. Du kan gå förbi varningen genom att klicka på :guilabel:`Mer information` och sedan på :guilabel:`Kör ändå`.

Hämta för macOS

Börja hämta den komprimerade filen. Den bör heta något i stil med ``TabletopClub_vX.X.X_OSX_Universal.zip``.

När hämtningen är klar går du till hämtningsmappen i Finder och letar upp den komprimerade filen. Dubbelklicka på filen för att packa upp programmet.

Starta spelet genom att högerklicka på ``TabletopClub`` och klicka på :guilabel:`Öppna`.

Spelets binärfiler för macOS är för närvarande inte signerade, så en varning om okänd utgivare visas. Du kan gå förbi varningen genom att klicka på :guilabel:`Öppna` i dialogrutan. Knappen visas inte om du dubbelklickar på programmet.

Hämta för Linux / \*BSD

Kontrollera att du har hämtat den komprimerade filen. Den bör heta något i stil med ``TabletopClub_vX.X.X_Linux_64.zip``.

Använd distributionens arkivhanterare för att packa upp filerna eller kör följande kommando i en terminal:

Dubbelklicka på den körbara filen eller öppna en terminal och kör följande kommando i mappen där filen finns:

Uppgradera en befintlig installation

Om du redan har hämtat spelet och vill skriva över de befintliga filerna ska du först ta bort följande filer och mappar innan du hämtar och packar upp den nya versionen:

``TabletopClub.exe``, ``TabletopClub.app`` eller ``TabletopClub.x86_64``

``TabletopClub.pck``

``assets/TabletopClub``

Nu kan du packa upp den nya versionen av spelet enligt beskrivningen ovan. Om operativsystemet frågar om du vill ersätta filer ska du svara ja för alla filer.

Hämta

Det finns två sätt att hämta och spela Tabletop Club:

Hämta den officiella binärfilen för din plattform och starta den körbara filen. Det är det klart enklaste sättet och allt som de flesta spelare behöver göra.

Hämta källkoden från spelets förråd och kompilera den från grunden. Det kräver några fler steg än att köra en färdigkompilerad binärfil, men behövs om du vill bidra till spelets kod. Du kan också prova det för skojs skull!


