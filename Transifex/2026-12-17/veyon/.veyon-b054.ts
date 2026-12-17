<?xml version='1.0' encoding='UTF-8'?>
<TS version="2.1" language="sv_SE" sourcelanguage="en">
  <context>
    <name>Veyon review batch 054</name>
    <message>
      <source>in the :ref:`access control ruleset &lt;AccessControlRules&gt;` there's no rule preventing the teacher from accessing its own computer, e.g. a rule prohibiting access to a computer if a teacher is logged on. In this case you should create a rule with the condition :ref:`Accessing computer is localhost &lt;AccessingComputerIsLocalhost&gt;` enabled as far up the list of rules as possible. Otherwise the demo server is unable to access the teacher computer's screen content and distribute it to the client computers.</source>
      <translation>I :ref:`regeluppsättningen för åtkomstkontroll &lt;AccessControlRules&gt;` finns det ingen regel som hindrar läraren från att ansluta till sin egen dator, till exempel en regel som nekar åtkomst när en lärare är inloggad. Skapa i så fall en regel med villkoret :ref:`Åtkomst till datorn är localhost &lt;AccessingComputerIsLocalhost&gt;` aktiverat och placera den så högt upp i regellistan som möjligt. Annars kan demoservern inte komma åt lärardatorns skärminnehåll och distribuera det till klientdatorerna.</translation>
    </message>
    <message>
      <source>in the configuration page :guilabel:`Service` under :ref:`network port numbers &lt;RefNetworkPortNumbers&gt;` the demo server port is set to its default value ``11400``</source>
      <translation>på konfigurationssidan :guilabel:`Tjänst`, under :ref:`nätverksportnummer &lt;RefNetworkPortNumbers&gt;`, är demoserverns port inställd på standardvärdet ``11400``</translation>
    </message>
    <message>
      <source>on the configuration page :guilabel:`Service` the firewall exception is enabled on the master computer or a third party firewall is configured to allow incoming connections to TCP port ``11400``</source>
      <translation>på konfigurationssidan :guilabel:`Tjänst` är brandväggsundantaget aktiverat på huvuddatorn, eller så är en brandvägg från tredje part konfigurerad för att tillåta inkommande anslutningar till TCP-port ``11400``</translation>
    </message>
    <message>
      <source>Black screen on Linux with Wayland</source>
      <translation>Svart skärm på Linux med Wayland</translation>
    </message>
    <message>
      <source>Under Wayland the screen content is provided through the XDG Desktop Portal (see :ref:`PlatformWayland`). As long as the screen sharing request has not been approved in the user session, only a black screen is displayed in Veyon Master. Make sure that the request is approved on the client computer, that PipeWire and a suitable portal backend are installed and that the VNC server plugin :guilabel:`Wayland VNC server (PipeWire/XDG Desktop Portal)` is available. To avoid the dialog after each restart, enable the option :guilabel:`Remember the screen sharing approval across restarts` (Veyon 4.11.4 or newer) or pre-authorize the Veyon Server on KDE Plasma 6.3 or newer.</source>
      <translation>I Wayland hämtas skärminnehållet via XDG Desktop Portal (se :ref:`PlatformWayland`). Fram tills begäran om skärmdelning har godkänts i användarsessionen visas bara en svart skärm i Veyon Master. Kontrollera att begäran godkänns på klientdatorn, att PipeWire och en lämplig portalbakände är installerade och att insticksmodulen för VNC-servern :guilabel:`Wayland VNC-server (PipeWire/XDG Desktop Portal)` är tillgänglig. Om du vill slippa dialogrutan efter varje omstart aktiverar du alternativet :guilabel:`Kom ihåg godkännandet av skärmdelning mellan omstarter` (Veyon 4.11.4 eller senare) eller förhandsgodkänner Veyon Server i KDE Plasma 6.3 eller senare.</translation>
    </message>
    <message>
      <source>Veyon Server crashes with XIO or XCB errors on Linux</source>
      <translation>Veyon Server kraschar med XIO- eller XCB-fel under Linux</translation>
    </message>
    <message>
      <source>There are known issues with specific KDE and Qt versions on Linux causing the Veyon Server to crash. This affects several other VNC server implementations as well. If you're affected by such crashes consider upgrading KDE/Qt. As a last resort you can disable the X Damage extension in the VNC server configuration. This will however decrease overall performance and increase the CPU load.</source>
      <translation>Vissa versioner av KDE och Qt i Linux har kända problem som kan få Veyon Server att krascha. Problemen påverkar även flera andra VNC-serverimplementationer. Om du drabbas bör du överväga att uppgradera KDE eller Qt. Som en sista utväg kan du inaktivera X Damage-tillägget i VNC-serverns inställningar. Det minskar dock prestandan och ökar processorbelastningen.</translation>
    </message>
    <message>
      <source>Some features such as starting apps or opening websites do not work</source>
      <translation>Vissa funktioner, t.ex. att starta appar eller öppna webbplatser, fungerar inte</translation>
    </message>
    <message>
      <source>It has been reported that problems arise if the username and the computer name are identical. When logging in a user called ``student`` on a computer with the hostname ``student``, some features will fail to start when the user session is being controlled via Veyon Master.</source>
      <translation>Det har rapporterats att problem kan uppstå om användarnamnet och datornamnet är identiska. Om du loggar in som ``student`` på en dator med värdnamnet ``student`` kan vissa funktioner misslyckas när användarsessionen styrs via Veyon Master.</translation>
    </message>
    <message>
      <source>Add-ons or plugins are not loaded after an update</source>
      <translation>Tillägg eller insticksmoduler läses inte in efter en uppdatering</translation>
    </message>
    <message>
      <source>Starting with Veyon 4.11.5 add-ons and plugins are only loaded if they have been built for exactly the same Veyon version (e.g. 4.11.6) as the installed Veyon. Otherwise the log files contain messages such as *"plugin … is incompatible with this Veyon version and was not loaded"* and the corresponding features or configuration pages are missing. Therefore always update the add-ons together with Veyon to the matching version.</source>
      <translation>Från och med Veyon 4.11.5 läses tillägg och insticksmoduler bara in om de har byggts för exakt samma Veyon-version som den installerade (till exempel 4.11.6). Annars innehåller loggfilerna meddelanden som *”insticksmodul … är inkompatibel med den här Veyon-versionen och lästes inte in”*, och motsvarande funktioner eller konfigurationssidor saknas. Uppdatera därför alltid tilläggen tillsammans med Veyon till samma version.</translation>
    </message>
    <message>
      <source>Veyon CLI crashes when exiting on Windows</source>
      <translation>Veyon CLI kraschar vid avslut i Windows</translation>
    </message>
    <message>
      <source>In Veyon 4.11.5 ``veyon-cli`` and ``veyon-wcli`` crash when exiting (exit code ``0xC0000005``) on Windows. This can make scripts and software distribution tools report failures although the command itself was executed successfully. The problem is fixed in Veyon 4.11.6.</source>
      <translation>I Veyon 4.11.5 kraschar ``veyon-cli`` och ``veyon-wcli`` vid avslut (slutkod ``0xC0000005``) i Windows. Detta kan göra att skript och verktyg för programvarudistribution rapporterar fel trots att själva kommandot utfördes korrekt. Problemet är åtgärdat i Veyon 4.11.6.</translation>
    </message>
    <message>
      <source>Debugging</source>
      <translation>Felsökning</translation>
    </message>
    <message>
      <source>Error analysis</source>
      <translation>Felanalys</translation>
    </message>
    <message>
      <source>Error correction</source>
      <translation>Felrättning</translation>
    </message>
    <message>
      <source>Connectivity problems</source>
      <translation>Problem med anslutningen</translation>
    </message>
    <message>
      <source>telnet</source>
      <translation>telnet</translation>
    </message>
    <message>
      <source>netstat</source>
      <translation>netstat</translation>
    </message>
    <message>
      <source>Location detection failed</source>
      <translation>Platsidentifieringen misslyckades</translation>
    </message>
  </context>
</TS>
