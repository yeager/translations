import json
from pathlib import Path
P=Path('.');rows=[r for r in json.loads((P/'live-rows.json').read_text()) if r['resource'].endswith(':admin-manual')][600:650]
T={
601:'Den här inställningen anger hur många sekunder Veyon Server ska vänta innan en instans startas i en ny session. Öka värdet om Veyon Server-instansen eller ikonen i systemfältet inte initieras korrekt.',
604:'Om standardsekvensen för användarinloggning inte fungerar kan du konfigurera en alternativ sekvens. Den ska alltid innehålla platshållarna ``%username%`` och ``%password%`` och kan omges av valfria tecken eller tangentsymboler. Du kan använda alla tangentsymboler som stöds av ``XStringToKeysym()``, men utelämna prefixet ``XK_``.',
606:'Det här värdet anger hur många millisekunder Veyon ska vänta innan det första tecknet i användarnamnet skickas. Öka värdet på långsamma datorer så att fältet för användarnamn hinner bli klart.',
607:'Intervall mellan tangenttryckningar vid textinmatning',
610:'Intervall mellan tangenttryckningar för att styra inmatningsfält',
611:'Det här värdet anger hur många millisekunder Veyon ska vänta efter simulerade tangenttryckningar som ändrar vilket inmatningsfält som är valt, till exempel :guilabel:`Tab` eller :guilabel:`Return`. Öka värdet om inloggningen misslyckas för att fokus hamnar i fel inmatningsfält.',
614:'På Linux använder Veyon en inbyggd version av x11vnc (VNC-serverns insticksmodul :guilabel:`Inbyggd VNC-server (x11vnc)`) i X11-sessioner.',
621:'Från och med Veyon 4.11.0 stöds Wayland-sessioner via VNC-serverns insticksmodul :guilabel:`Wayland VNC-server (PipeWire/XDG Desktop Portal)`. Wayland har inte stöd för skärmfångst med X11 (x11vnc). I stället begärs skärminnehållet via gränssnittet *RemoteDesktop* i `XDG Desktop Portal <https://flatpak.github.io/xdg-desktop-portal/>`_ och tas emot via PipeWire. Tangentbords- och musinmatning skickas också via portalen. Veyon Server väljer automatiskt en VNC-serverinsticksmodul som stöder användarsessionens typ: x11vnc i X11-sessioner och PipeWire-VNC-servern i Wayland-sessioner.',
623:'PipeWire och ``xdg-desktop-portal`` med en serverdel som implementerar RemoteDesktop-portalen (till exempel ``xdg-desktop-portal-kde`` eller ``xdg-desktop-portal-gnome``) är installerade och körs i användarsessionen.',
626:'Från och med Veyon 4.11.4 kan godkännandet sparas, så att dialogrutan inte visas igen när Veyon Server eller datorn startas om, om portalen har stöd för det. En godkännandetoken sparas i användarens tillståndskatalog. Alla program som körs med samma användarkonto kan läsa token och dela skärmen utan att fråga användaren.',
627:'I KDE Plasma 6.3 och senare kan Veyon Server förhandsgodkännas, så att ingen dialogruta visas. Kör skriptet :file:`/usr/share/veyon/veyon-preauth-kde.sh` en gång som den användare vars skrivbord ska nås, inte som root. Exempel:',
629:'PipeWire-VNC-servern fångar för närvarande bara en bildskärm. Med skalning i bråktal i GNOME kan muspekaren inte nå skärmens högra och nedre delar vid fjärrstyrning. Det beror på en begränsning i portalen.',
631:'I stället för den inbyggda VNC-servern kan du använda en redan installerad VNC-server på alla plattformar. Välj VNC-serverns insticksmodul :guilabel:`Extern VNC-server` (se även :ref:`RefVNCServer`). Veyon Server vidarebefordrar då alla anslutningar till den VNC-servern.',
635:'Generering av SAS',
636:'Sekvens för säker uppmärksamhet',
641:'Konfigurationsreferens',
642:'I det här kapitlet beskrivs alla konfigurationssidor i Veyon Configurator och alla konfigurationsalternativ med tillhörande betydelser. Kapitlet fungerar främst som referens när du vill slå upp detaljer om ett alternativ. En genomgång och installationstips finns i kapitlet :ref:`Konfiguration <Configuration>`.',
646:'Du kan välja språk för de grafiska gränssnitten och kommandoradsverktygen bland de språk som har översatts. Språkbytet börjar gälla när programmet startas om. Som standard använder Veyon operativsystemets språk om det finns en översättning. Annars används engelska.',
649:'Med den här inställningen kan du byta stil på kontrollerna i användargränssnittet. Fusion-stilen har ett rent och behagligt utseende. Du kan också välja operativsystemets eller skrivbordsmiljöns ursprungliga stil.'
}
proposals=[]
for j,text in T.items():
 r=rows[j-601];proposals.append({'row':j,'translation_id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':r['target_forms'],'target':text,'basis':'Manual row-by-row review of Veyon administration configuration; Swedish terminology, technical meaning, UI roles and literals checked.'})
(P/'review-batch-034.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-034-input.txt').write_text('\n'.join(x['target'] for x in proposals)+'\n');print('proposals',len(proposals))
