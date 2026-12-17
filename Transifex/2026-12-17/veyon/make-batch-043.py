import json
from pathlib import Path
P=Path('.');rows=[r for r in json.loads((P/'live-rows.json').read_text()) if r['resource'].endswith(':admin-manual')][1050:1100]
T={
1051:'Använd :ref:`kommandoradsgränssnittet <CommandLineInterface>` för att uppgradera konfigurationen med :ref:`uppgraderingskommandot i config-modulen <CLIConfigUpgrade>`.',
1053:'Om konfigurationsnycklar byter namn behålls de gamla av kompatibilitetsskäl. Det gör det enklare att återgå till en tidigare version. En framtida version får en rensningsfunktion som tar bort alla föråldrade konfigurationsnycklar.',
1055:'Veyon 4.11 ger Linux stöd för Wayland-sessioner via en ny PipeWire-insticksmodul för VNC-servern. Version 4.11 innehåller också många förbättringar av Veyon Master och filöverföringen samt omfattande säkerhetsförstärkningar. De viktigaste ändringarna till och med Veyon 4.11.6 är:',
1056:'Wayland-sessioner stöds via den nya VNC-serverinsticksmodulen :guilabel:`Wayland VNC-server (PipeWire/XDG Desktop Portal)` (4.11.0). Veyon Server väljer automatiskt en VNC-serverinsticksmodul som passar sessionstypen: x11vnc för X11-sessioner och PipeWire för Wayland-sessioner. Användarens godkännande av skärmdelning kan sparas mellan omstarter (4.11.4). I KDE Plasma 6.3 och senare kan du ge godkännandet i förväg genom att köra skriptet ``/usr/share/veyon/veyon-preauth-kde.sh``.',
1058:'Användarautentiseringen (inloggningsautentiseringen) använder inte längre ett setuid-hjälpprogram. I stället skickar Veyon Server begäran till Veyon Service via D-Bus. Tjänsten vidarebefordrar den till den D-Bus-aktiverade systemd-tjänsten ``veyon-auth-helper.service`` (4.11.5). Från och med Veyon 4.11.6 begränsas antalet autentiseringsbegäranden per användare som anropar tjänsten.',
1060:'Den nya inställningen :guilabel:`Rutnätsstorlek` låter dig välja mellan att visa fullständiga namn, vilket förminskar miniatyrbilderna, och att visa största möjliga miniatyrbilder med förkortade namn (4.11.4).',
1061:'Från och med Veyon 4.11.5 kan texten :guilabel:`Dator- och användarnamn` visas under miniatyrbilden.',
1062:'Veyon Server lagrar tillfälligt den identitet som en användare anger i en gästsession. Identiteten behålls tills sessionen avslutas eller servern startas om. Den nya åtgärden :guilabel:`Identifiera användare` ber användare i gästsessioner att identifiera sig igen (4.11.5).',
1063:'I dialogrutorna för filöverföring och filinsamling kan du välja käll- och målkatalog vid körning (4.11.0). Med det nya alternativet :guilabel:`Tillåt Veyon Master att välja målkatalog` kan du inaktivera valet av målkatalog för distribuerade filer (4.11.5).',
1067:'Synkroniseringen av demoklienterna har gjorts om, och demoserverns standardintervall för uppdatering av bildrutebufferten har kortats till 50 ms (4.11.1).',
1070:'Formaterad text saneras innan den visas. Endast tillåtna taggar och länkar av typen http(s) eller mailto godtas, och textlängden är begränsad (4.11.6).',
1074:'Installationsprogrammet blockerar inte längre tysta installationer med meddelanderutor. Det returnerar avslutningskod 1 om konfigurationen inte kunde importeras via ``/ApplyConfig`` och kod 740 om installationsprogrammet körs utan administratörsbehörighet (4.11.6).',
1078:'HTTPS-stödet för Qt 6.8 och senare har rättats. TLS 1.3 används alltid och hela certifikatkedjan läses in (4.11.6).',
1082:'Säkerheten i hanteringen av VNC- och Veyon-protokollen har stärkts, till exempel med storleksgränser för autentiseringsmeddelanden.',
1083:'Funktionsprocesser måste autentisera sig när de ansluter till Veyon Server.',
1085:'Katalogtraversering vid filöverföring förhindras, liksom osäker trunkering av filer via symboliska länkar eller omdirigeringspunkter (4.11.5).',
1092:'Från och med Veyon 4.11.5 läses insticksmoduler och tillägg bara in om de har byggts för exakt samma Veyon-version, inklusive huvud-, del- och korrigeringsversion. Annars loggas meddelandet "plugin … is incompatible with this Veyon version and was not loaded". Uppgradera därför alltid tilläggen samtidigt med Veyon.',
1094:'Från och med Veyon 4.11.1 utförs alla konfigurationsmigreringar när du uppgraderar över flera delversioner. Tidigare utfördes bara det första migreringssteget.',
1099:'Från'
}
proposals=[]
for j,text in T.items():
 r=rows[j-1051];proposals.append({'row':j,'translation_id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':r['target_forms'],'target':text,'basis':'Manual row-by-row review of Veyon 4.11 release notes; preserve command/log literals, use Swedish UI and plugin terminology, and check technical accuracy.'})
(P/'review-batch-043.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-043-input.txt').write_text('\n'.join(x['target'] for x in proposals)+'\n');print('proposals',len(proposals))
