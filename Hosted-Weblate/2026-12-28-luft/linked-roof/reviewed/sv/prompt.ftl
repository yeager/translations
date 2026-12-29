## Access

access-dialog-deny = Tillåt inte
access-dialog-allow = Tillåt

## Portal dialogs

portal-cancel = Avbryt
portal-allow = Tillåt
portal-share = Dela
portal-unknown-app-subject = Appen
portal-unknown-app-object = appen
portal-account-title = Vill du dela ditt namn och din bild med { $appName }?
portal-wallpaper-title = Vill du använda den som bakgrundsbild?
portal-wallpaper-description = { $appName } vill använda bilden som bakgrund i ljust och mörkt läge och på låsskärmen.
portal-wallpaper-set = Använd som bakgrundsbild
portal-app-chooser-open-title = Öppna ”{ $name }”
portal-app-chooser-open-description = Välj en app att öppna den med.
portal-app-chooser-open-kind = Välj en app att öppna den med ({ $kind }).
portal-app-chooser-title = Välj en app
portal-app-chooser-description = Välj en app för att fortsätta.
portal-app-chooser-kind = Välj en app för den här filtypen ({ $kind }).
portal-app-chooser-nothing-installed = Ingen installerad app kan öppna det här
portal-app-chooser-find = Hitta en app
portal-app-chooser-open = Öppna

## Screen sharing

screen-share-title = Vill du dela din skärm med { $appName }?
screen-share-description = { $appName } kommer att kunna se det du väljer.
screen-share-remote-desktop-title = Vill du låta { $appName } styra din dator?
screenshot-take = Ta en skärmbild

## Keyboard shortcuts

inhibit-shortcuts-title = Skicka alla kortkommandon till den här appen?
inhibit-shortcuts-app = Lufts egna kortkommandon fungerar inte medan { $appName } använder dem.
inhibit-shortcuts-unknown-app = Lufts egna kortkommandon fungerar inte medan appen använder dem.
inhibit-shortcuts-titled-app = Lufts egna kortkommandon fungerar inte medan appen med fönstret ”{ $title }” använder dem.
inhibit-shortcuts-deny = Tillåt inte
inhibit-shortcuts-allow = Tillåt

## Plugged-in audio

audio-device-title = Välj ljudenhet
audio-device-cancel = Avbryt
audio-device-sound-settings = Ljudinställningar
audio-device-headphones = Hörlurar
audio-device-headset = Headset
audio-device-microphone = Mikrofon

## Keyring

keyring-save = Spara i nyckelringen
keyring-remember-for-app = Kom ihåg för den här appen
keyring-fingerprint-allow = Rör vid fingeravtrycksläsaren för att tillåta
keyring-fingerprint-alternative = Eller rör vid fingeravtrycksläsaren
keyring-confirm = Bekräfta
keyring-allow = Tillåt
keyring-deny = Tillåt inte
keyring-password = Lösenord

## Administrator access

polkit-cancel = Avbryt

## USB devices

usb-title =
    { $count ->
        [one] Vill du låta { $appName } använda den här enheten?
       *[other] Vill du låta { $appName } använda de här enheterna?
    }
usb-description =
    { $count ->
        [one] { $appName } kommer att kunna kommunicera direkt med enheten medan den är ansluten.
       *[other] { $appName } kommer att kunna kommunicera direkt med enheterna medan de är anslutna.
    }
usb-unknown-maker = Okänd tillverkare
usb-unknown-device = Okänd enhet

## Printing

print-title = Skriv ut
print-title-from-app = Skriv ut från { $appName }
print-accept = Skriv ut
print-no-printers = Inga skrivare hittades. Du kan lägga till en i Inställningar.
print-printer = Skrivare
print-printer-not-accepting = Tar inte emot dokument just nu
print-printer-paused = Pausad
print-back = Tillbaka
print-copies = Kopior
print-pages = Sidor
print-pages-all = Alla
print-pages-current = Aktuell
print-pages-selection = Markering
print-pages-range = Intervall
print-pages-range-hint = Till exempel 1-3, 5
print-paper = Papper
print-paper-letter = Letter
print-paper-legal = Legal
print-paper-executive = Executive
print-paper-tabloid = Tabloid
print-paper-statement = Statement
print-paper-envelope = Kuvert { $size }
print-orientation = Orientering
print-orientation-portrait = Stående
print-orientation-landscape = Liggande
print-two-sided = Dubbelsidig
print-two-sided-off = Av
print-two-sided-long-edge = Långsida
print-two-sided-short-edge = Kortsida
print-color = Färg
print-color-mode-color = Färg
print-color-mode-monochrome = Svartvitt

## More keyring and administrator words

keyring-cancel = Avbryt
keyring-unlock = Lås upp
polkit-administrator = Administratör

portal-deny = Tillåt inte
shortcuts-consent-title = Tillåt { $appName } att använda kortkommandon?
shortcuts-consent-description = Kortkommandona når { $appName } även när du använder andra appar.
shortcuts-record-title = Kortkommandon för { $appName }
shortcuts-record-description = Välj ett kortkommando och tryck sedan på de tangenter du vill använda. Backsteg rensar det.
shortcuts-not-set = Inte angivet
shortcuts-press-keys = Tryck på tangenter
shortcuts-unusable = { $shortcut } kan inte användas
shortcuts-taken = { $shortcut } används redan
shortcuts-save = Spara
keys-super = Super
keys-ctrl = Ctrl
keys-alt = Alt
keys-shift = Skift
keys-meta = Meta
keys-hyper = Hyper
keys-enter = Retur
keys-escape = Esc
keys-space = Mellanslag
keys-tab = Tabb
keys-backspace = Backsteg
keys-delete = Delete
keys-insert = Insert
keys-home = Home
keys-end = End
keys-page-up = Page Up
keys-page-down = Page Down
keys-print-screen = Print Screen
crash-reports-body = En rapport kan hjälpa till att lösa problemet. Den innehåller aldrig dina filer, det som visades på skärmen eller något som avslöjar vem du är.
crash-reports-remember = Gör likadant nästa gång utan att fråga
crash-reports-contents = Vad innehåller den?
crash-reports-dont-send = Skicka inte
crash-reports-send = Skicka
crash-reports-contents-title = Det här står i rapporten
crash-reports-contents-body = Det här är exakt vad som skulle skickas.
crash-reports-close = Stäng
polkit-allow-title = Tillåt den här ändringen?
polkit-allow-app-title = Tillåt att { $app } gör den här ändringen?
polkit-allow = Tillåt
print-open-settings = Skrivarinställningar
print-two-sided-by-hand = Manuellt
print-margins = Marginaler
print-margins-default = Standard
print-margins-none = Inga
print-margins-narrow = Smala
print-margins-wide = Breda
print-turn-pages-title = Vänd på sidorna
print-turn-pages-description = När { $printer } är klar lägger du tillbaka sidorna i pappersfacket så att de tomma sidorna på arken skrivs ut, med den första sidan först.
print-turn-pages-continue = Skriv ut på andra sidan
capture-this-app-subject = Den här appen
capture-this-app-object = den här appen
capture-screenshot-title = Tillåt { $appName } att ta en skärmbild?
capture-screenshot-description = { $appName } får en bild av det du väljer.
screen-share-remote-desktop-with-screen = { $appName } kan se det du väljer och använda de enheter du tillåter.
screen-share-remote-desktop-description = { $appName } kan använda de enheter du tillåter.
screen-share-devices = Enheter
screen-share-device-keyboard = Tangentbord
screen-share-device-pointer = Mus och styrplatta
screen-share-device-touchscreen = Pekskärm
screen-share-clipboard = Dela urklippet
screen-share-clipboard-description = Kopiera och klistra in åt båda hållen
screen-share-remember = Kom ihåg mitt val
screen-share-remember-description = { $appName } behöver inte fråga igen
capture-main-display = { $name } (huvudskärm)
shortcuts-restore = Tryck på Super+Esc för att få tillbaka dem.
window-capture-request = Tillåt { $app } att se dina fönster?
window-capture-description = Appen kan spela in valfritt fönster och visa anteckningar över helskärmsspel utan att fråga igen.
location-dialog-title = Tillåt platsåtkomst?
location-dialog-description = { $appName } vill veta var du befinner dig.
location-dialog-info = Du kan ändra detta när som helst under Integritet i Inställningar.
drive-access-title = Tillåt { $app } att använda { $drive }?
drive-access-title-unnamed = Tillåt { $app } att använda den här enheten?
drive-access-body = Det är en enhet på { $size }. { $app } kan läsa och ändra allt på den från nästa gång appen öppnas.
firewall-app-title = { $app } vill ta emot anslutningar från andra enheter
firewall-app-body = Enheter i dina hemnätverk och VPN samt virtuella maskiner kan ansluta till den. Om du är osäker bör du inte tillåta det. { $app } fortsätter fungera på den här datorn.
network-agent-auth-required = Lösenord krävs
network-agent-wifi-rejected = Det sparade lösenordet för ”{ $networkName }” fungerade inte. Ange det igen.
network-agent-wifi-secrets = Ange lösenordet för Wi-Fi-nätverket ”{ $networkName }”.
network-agent-connect = Anslut
network-agent-cancel = Avbryt
network-agent-password = Lösenord
changes-title =
    { $count ->
        [one] Ändra den här inställningen?
       *[other] Ändra dessa { $count } inställningar?
    }
changes-asked-by =
    { $count ->
        [one] { $requester } vill ändra den här inställningen.
       *[other] { $requester } vill ändra dessa inställningar.
    }
changes-asked =
    { $count ->
        [one] Ett program vill ändra den här inställningen.
       *[other] Ett program vill ändra dessa inställningar.
    }
changes-administrator = Om du godkänner måste du sedan ange ett administratörslösenord.
changes-setting = { $page } · { $setting }
changes-from-to = { $from } → { $to }
changes-on = På
changes-off = Av
changes-unknown = Okänt
changes-seconds =
    { $count ->
        [one] { $count } sekund
       *[other] { $count } sekunder
    }
changes-milliseconds = { $count } ms
changes-pixels = { $count } px
changes-decline = Ändra inte
changes-approve = Ändra
machines-review-stop = Tillåt { $requester } att stoppa { $machine }?
machines-review-delete = Tillåt { $requester } att radera { $machine }?
machines-review-run = Tillåt { $requester } att köra detta i { $machine }?
machines-review-read = Tillåt { $requester } att läsa den här filen i { $machine }?
machines-review-write = Tillåt { $requester } att skriva till den här filen i { $machine }?
machines-review-open = Tillåt { $requester } att öppna den här appen i { $machine }?
machines-review-copy = Tillåt { $requester } att kopiera { $machine }?
machines-review-drive = Tillåt { $requester } att använda skärmen i { $machine }?
machines-review-restore = Tillåt { $requester } att återställa { $machine } till en ögonblicksbild?
machines-review-change = Tillåt { $requester } att ändra { $machine }?
machines-review-program = ett program
machines-review-once = Detta ger tillåtelse en gång.
machines-review-replaces = En befintlig fil ersätts.
machines-review-copied = Programmet kan göra vad som helst i kopian.
machines-review-administrator = Körs som administratör
machines-review-account = Körs som { $account }
machines-review-folder = I { $folder }
machines-review-input = Får inmatning som inte visas här
machines-review-decline = Tillåt inte
machines-review-approve = Tillåt
administrator-managed = Den här datorn hanteras centralt
administrator-choose = Välj vad du vill göra som administratör.
administrator-restart = Börja om
administrator-settings = Inställningar
administrator-leave = Lämna kioskläget
administrator-sign-out = Logga ut
administrator-cancel = Avbryt
portal-launcher-website-title = Lägg till webbplatsen bland dina appar?
portal-launcher-website-description = { $site } öppnas i ett eget fönster från Start.
portal-launcher-title = Lägg till detta bland dina appar?
portal-launcher-description = { $appName } vill lägga till en app i Start.
portal-launcher-name = Namn
portal-launcher-add = Lägg till
vpn-certificate-untrusted = { $host } visade ett certifikat som inte kan verifieras ({ $reason }). Dess fingeravtryck är { $fingerprint }.
vpn-certificate-warning = Någon kan utge sig för att vara den här servern. Anslut bara om du väntade dig detta.
vpn-certificate-connect = Anslut ändå
network-agent-pin-title = SIM-PIN krävs
network-agent-pin-body = Ange PIN-koden för ditt SIM-kort för att använda mobildata.
network-agent-vpn-title = VPN-lösenord
network-agent-password-required = Ange lösenordet för att ansluta till ”{ $networkName }”.
network-agent-username = Användarnamn
network-agent-private-key-password = Den privata nyckelns lösenord
network-agent-service = Tjänst
network-agent-pin = PIN-kod
mount-title = Anslut till enhet
mount-domain = Domän
mount-pim = Multiplikator för personliga iterationer
mount-guest = Anslut som gäst
mount-hidden = Dold volym
mount-system = Systemvolym
mount-remember = Kom ihåg lösenordet
mount-unlock = Lås upp
post-pin-title = Ange PIN-koden som visas på { $device }
post-pin-wrong = PIN-koden stämde inte. Försök igen.
post-send = Skicka
