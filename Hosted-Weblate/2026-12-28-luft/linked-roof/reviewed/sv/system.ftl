## Notices

messages-system-source = System

## Health

health-gpu-reset-title = Grafikdrivrutinen slutade svara
health-gpu-reset-body =
    { $day ->
        [today] Datorn startade om sig själv i dag kl. { $time }. I Inställningar ser du vad som kan förhindra att det händer igen.
       *[other] Datorn startade om sig själv den { $date } kl. { $time }. I Inställningar ser du vad som kan förhindra att det händer igen.
    }
health-gpu-reset-details = Detaljer

## Memory

memory-low-title = Luft har ont om minne
memory-low-app-body = { $app } använder { $size }. Tvinga den att avslutas så att resten fortsätter svara.
memory-low-container-body = En container använder { $size }. Tvinga den att avslutas så att resten fortsätter svara.
memory-low-force-quit = Tvinga avslut
oom-app-closed-title = { $app } stängdes för att frigöra minne
oom-container-closed-title = En container stängdes för att frigöra minne
oom-closed-body = Datorn höll på att få slut på minne, så den stängdes för att resten skulle fortsätta svara.
oom-closed-body-with-size = Datorn höll på att få slut på minne, så den stängdes för att resten skulle fortsätta svara. Den använde { $size }.

## Updates

updates-available-title = Systemuppdateringar är tillgängliga
updates-available-body = Öppna Inställningar för att hämta och installera dem.
updates-ready-title = Uppdateringarna är redo att installeras
updates-ready-body = Starta om när det passar dig för att installera dem.

crash-reports-title-desktop = Skrivbordet stängdes oväntat
crash-reports-title-app = { $app } stängdes oväntat
crash-reports-title-part = En del av Luft stängdes oväntat
crash-reports-name-post = Post
crash-reports-name-search = Sök
crash-reports-name-desktop-settings = Skrivbordets inställningstjänst
crash-reports-name-watchdog = Grafikens övervakningstjänst
crash-reports-name-accounts = Onlinekonton
crash-reports-name-firewall = Brandväggen
crash-reports-name-handwriting = Handstilsigenkänning
crash-reports-name-keyring = Lufts nyckelring
crash-reports-name-printers = Skriver ut
crash-reports-name-remote-login = Fjärrinloggning
crash-reports-name-dictation = Diktering
crash-reports-name-thumbnails = Miniatyrbilder
crash-reports-name-updates = Uppdateringar
crash-reports-name-usb-protection = USB-skydd
crash-reports-name-tandem = Tandem
crash-reports-name-encryption = Enhetskryptering
health-luft-moved-title = Luft har flyttats
health-luft-moved-body = Det har nu allt utrymme som tilldelades.
health-luft-move-paused-title = Luft kunde inte slutföra flytten
health-luft-move-paused-body = Flytten fortsätter nästa gång datorn startar.
memory-growing-title = { $app } använder allt mer minne
memory-growing-container-title = En behållare använder allt mer minne
memory-growing-body = Den använder { $size } och begär fortfarande mer. Tvångsavsluta den så att allt annat fortsätter att svara.
incident-date =
    { $month ->
        [1] { $day } januari
        [2] { $day } februari
        [3] { $day } mars
        [4] { $day } april
        [5] { $day } maj
        [6] { $day } juni
        [7] { $day } juli
        [8] { $day } augusti
        [9] { $day } september
        [10] { $day } oktober
        [11] { $day } november
       *[12] { $day } december
    }
extensions-turned-off = { $name } stängdes av
extensions-crash = Skrivbordet startades om två gånger medan tillägget kördes. Du kan aktivera det igen i Inställningar.
extensions-error = Det slutade fungera. Du kan aktivera det igen i Inställningar.
screen-effect-off-title = { $effect } stängdes av
screen-effect-off-shader = Effekten fungerar inte med datorns grafik. { $name } fortsätter utan den.
screen-effect-off-slow = Effekten gjorde skrivbordet mycket långsamt. { $name } fortsätter utan den.
screen-effects-off-title = Skärmeffekter är avstängda
screen-effects-off-body = De förblir avstängda tills du aktiverar dem igen.
screen-effects-off-action = Slå på igen
extension-network-busy = För många begäranden pågår redan.
extension-network-timeout = Begäran tog för lång tid.
extension-network-invalid = Adressen behöver ett värdnamn och en giltig port.
extension-network-blocked = Tillägget kan bara kontakta värdar i sitt manifest via HTTPS eller en lokal testserver.
extension-network-header = Tillägget kan inte ange huvudet { $header }.
extension-network-method = Begäran använder en metod som inte stöds.
extension-network-weather = Väderlekstjänsten returnerade ingen rapport.
extension-network-redirects = Begäran omdirigerades för många gånger.
extension-network-size = Svaret överskrider gränsen på { $limit } byte.
extension-image-type = En PNG-, JPEG-, WebP- eller GIF-bild förväntades
extension-image-outside = Bilden ligger utanför tilläggets mappar
extension-image-path = Ogiltig bildsökväg
extension-image-size = En bild på högst 64 MiB förväntades
extension-file-path = Ogiltig filsökväg
extension-rover-only = Bara Rover får använda filåtgärder
extension-approval-required = Tillägget behöver godkännande för att använda { $permissions }.
