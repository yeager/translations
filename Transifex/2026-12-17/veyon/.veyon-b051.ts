<?xml version='1.0' encoding='UTF-8'?>
<TS version="2.1" language="sv_SE" sourcelanguage="en">
  <context>
    <name>Veyon review batch 051</name>
    <message>
      <source>Computers and rooms can now be imported from CSV and text files.</source>
      <translation>Datorer och platser kan nu importeras från CSV- och textfiler.</translation>
    </message>
    <message>
      <source>Predefined programs and websites for "run program" and "open website" features can be configured.</source>
      <translation>Det går nu att konfigurera fördefinierade program och webbplatser för funktionerna ”Kör program” och ”Öppna webbplats”.</translation>
    </message>
    <message>
      <source>Support for encrypted SSL/TLS connections has been added.</source>
      <translation>Stöd för krypterade SSL/TLS-anslutningar har lagts till.</translation>
    </message>
    <message>
      <source>Full systemd service support</source>
      <translation>Fullständigt stöd för systemd-tjänster</translation>
    </message>
    <message>
      <source>The shutdown/reboot/session logout mechanisms have been rewritten to use DBus calls.</source>
      <translation>Mekanismerna för avstängning, omstart och utloggning har skrivits om och använder nu DBus-anrop.</translation>
    </message>
    <message>
      <source>All builds are based on an updated toolchain with GCC 7.3, Qt 5.9 LTS and OpenSSL 1.1.</source>
      <translation>Alla byggnationer baseras på en uppdaterad verktygskedja med GCC 7.3, Qt 5.9 LTS och OpenSSL 1.1.</translation>
    </message>
    <message>
      <source>As part of the changes for systemd support on Linux, in Veyon 4.1 the Veyon Service component has been split into two separate components. The Veyon Service no longer contains the actual functions to provide access to a computer. These functions have been moved into the new Veyon Server component which runs as a standalone process in user sessions. The Veyon Service now only monitors user sessions on a computer and starts Veyon Server instances within these sessions.</source>
      <translation>Som en del av förändringarna för systemd-stöd på Linux har Veyon 4.1-komponenten Veyon Service delats upp i två separata komponenter. Veyon Service innehåller inte längre de faktiska funktionerna för att ge åtkomst till en dator. Dessa funktioner har flyttats till den nya komponenten Veyon Server som körs som en fristående process i användarsessioner. Veyon Service övervakar nu bara användarsessioner på en dator och startar Veyon Server-instanser inom dessa sessioner.</translation>
    </message>
    <message>
      <source>The ``LocalData`` plugin has been split into the ``BuiltinDirectory`` and ``SystemUserGroups`` plugins. This allows using different data sources for access control, e.g. computers from an LDAP directory in combination with local user groups. After upgrading you should verify that the appropriate network object directory and access control user groups backend are selected as desired.</source>
      <translation>Insticksmodulen ``LocalData`` har delats upp i insticksmodulerna ``BuiltinDirectory`` och ``SystemUserGroups``. Detta gör det möjligt att använda olika datakällor för åtkomstkontroll, till exempel datorer från en LDAP-katalog tillsammans med lokala användargrupper. Efter uppgraderingen bör du kontrollera att rätt katalog för nätverksobjekt och rätt backend för användargrupper i åtkomstkontrollen har valts.</translation>
    </message>
    <message>
      <source>The following configuration keys have changed in Veyon 4.1:</source>
      <translation>Följande konfigurationsnycklar har ändrats i Veyon 4.1:</translation>
    </message>
    <message>
      <source>In Veyon 4.0 this key contained the unencrypted password for an external VNC server. Starting with Veyon 4.1 this password is always stored encrypted. It will be encrypted automatically when upgrading the configuration to 4.1. There's no way to encrypt the password manually. When downgrading to 4.0 the password needs to be set explicitly again.</source>
      <translation>I Veyon 4.0 innehöll den här nyckeln det okrypterade lösenordet för en extern VNC-server. Från och med Veyon 4.1 lagras detta lösenord alltid krypterat. Det krypteras automatiskt när konfigurationen uppgraderas till 4.1. Det finns inget sätt att kryptera lösenordet manuellt. Vid nedgradering till 4.0 måste lösenordet anges explicit igen.</translation>
    </message>
    <message>
      <source>In Veyon 4.0 this key contained the unencrypted LDAP bind password. Starting with Veyon 4.1 this password is always stored encrypted. It will be encrypted automatically when upgrading the configuration to 4.1. There's no way to encrypt the password manually. When downgrading to 4.0 the password needs to be set explicitly again.</source>
      <translation>I Veyon 4.0 innehöll denna nyckel det okrypterade lösenordet för LDAP-bindning. Från och med Veyon 4.1 lagras detta lösenord alltid krypterat. Det kommer att krypteras automatiskt när konfigurationen uppgraderas till 4.1. Det finns inget sätt att kryptera lösenordet manuellt. Vid nedgradering till 4.0 måste lösenordet anges explicit igen.</translation>
    </message>
    <message>
      <source>Veyon 4.0 used a non-standard syntax for LDAP filters. This has been fixed in Veyon 4.1 where all filter expressions must be placed in parentheses. The expressions will be adjusted automatically when upgrading the configuration to 4.1.</source>
      <translation>Veyon 4.0 använde en syntax som inte var standard för LDAP-filter. Detta har åtgärdats i Veyon 4.1 där alla filteruttryck måste placeras inom parentes. Uttrycken kommer att justeras automatiskt när konfigurationen uppgraderas till 4.1.</translation>
    </message>
    <message>
      <source>In Veyon 4.0 the builtin network object directory was provided by a different plugin. Starting with Veyon 4.1 locations and computers are stored in ``BuiltinDirectory/NetworkObjects`` instead of ``LocalData/NetworkObjects``.</source>
      <translation>I Veyon 4.0 tillhandahölls den inbyggda katalogen för nätverksobjekt av en annan insticksmodul. Från och med Veyon 4.1 lagras platser och datorer i ``BuiltinDirectory/NetworkObjects`` i stället för ``LocalData/NetworkObjects``.</translation>
    </message>
    <message>
      <source>Veyon 4.0</source>
      <translation>Veyon 4.0</translation>
    </message>
    <message>
      <source>Veyon 4.0 was the first release series of Veyon 4, the successor of iTALC. It features a modular architecture, a rewritten Master application and LDAP/AD support. As of December 2018 the Veyon 4.0.x series is marked end-of-life and will not receive updates any longer.</source>
      <translation>Veyon 4.0 var den första utgåvan av Veyon 4, efterföljaren till iTALC. Den har en modulär arkitektur, ett omskrivet Master-program och LDAP/AD-stöd. Från och med december 2018 är Veyon 4.0.x-serien markerad som avslutad och får inga fler uppdateringar.</translation>
    </message>
    <message>
      <source>Troubleshooting</source>
      <translation>Felsökning</translation>
    </message>
    <message>
      <source>If you encounter interaction or connection problems between master and client computers you should always ensure that an identical Veyon configuration is used on all computers. To avoid problems in general it's recommended to automate the configuration transfer during :ref:`installation &lt;AutoInstall&gt;` or via the :ref:`CommandLineInterface` instead of importing the configuration manually using the Veyon Configurator. The configuration must also be transferred to all affected computers each time a change is made during troubleshooting.</source>
      <translation>Om du stöter på interaktions- eller anslutningsproblem mellan master- och klientdatorer bör du alltid se till att en identisk Veyon-konfiguration används på alla datorer. För att undvika problem i allmänhet rekommenderas att du automatiserar överföringen av konfigurationen under :ref:`installation &lt;AutoInstall&gt;` eller via :ref:`CommandLineInterface` i stället för att importera konfigurationen manuellt med hjälp av Veyon Configurator. Konfigurationen måste också överföras till alla berörda datorer varje gång en ändring görs under felsökning.</translation>
    </message>
    <message>
      <source>Computers can't be accessed</source>
      <translation>Det går inte att komma åt datorer</translation>
    </message>
    <message>
      <source>There are multiple causes which can prevent access to a computer using Veyon Master.</source>
      <translation>Det finns flera orsaker som kan förhindra åtkomst till en dator som använder Veyon Master.</translation>
    </message>
    <message>
      <source>Networking problems</source>
      <translation>Problem med nätverk</translation>
    </message>
  </context>
</TS>
