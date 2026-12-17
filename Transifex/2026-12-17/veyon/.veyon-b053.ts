<?xml version='1.0' encoding='UTF-8'?>
<TS version="2.1" language="sv_SE" sourcelanguage="en">
  <context>
    <name>Veyon review batch 053</name>
    <message>
      <source>Connection limit reached</source>
      <translation>Anslutningsgränsen har nåtts</translation>
    </message>
    <message>
      <source>Starting with Veyon 4.11.1 the number of simultaneous connections to a Veyon Server is limited (setting :guilabel:`Maximum simultaneous server connections` in section :ref:`RefServiceGeneral`, default *128*). If the limit is reached, further connections are rejected and the log file of the Veyon Server contains messages such as *"rejecting connection from &lt;IP&gt; because the connection limit of &lt;N&gt; has been reached"*. In this case increase the limit, e.g. if many Veyon Master instances or WebAPI connections access the same computer.</source>
      <translation>Från och med Veyon 4.11.1 är antalet samtidiga anslutningar till en Veyon Server begränsat (inställningen :guilabel:`Maximalt antal samtidiga serveranslutningar` i avsnittet :ref:`RefServiceGeneral`, standardvärde *128*). Om gränsen nås kan du höja den vid behov. Om du vill tillåta ett obegränsat antal anslutningar anger du *0*.</translation>
    </message>
    <message>
      <source>Time synchronization problems</source>
      <translation>Problem med tidssynkronisering</translation>
    </message>
    <message>
      <source>When using :ref:`logon authentication &lt;ConfLogonAuthentication&gt;`, Veyon requires the operating system to reliably perform user authentications on all remote computers. Especially in AD/Kerberos-based environments, authentication may not work reliably when the system clock is not synchronized with the domain controller or authentication server and differs significantly. Therefore make sure time synchronization is configured and working properly if you encounter sporadic connectivity problems when using Veyon.</source>
      <translation>Vid :ref:`inloggningsautentisering &lt;ConfLogonAuthentication&gt;` måste operativsystemet kunna autentisera användare tillförlitligt på alla fjärrdatorer. Särskilt i AD-/Kerberos-baserade miljöer kan autentiseringen bli opålitlig om systemklockan inte är synkroniserad med domänkontrollanten eller autentiseringsservern och avviker mycket. Kontrollera därför att tidssynkroniseringen är rätt konfigurerad och fungerar om Veyon ibland inte kan ansluta.</translation>
    </message>
    <message>
      <source>Settings are not correctly saved/loaded</source>
      <translation>Inställningar sparas/laddas inte korrekt</translation>
    </message>
    <message>
      <source>After updating to a new version of Veyon it may happen in rare cases that some configuration keys are inconsistent and need to be recreated. This can result in settings not being saved or reloaded correctly, such as the builtin location and computer information. In this case the :ref:`configuration should be reset &lt;ConfigReset&gt;` and rebuilt based on the default values.</source>
      <translation>Efter en uppgradering av Veyon kan vissa konfigurationsnycklar i sällsynta fall bli felaktiga och behöva återskapas. Då kan inställningar sluta sparas eller läsas in korrekt. Öppna den berörda konfigurationssidan i Veyon Configurator, ändra en inställning på sidan och klicka på :guilabel:`Verkställ`. Då återskapas de saknade nycklarna.</translation>
    </message>
    <message>
      <source>Locations and computers from LDAP directory are not displayed in Veyon Master</source>
      <translation>Platser och datorer från LDAP-katalogen visas inte i Veyon Master</translation>
    </message>
    <message>
      <source>Please make sure that:</source>
      <translation>Försäkra dig om att:</translation>
    </message>
    <message>
      <source>the :ref:`network object directory &lt;RefNetworkObjectDirectory&gt;` on configuration page :guilabel:`General` is set to *LDAP*</source>
      <translation>:ref:`nätverksobjektkatalogen &lt;RefNetworkObjectDirectory&gt;` på konfigurationssidan :guilabel:`Allmänt` är inställd på *LDAP*</translation>
    </message>
    <message>
      <source>LDAP integration tests :guilabel:`List all computers at a specific location` and :guilabel:`List all locations` are successful and return proper objects</source>
      <translation>LDAP-integreringstesterna :guilabel:`Lista alla datorer på en viss plats` och :guilabel:`Lista alla platser` fungerar och returnerar rätt objekt</translation>
    </message>
    <message>
      <source>on the configuration page :guilabel:`Master` all options for fine-tuning the behavior are set to their default values</source>
      <translation>på konfigurationssidan :guilabel:`Master` är alla alternativ för att finjustera beteendet inställda på sina standardvärden</translation>
    </message>
    <message>
      <source>Selecting current location automatically doesn't work</source>
      <translation>Det går inte att välja aktuell plats automatiskt</translation>
    </message>
    <message>
      <source>If the :ref:`option automatically selecting the current location &lt;RefAutoSelectLocation&gt;` is activated, but has no effect when starting Veyon Master, you should first make sure that the master computer is also listed as a computer for the respective room in the :ref:`network object directory &lt;RefNetworkObjectDirectory&gt;`.</source>
      <translation>Om :ref:`alternativet för automatiskt val av aktuell plats &lt;RefAutoSelectLocation&gt;` är aktiverat men inte fungerar när Veyon Master startas, kontrollerar du först att huvuddatorn också finns med som dator för den aktuella platsen i :ref:`nätverksobjektkatalogen &lt;RefNetworkObjectDirectory&gt;`.</translation>
    </message>
    <message>
      <source>If the problem persists although all entries in the network object directory are correct, there is usually a problem with the DNS configuration in the network. Make sure that computer names can be resolved to IP addresses and reverse lookups of IP addresses return the corresponding computer names. On most operating systems, the DNS diagnostic tool ``nslookup`` is available for this purpose. Calling the program with the local computer name as an argument must return a valid IP address. A second call with the determined IP address must again return the computer name.</source>
      <translation>Om problemet kvarstår trots att alla poster i nätverksobjektkatalogen är korrekta beror det oftast på DNS-konfigurationen i nätverket. Kontrollera att datornamnen kan slås upp till IP-adresser och att omvända uppslagningar av IP-adresser ger motsvarande datornamn. De flesta operativsystem har DNS-verktyget ``nslookup`` för detta. Kör det med den lokala datorns namn som argument; då ska en giltig IP-adress visas. Kör sedan verktyget igen med IP-adressen som argument. Då ska datornamnet visas.</translation>
    </message>
    <message>
      <source>If the function does not work as desired despite correct DNS setup, in the second step the :ref:`log level &lt;RefLoglevel&gt;` can be set to the highest value (*Debug messages and everything else*). After restarting Veyon Master, you can search the log file ``VeyonMaster.log`` in the :ref:`log file directory &lt;RefLogFileDirectory&gt;` for further error causes. The lines with the messages *"initializing locations"* and *"found locations"* indicate which host names and IP addresses were used to determine the location and which locations were eventually determined on the basis of these information.</source>
      <translation>Om funktionen fortfarande inte fungerar trots att DNS är korrekt konfigurerat, kan du i nästa steg ställa in :ref:`loggnivån &lt;RefLoglevel&gt;` på den högsta nivån (*felsökningsmeddelanden och allt annat*). Starta sedan om Veyon Master och sök efter fler felorsaker i loggfilen ``VeyonMaster.log`` i :ref:`loggfilskatalogen &lt;RefLogFileDirectory&gt;`. Raderna med meddelandena *”initializing locations”* och *”found locations”* visar vilka värddatornamn och IP-adresser som användes för att fastställa platsen och vilka platser som sedan identifierades utifrån dessa uppgifter.</translation>
    </message>
    <message>
      <source>If the option :ref:`Only show current location &lt;RefShowCurrentLocationOnly&gt;` is enabled and the location of the master computer can't be determined, the message *Location detection failed* is displayed when starting Veyon Master. Starting with Veyon 4.10 no locations and computers are displayed at all in this case. The causes are the same as described above.</source>
      <translation>Om alternativet :ref:`Visa endast aktuell plats &lt;RefShowCurrentLocationOnly&gt;` är aktiverat och huvuddatorns plats inte kan fastställas, visas meddelandet *Location detection failed* när Veyon Master startas. Från och med Veyon 4.10 visas då inga platser eller datorer. Orsakerna är desamma som ovan.</translation>
    </message>
    <message>
      <source>Screen lock can be bypassed via Ctrl+Alt+Del</source>
      <translation>Skärmlåset kan förbikopplas via Ctrl+Alt+Del</translation>
    </message>
    <message>
      <source>To completely block all keystrokes and keyboard shortcuts in screen lock mode, you must restart your computer after installing Veyon on Windows. Without a restart, the Veyon-specific driver for input devices is not yet active and keystrokes cannot be intercepted.</source>
      <translation>För att helt blockera alla tangenttryckningar och kortkommandon i skärmlåsläget måste du starta om datorn efter att du har installerat Veyon i Windows. Utan en omstart är den Veyon-specifika drivrutinen för inmatningsenheter ännu inte aktiv och tangenttryckningar kan inte fångas upp.</translation>
    </message>
    <message>
      <source>In demo mode, only a black screen or window with a blue loading spinner is displayed on client computers</source>
      <translation>I demoläget visas bara en svart skärm eller ett fönster med en blå laddningsindikator på klientdatorerna</translation>
    </message>
    <message>
      <source>the user of Veyon Master has access to its own computer (i.e. the local Veyon Service). When using the :ref:`key file authentication &lt;ConfKeyFileAuthentication&gt;` make sure the public key is deployed to both student **and** teacher computers.</source>
      <translation>användaren av Veyon Master har åtkomst till sin egen dator (det vill säga den lokala Veyon Service). Om du använder :ref:`nyckelfilsautentisering &lt;ConfKeyFileAuthentication&gt;` ska du se till att den publika nyckeln har installerats på både elev- **och** lärardatorerna.</translation>
    </message>
  </context>
</TS>
