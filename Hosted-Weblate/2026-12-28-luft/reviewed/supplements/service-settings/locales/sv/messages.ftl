drives-windows-read-only-title = Windows-disken är skrivskyddad
drives-windows-read-only = Windows stängdes inte av helt, så disken är skrivskyddad. Stäng av Windows helt för att skriva till den.

## Battery notifications

battery-left = { $level } % kvar.
battery-left-minutes = { $level } % kvar, ungefär { $minutes } min.
battery-left-hours = { $level } % kvar, ungefär { $hours } tim { $minutes } min.
battery-low-title = Låg batterinivå
battery-ups-low-title = Låg batterinivå i UPS:en
battery-critical-title = Batteriet är nästan slut
battery-ups-critical-title = UPS:ens batteri är nästan slut
battery-critical-suspend = { $left } Anslut laddaren nu, annars går datorn snart i viloläge.
battery-critical-power-off = { $left } Anslut laddaren nu, annars stängs datorn snart av.
battery-saver-title = Energisparläget är på
battery-saver-body = Det gör att batteriet räcker tills du ansluter laddaren.
battery-saver-turn-off = Stäng av

## Asking what kind of network a new network is

network-type-title = Är { $network } ett hemnätverk?
network-type-body = På ett hemnätverk kan dina andra enheter hitta datorn. På ett offentligt nätverk, till exempel på ett kafé, kan ingen annan enhet nå den.
network-type-home = Hemma
network-type-public = Offentligt

## Signing in over SSH

remote-login-signed-in-title = Inloggning via SSH från { $address }
remote-login-signed-in = { $account } loggade in. Om du inte vet vem det är kan du koppla från användaren i Inställningar.
remote-login-settings = Inställningar

## Secure Boot notifications
# Setting up Secure Boot means confirming Luft's signing key on a blue screen after a restart, with an eight-digit code.
# Don't call it a "key", so it isn't confused with the disk's recovery key.

secure-boot-source = Enhetssäkerhet
secure-boot-unfinished-title = Slutför konfigurationen av Secure Boot
secure-boot-missed = Den blå skärmen visas igen när du startar om, med samma kod som visas i Inställningar.
secure-boot-waiting = Nästa gång du startar om visas en blå skärm som ber om en kod. Öppna Inställningar för att se koden.
secure-boot-gave-up = Konfigurationen slutfördes inte efter några omstarter. Du kan slutföra den i Inställningar när du är redo.
secure-boot-show-steps = Visa steg

## Before the computer sleeps on its own

idle-sign-out-title = Loggar snart ut
idle-sign-out = Du loggas ut eftersom datorn inte används.
idle-sleep-title = Går snart över i viloläge
idle-sleep = Datorn går över i viloläge eftersom den inte används.

## Why the computer waits, shown wherever the system lists what holds it up

inhibit-lid-displays = En extern skärm är ansluten eller så ändrades skärmarna nyss
inhibit-power-saver = Sparar på batteriet
inhibit-power-keys = Skrivbordet avgör vad strömknapparna gör

## Printing notifications

printer-added = Skrivaren lades till
printer-test-page = Testsida
printer-not-taken = Skrivaren tog inte emot dokumentet

## Disk space and trash notifications

disk-low-named-title = Lite diskutrymme på { $name }
disk-low-named =
    { $trash ->
        [yes] Bara { $free } återstår på { $name }. Du kan frigöra utrymme genom att tömma papperskorgen.
       *[no] Bara { $free } återstår på { $name }.
    }
disk-low-title = Lite diskutrymme
disk-low =
    { $trash ->
        [yes] Bara { $free } återstår på datorn. Du kan frigöra utrymme genom att tömma papperskorgen.
       *[no] Bara { $free } återstår på datorn.
    }
disk-low-examine = Undersök
disk-low-empty-trash = Töm papperskorgen
trash-empty-title = Tömma papperskorgen?
trash-empty = Allt i den raderas permanent.
trash-empty-delete = Radera permanent
trash-empty-keep = Behåll

## USB devices plugged in while locked

usb-unlocked-one-title = { $name } är nu tillgänglig
usb-unlocked-one = Den anslöts medan skärmen var låst.
usb-unlocked-many-title =
    { $count ->
        [one] { $count } enhet är nu tillgänglig
       *[other] { $count } enheter är nu tillgängliga
    }
usb-unlocked-many = De anslöts medan skärmen var låst.

## Time zone

timezone-changed-title = Tidszonen uppdaterades
timezone-changed = Klockorna visar nu tiden i { $city }.
timezone-changed-offset = Klockorna visar nu tiden i { $city } ({ $offset }).

## Shared

notification-settings = Inställningar

recovery-request-title = Skapa en personlig återställningsnyckel
recovery-request-body = En administratör vill aktivera betrodd start. Spara först din egen återställningsnyckel i Inställningar.
