<?xml version='1.0' encoding='UTF-8'?>
<TS version="2.1" language="sv_SE" sourcelanguage="en">
  <context>
    <name>Veyon review batch 052</name>
    <message>
      <source>First of all the general network connectivity of the computer should be checked. Use the utility ``ping`` (which is usually included with every operating system) to diagnose connectivity problems.</source>
      <translation>Först och främst bör datorns allmänna nätverksanslutning kontrolleras. Använd verktyget ``ping`` (som vanligtvis ingår i alla operativsystem) för att diagnostisera anslutningsproblem.</translation>
    </message>
    <message>
      <source>Problems with the Veyon Service</source>
      <translation>Problem med Veyon Service</translation>
    </message>
    <message>
      <source>If the computer can be pinged you should verify that the Veyon Service is running correctly. Open the Veyon Configurator and open the configuration page :ref:`RefService`. In the section :ref:`RefServiceGeneral` the status of the service should be displayed with status *Running*. Otherwise the service can be started using the button :guilabel:`Start service`. If this is not successful you should try reinstalling Veyon. If a new installation does not help you can check the log files of the Veyon Service as well as the logging messages of the operating system for error messages and possible causes. Additionally you can find more hints or settings in the service management of your operating system.</source>
      <translation>Om det går att pinga datorn bör du kontrollera att Veyon Service körs korrekt. Öppna Veyon Configurator och gå till konfigurationssidan :ref:`RefService`. I avsnittet :ref:`RefServiceGeneral` ska tjänstens status visas som *Running*. Om inte kan du starta tjänsten med knappen :guilabel:`Starta tjänst`. Om det misslyckas kan du försöka installera om Veyon. Hjälper inte det, kontrollera Veyon Services loggfiler och operativsystemets loggar efter felmeddelanden och möjliga orsaker. Du kan också hitta fler råd eller inställningar i operativsystemets tjänstehantering.</translation>
    </message>
    <message>
      <source>Log files</source>
      <translation>Loggfiler</translation>
    </message>
    <message>
      <source>Per default the log files are written to the temporary directory (``%TEMP%``) of the respective user. On Windows the Veyon Service and the Veyon Server run with system privileges and therefore write their log files (e.g. :file:`VeyonService.log` and :file:`VeyonServer.log`) to :file:`C:\\Windows\\SystemTemp` on Windows 11 and Windows Server 2022 or newer (and on Windows 10 and Windows Server 2016 with updates from March 2025 or newer), otherwise to :file:`C:\\Windows\\Temp`. Programs running in the context of a user such as Veyon Master, Veyon Configurator, Veyon CLI and the Veyon Worker processes in the user session write their log files to the temporary directory of the user. The directory can be changed via the :ref:`log file directory &lt;RefLogFileDirectory&gt;` setting.</source>
      <translation>Som standard skrivs loggfilerna till respektive användares temporära katalog (``%TEMP%``). I Windows körs Veyon Service och Veyon Server med systemrättigheter och skriver därför sina loggfiler (t.ex. :file:`VeyonService.log` och :file:`VeyonServer.log`) till :file:`C:\\Windows\\SystemTemp` i Windows 11 och Windows Server 2022 eller senare (samt i Windows 10 och Windows Server 2016 med uppdateringar från mars 2025 eller senare), annars till :file:`C:\\Windows\\Temp`. Program som körs i en användares kontext, som Veyon Master, Veyon Configurator, Veyon CLI och Veyon Worker-processerna i användarsessionen, skriver sina loggfiler till användarens temporära katalog. Katalogen kan ändras via inställningen :ref:`loggfilskatalog &lt;RefLogFileDirectory&gt;`.</translation>
    </message>
    <message>
      <source>Service and firewall settings</source>
      <translation>Service- och brandväggsinställningar</translation>
    </message>
    <message>
      <source>If the service is running you have to ensure that it is listening for incoming connections on the correct network port. You can verify that on the local computer using ``telnet``:</source>
      <translation>Om tjänsten körs måste du se till att den lyssnar efter inkommande anslutningar på rätt nätverksport. Du kan verifiera detta på den lokala datorn med hjälp av ``telnet``:</translation>
    </message>
    <message>
      <source>Besides general program output the character string ``RFB 003.008`` must be displayed. If the output does not contain these characters you should check the :ref:`network port number settings &lt;RefNetworkPortNumbers&gt;` and :ref:`Miscellaneous network settings &lt;RefNetworkMisc&gt;`, especially the Veyon server port number. You should try to reset them to their default values.</source>
      <translation>Förutom allmän programutdata måste teckensträngen ``RFB 003.008`` visas. Om utdata saknar den här strängen bör du kontrollera :ref:`inställningarna för nätverksportnummer &lt;RefNetworkPortNumbers&gt;` och :ref:`övriga nätverksinställningar &lt;RefNetworkMisc&gt;`, särskilt portnumret för Veyon Server. Försök återställa inställningarna till standardvärdena.</translation>
    </message>
    <message>
      <source>Next the same access has to be possible from a different computer in the network. The utility ``telnet`` can be used again for the diagnosis. The program argument ``localhost`` has to be replaced with the name or IP address of the corresponding computer. If the access fails please ensure that the option :guilabel:`Allow connections from localhost only` in the :ref:`Miscellaneous network settings &lt;RefNetworkMisc&gt;` is disabled. Additionally :ref:`computer access control &lt;ComputerAccessControl&gt;` should be disabled initially as the service otherwise might listen on ``localhost`` only. This can happen if the external access would be denied because of currently matching rules. If both settings are correct the output of</source>
      <translation>Därefter måste det gå att ansluta från en annan dator i nätverket. Använd ``telnet`` igen för att testa anslutningen. Ersätt programargumentet ``localhost`` med värddatorns namn eller IP-adress. Om anslutningen misslyckas kontrollerar du att alternativet :guilabel:`Tillåt endast anslutningar från localhost` i :ref:`övriga nätverksinställningar &lt;RefNetworkMisc&gt;` är inaktiverat. Inaktivera också :ref:`datoråtkomstkontroll &lt;ComputerAccessControl&gt;` till att börja med. Annars kan tjänsten vara inställd på att bara lyssna på ``localhost`` om externa anslutningar nekas av de aktuella matchningsreglerna. Om båda inställningarna är korrekta visas följande utdata</translation>
    </message>
    <message>
      <source>has to indicate that the service is not (only) listening on ``localhost`` or ``127.0.0.1`` (status ``LISTEN`` or similar).</source>
      <translation>måste ange att tjänsten inte (bara) lyssnar på ``localhost`` eller ``127.0.0.1`` (status ``LISTEN`` eller liknande).</translation>
    </message>
    <message>
      <source>If the port access from remote computers still fails usually a firewall prevents the access and has to be reconfigured accordingly. On Linux this concerns settings of ``iptables``, ``ufw`` etc. Consult the corresponding manuals of the used software. On Windows Veyon automatically configures the integrated Windows firewall if the option :guilabel:`Enable firewall exception` in the :ref:`Miscellaneous network settings &lt;RefNetworkMisc&gt;` is set to its default value (*enabled*). If a 3rd party firewall solution is used it must be configured to allow external access to TCP ports 11100 (Veyon server port) and 11400 (demo server).</source>
      <translation>Om fjärrdatorer fortfarande inte kan ansluta till porten är det oftast brandväggen som blockerar åtkomsten och behöver konfigureras om. I Linux gäller det inställningar för bland annat ``iptables`` och ``ufw``. Läs dokumentationen för den brandvägg du använder. I Windows konfigurerar Veyon den inbyggda brandväggen automatiskt om alternativet :guilabel:`Aktivera brandväggsundantag` i :ref:`övriga nätverksinställningar &lt;RefNetworkMisc&gt;` har standardvärdet *aktiverat*. Om du använder en brandvägg från tredje part måste den tillåta externa anslutningar till TCP-port 11100 (Veyon Server) och 11400 (demoservern).</translation>
    </message>
    <message>
      <source>Authentication settings</source>
      <translation>Inställningar för autentisering</translation>
    </message>
    <message>
      <source>Another cause of the error can be wrong or insufficient :ref:`authentication settings &lt;RefAuthentication&gt;`. For first tests you should select :ref:`logon authentication &lt;ConfLogonAuthentication&gt;` instead of :ref:`key file authentication &lt;ConfKeyFileAuthentication&gt;` on both computers. As soon as the authentication test is successful on the local computer external access will also work.</source>
      <translation>Felaktiga eller otillräckliga :ref:`autentiseringsinställningar &lt;RefAuthentication&gt;` kan också orsaka problemet. För de första testerna bör du välja :ref:`inloggningsautentisering &lt;ConfLogonAuthentication&gt;` i stället för :ref:`nyckelfilsautentisering &lt;ConfKeyFileAuthentication&gt;` på båda datorerna. När autentiseringstestet fungerar på den lokala datorn fungerar även externa anslutningar.</translation>
    </message>
    <message>
      <source>If :ref:`key file authentication &lt;ConfKeyFileAuthentication&gt;` is used the key files on master and client computers must match exactly. On client computers the public key file must have exactly the same content **and the same name** as on the master computer. If the access still fails the access permissions to the key files may be wrong. The Veyon Service needs to have read permissions on the *public key file* while the user of Veyon Master has to be able to read the *private key file*. Starting with Veyon 4.11.5 private keys created or imported on Windows are only readable for the user who created or imported them (usually the administrator) and for administrators. If teachers can no longer access computers after creating or importing a key, set an access group for the private key, e.g. ``veyon-cli authkeys setaccessgroup teacher/private &lt;GROUP&gt;``. If the problem persists the :ref:`key file directories &lt;RefKeyFileDirectories&gt;` of the key files should be deleted on all computers and a new key pair generated on the master computer. The public key must then be imported again on all client computers.</source>
      <translation>Om du använder :ref:`nyckelfilsautentisering &lt;ConfKeyFileAuthentication&gt;` måste nyckelfilerna på huvud- och klientdatorerna stämma exakt överens. På klientdatorerna måste den publika nyckelfilen ha exakt samma innehåll **och namn** som på huvuddatorn. Om anslutningen fortfarande misslyckas kan det bero på felaktiga åtkomstbehörigheter till nyckelfilerna. Veyon Service måste kunna läsa den *publika nyckelfilen*, och användaren som kör Veyon Master måste kunna läsa den *privata nyckelfilen*. Från och med Veyon 4.11.5 kan privata nycklar som skapas eller importeras i Windows bara läsas av användaren som skapade eller importerade dem (vanligtvis en administratör) och av administratörer. Om lärare inte längre kan ansluta till datorer efter att en nyckel har skapats eller importerats, anger du en åtkomstgrupp för den privata nyckeln, till exempel med ``veyon-cli authkeys setaccessgroup teacher/private &lt;GROUP&gt;``. Om problemet kvarstår tar du bort nycklarna från :ref:`nyckelfilskatalogerna &lt;RefKeyFileDirectories&gt;` på alla datorer och skapar ett nytt nyckelpar på huvuddatorn. Importera sedan den publika nyckeln på nytt på alla klientdatorer.</translation>
    </message>
    <message>
      <source>Settings for computer access control</source>
      <translation>Inställningar för åtkomstkontroll av datorer</translation>
    </message>
    <message>
      <source>An incorrect configuration of computer access control can also lead to computers being inaccessible. Initially it's recommended to disable :ref:`computer access control &lt;ComputerAccessControl&gt;` completely using the Veyon Configurator. This allows you to determine which method of computer access control may be configured incorrectly.</source>
      <translation>Felaktig konfiguration av datoråtkomstkontrollen kan också göra datorer otillgängliga. Börja med att inaktivera :ref:`datoråtkomstkontroll &lt;ComputerAccessControl&gt;` helt i Veyon Configurator. Då kan du avgöra vilken metod för åtkomstkontroll som är felkonfigurerad.</translation>
    </message>
    <message>
      <source>If :ref:`authorized user groups for computer access &lt;RefAuthorizedUserGroups&gt;` are used you should check whether the list of authorized user groups is complete and whether the accessing user is a member of one of these user groups.</source>
      <translation>Om du använder :ref:`auktoriserade användargrupper för datoråtkomst &lt;RefAuthorizedUserGroups&gt;` kontrollerar du att listan över grupper är fullständig och att användaren som försöker ansluta tillhör någon av dem.</translation>
    </message>
    <message>
      <source>Improperly configured :ref:`access control rules &lt;AccessControlRules&gt;` can also cause problems with accessing computers. It is necessary to always specify at least one rule to allow access under certain conditions. If this is ensured, a temporary test rule can be inserted at the end of the list for further debugging. This rule should be configured so that the option :guilabel:`Always process rule and ignore conditions` is enabled and the action :guilabel:`Allow access` is selected. This rule can then be moved up in the rule list step by step until the test returns the desired positive results and the access works. The access rule located directly below the test rule is then the cause for the access denial and can be examined more closely and corrected accordingly. Don't forget to remove the test rule afterwards to prevent unauthorized access.</source>
      <translation>Felaktigt konfigurerade :ref:`åtkomstregler &lt;AccessControlRules&gt;` kan också hindra anslutningar till datorer. Minst en regel måste tillåta åtkomst under vissa villkor. Om det redan finns en sådan regel kan du lägga till en tillfällig testregel sist i listan. Aktivera alternativet :guilabel:`Bearbeta alltid regeln och ignorera villkor` och välj åtgärden :guilabel:`Tillåt åtkomst`. Flytta sedan regeln stegvis uppåt i listan tills testet lyckas. Den regel som då ligger direkt under testregeln orsakar nekad åtkomst och bör undersökas och rättas. Ta bort testregeln efteråt så att obehöriga inte får åtkomst.</translation>
    </message>
    <message>
      <source>Anti-virus software</source>
      <translation>Antivirusprogram</translation>
    </message>
    <message>
      <source>It has been reported by some users that an installed anti-virus software caused problems with Veyon, especially regarding the Veyon Service. As part of the troubleshooting process you should temporarily disable the anti-virus software in order to figure out whether the anti-virus software is the cause of error. If so, try to add an exception for the Veyon Service after enabling the anti-virus software again. Alternatively contact the vendor of your anti-virus software for further assistance.</source>
      <translation>Vissa användare har rapporterat att antivirusprogram har orsakat problem med Veyon, särskilt med Veyon Service. Inaktivera tillfälligt antivirusprogrammet för att se om det orsakar felet. Om det gör det, aktivera antivirusprogrammet igen och försök lägga till ett undantag för Veyon Service. Du kan också kontakta leverantören av antivirusprogrammet för att få hjälp.</translation>
    </message>
  </context>
</TS>
