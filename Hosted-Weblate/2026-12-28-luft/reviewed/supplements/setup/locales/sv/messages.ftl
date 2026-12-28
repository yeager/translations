## Buttons used across steps

setup-continue = Fortsätt
setup-back = Tillbaka
setup-cancel = Avbryt
setup-close = Stäng
setup-not-now = Inte nu
setup-try-again = Försök igen
setup-restart = Starta om
setup-restart-now = Starta om nu
setup-restart-later = Starta om senare
setup-saving = Sparar

## Install progress, shown at the bottom of every step while Luft copies

setup-installing-label = Installerar Luft
setup-installing-progress = Installerar, { $progress }

## Choosing from a list (language, keyboard, time zone)

setup-picker-search = Sök
setup-picker-no-match = Inga träffar

## Welcome step: language, keyboard and time zone

setup-region-title = Välkommen till Luft
setup-region-yours-title = Ditt språk och din region
setup-region-language = Språk
setup-region-keyboard = Tangentbord
setup-region-time-zone = Tidszon
setup-region-intro-guessed-computer = Nu sätter vi igång. Vi har gissat de här utifrån datorn, så ändra det som inte stämmer.
setup-region-intro-guessed = Nu sätter vi igång. Vi har gissat { $guesses }, så ändra det som inte stämmer.
setup-region-guess-from-computer = { $fields } utifrån datorn
setup-region-guess-from-network = { $fields } utifrån nätverket
setup-region-field-language = språket
setup-region-field-keyboard = tangentbordet
setup-region-field-time-zone = tidszonen

## Note that Luft is still early, shown after the welcome step

setup-early-title = Luft är inte färdigt ännu
setup-early-body = Luft fungerar för vardagsbruk, men saker kommer fortfarande att ändras, sluta fungera eller saknas.
setup-early-reports = Berätta för oss om något ser ut eller känns fel. Inget är för litet, inte ens en ikon som ligger en bildpunkt fel.
setup-early-nightly = Det här är ett nattbygge som knappt har använts innan det når dig.
setup-early-nightly-stable = Det här är ett nattbygge som knappt har använts innan det når dig. Byt senare till den stabila versionen i Inställningar om du vill ha färre överraskningar.
setup-early-report = Rapportera ett problem på github.com/Lantharos/Luft/issues

## Who the computer is for

setup-owner-title = Vem ska använda datorn?
setup-owner-me = Jag
setup-owner-me-description = Konfigurera den för dig själv nu.
setup-owner-someone-else = Någon annan
setup-owner-someone-else-description = Installera Luft nu. Ägaren konfigurerar det vid första starten.

## Joining an organization

setup-organization-join = Anslut till en organisation…
setup-organization-code-title = Anslut till en organisation
setup-organization-code-description = Ange koden som din organisation gav dig.
setup-organization-code = Kod
setup-organization-cancel = Avbryt
setup-organization-title = Datorn ansluts till { $organization }
setup-organization-description = { $organization } bestämmer dessa inställningar och håller dem uppdaterade.
setup-organization-nothing = { $organization } bestämmer inga inställningar ännu.
setup-organization-unusable-title = Datorn ansluts inte till någon organisation
setup-organization-unusable-description = Filen på USB-minnet kan inte användas, så Luft installeras utan den.

## Where Luft goes

setup-destination-choose-title = Var ska Luft installeras?
setup-destination-choose-description = Välj hur Luft ska få plats på den här datorn. Inget ändras förrän du bekräftar.
setup-destination-alongside-title = Gör plats bredvid Windows
setup-destination-alongside-description = Windows krymps för att ge plats åt Luft. Dina filer i Windows förblir som de är.
setup-destination-whole-title = Välj en disk
setup-destination-whole-description = Luft tar hela disken. Allt på den raderas.
setup-destination-custom-title = Välj utrymmet för Luft
setup-destination-custom-description = Använd Diskar för att ordna diskarna som du vill.
setup-destination-replace-title = Ersätt { $system }
setup-destination-replace-description = Luft tar dess plats och behåller det som är ditt.
setup-destination-meet-title = Bredvid Windows
setup-destination-meet-description = Meet Luft har redan gjort plats, så Windows förblir precis som det är.
setup-destination-meet-drive-title = På { $drive }
setup-destination-meet-drive-description = Meet Luft har redan gjort plats på en annan disk, och Luft startar därifrån med egna startfiler.
setup-destination-looking = Letar efter diskar

setup-destination-meet-choice = Bredvid Windows
setup-destination-meet-choice-description = Använd de { $size } som Meet Luft har gjort plats för bredvid Windows.
setup-destination-meet-drive-choice = På { $drive }
setup-destination-meet-drive-choice-description = Använd de { $size } som Meet Luft har gjort plats för på { $drive }.
setup-destination-alongside-choice = Bredvid { $windows }
setup-destination-alongside-choice-description = Behåll Windows och dess filer och ge Luft en del av disken.
setup-destination-replace-choice = Ersätt { $system }
setup-destination-replace-choice-description = Behåll dina filer, ditt konto och dina inställningar och låt Luft ta dess plats.
setup-destination-whole-choice = Använd en hel disk
setup-destination-whole-choice-description = Radera en disk och ge hela den till Luft.
setup-destination-try-choice = Prova bara Luft
setup-destination-custom-choice = Anpassat
setup-destination-custom-choice-description = Ordna partitionerna själv i Diskar.

setup-destination-more-options = Fler alternativ
setup-destination-starting = Startar
setup-destination-replace = Ersätt
setup-destination-install = Installera Luft

## Confirming where Luft goes

setup-confirm-replace-title = Vill du ersätta { $system }?
setup-confirm-erase-title = Vill du radera { $drive }?
setup-confirm-shrink-title = Vill du krympa Windows till { $size }?
setup-confirm-meet-title = Vill du installera Luft bredvid Windows?
setup-confirm-meet-drive-title = Vill du installera Luft på { $drive }?
setup-confirm-free-title = Vill du installera Luft på det lediga utrymmet?
setup-confirm-replace-keep-old = Luft börjar kopiera direkt. Det gamla systemet startar inte längre, och dess filer finns kvar tills du tar bort dem. Luft kan inte krypteras på det här sättet, så den som har disken kan läsa dina filer.
setup-confirm-replace-erase-old = Luft börjar kopiera direkt. Det gamla systemet raderas för gott, och dina filer stannar där de är.
setup-confirm-erase-description = Allt på disken raderas för gott, även andra system och filer.
setup-confirm-empty-title = Installera Luft på { $drive }?
setup-confirm-empty-description = Disken är tom, så ingenting går förlorat. Luft börjar kopiera direkt.
setup-confirm-install-description = Luft börjar kopiera direkt. Du kan konfigurera ditt konto under tiden.
setup-confirm-erase = Radera och installera
setup-confirm-install = Installera

## Encryption

setup-account-length = Använd minst 8 tecken och färre än 512 byte.
setup-account-encrypted = Ditt lösenord skyddar ditt konto och krypterar dina filer.
setup-account-recovery = Skapa en återställningsnyckel
setup-account-recovery-warning = Utan en nyckel kan du bli utelåst från dina filer om du glömmer lösenordet. Du kan lägga till en senare i Inställningar.
setup-protect-title = Skydda dina filer
setup-protect-tpm = Kryptera datorn så att ingen kan läsa dina filer utan att logga in, även om den kommer bort. Den låses upp av sig själv när den startar.
setup-protect-passphrase = Kryptera datorn så att ingen kan läsa dina filer utan din lösenfras, även om den kommer bort.
setup-protect-passphrase-secure-boot-off = Kryptera datorn så att ingen kan läsa dina filer utan lösenfrasen, även om den försvinner. Aktivera säker start i datorns startinställningar så kan Luft låsa upp sig självt.
setup-protect-keep-safe = Förvara återställningsnyckeln på ett säkert ställe, inte tillsammans med datorn. Du behöver den om datorn någon gång inte kan låsa upp sig själv.
setup-protect-passphrase-label = Lösenfras
setup-protect-repeat = Skriv den igen
setup-protect-mismatch = De stämmer inte överens
setup-protect-key-label = Återställningsnyckel { $key }
setup-protect-save-usb = Spara på en USB-disk…
setup-protect-print = Skriv ut…
setup-protect-write = Skriv ned den…
setup-protect-usb-title = Spara på en USB-disk
setup-protect-usb-plug = Anslut en USB-disk att spara nyckeln på. Ingenting annat på den ändras.
setup-protect-usb-save = Spara
setup-protect-usb-done = Sparat
setup-protect-usb-close-saved = Klar
setup-protect-usb-saved = Nyckeln har sparats på { $drive }. Du kan ta ut disken nu.
setup-protect-printed = Skickat till skrivaren. Förvara sidan på en säker plats.
setup-protect-written = Nedskrivet och kontrollerat. Förvara papperet på en säker plats.
setup-protect-print-failed = Nyckeln kunde inte skrivas ut
setup-protect-close = Stäng
setup-protect-skip = Kryptera inte
setup-protect-encrypt = Kryptera
setup-protect-claiming = Förbereder

## Making room next to Windows

setup-alongside-hint = Dra för att dela { $drive } mellan Windows och Luft. Windows behåller alla sina filer och lite utrymme att växa.
setup-windows-bitlocker = Windows håller den här disken låst med BitLocker, så Luft kan inte göra plats på den. Stäng av enhetskryptering i Windows, eller krymp disken i Diskhantering och välj det lediga utrymmet under Anpassat.
setup-windows-hibernated = Windows är i viloläge eller stängdes av med Snabbstart, så disken kan inte ändras på ett säkert sätt. Starta Windows, håll ned Skift medan du väljer Stäng av och starta sedan Luft igen.
setup-windows-dirty = Windows-disken behöver en snabb kontroll först. Starta Windows, starta om det en gång och starta sedan Luft igen.
setup-windows-full = Windows behöver nästan hela sin disk. Frigör ungefär { $size } i Windows och starta sedan Luft igen.

## Room made by Meet Luft

setup-meet-room-luft = Luft, { $size }
setup-meet-room-packed = Det du packade i Windows, { $size }, packas upp i ditt nya konto.

## The moving box packed in Windows with Meet Luft, which opens with the code Meet Luft showed

setup-box-title = Packa upp det du tog med från Windows?
setup-box-description = Ange koden som Meet Luft visade i Windows för att packa upp det i ditt nya konto.
setup-box-code = Kod från Meet Luft
setup-box-open = Packa upp
setup-box-skip = Lämna det kvar

## Windows options

setup-windows-fast-startup = Stäng av Snabbstart i Windows
setup-windows-fast-startup-description = Då stängs Windows av helt, så ljud, Wi-Fi och Bluetooth startar på nytt i Luft och disken förblir tillgänglig.
setup-windows-clock = Håll klockan rätt i båda
setup-windows-bluetooth = Ta med dina Bluetooth-enheter
setup-windows-bluetooth-description =
    { $count ->
        [one] { $count } enhet som är ihopparad i Windows fungerar i Luft utan att paras ihop igen.
       *[other] { $count } enheter som är ihopparade i Windows fungerar i Luft utan att paras ihop igen.
    }

## Choosing a drive

setup-drives-label = Diskar
setup-drives-none = Det finns ingen disk som Luft kan använda. Anslut en och leta igen.
setup-drive-has-windows = Har { $windows }
setup-drive-empty = Tom
setup-drive-partitions =
    { $count ->
        [one] Har { $count } partition
       *[other] Har { $count } partitioner
    }

## Custom space

setup-custom-open-disks = Öppna Diskar
setup-custom-looking = Letar
setup-custom-look-again = Leta igen
setup-custom-free-label = Ledigt utrymme
setup-custom-free-space = { $size } ledigt utrymme
setup-custom-on-drive = På { $drive }
setup-custom-none = Frigör minst { $size } i Diskar och leta sedan igen. Luft installeras på det utrymme du lämnar ledigt.

## Replacing a Linux system

setup-replace-stays = Det här behålls
setup-replace-changes = Det här ändras
setup-replace-keeps-account = Dina filer och ditt konto { $account }
setup-replace-keeps-account-password = Dina filer och ditt konto { $account } med lösenordet
setup-replace-keeps-accounts =
    { $count ->
        [one] Det andra kontot på systemet, med dess filer
       *[other] De { $count } andra kontona på systemet, med deras filer
    }
setup-replace-keeps-networks =
    { $count ->
        [one] { $count } nätverksanslutning, med Wi-Fi-lösenordet
       *[other] { $count } nätverksanslutningar, med Wi-Fi-lösenorden
    }
setup-replace-keeps-drives = { $drives }, monteras vid start som förut
setup-replace-keeps-hostname = Datorns namn, { $hostname }, och dess SSH-nycklar
setup-replace-keeps-old = { $system } startar inte längre. Systemfilerna sparas som old-system tills du tar bort dem i Diskar eller Inställningar.
setup-replace-erases-system = Systempartitionen för { $system } raderas. Dina filer ligger på en egen partition och förblir som de är.
setup-replace-clears-boot = Dess /boot-partition töms för att rymma Lufts startfiler.
setup-replace-leaves-packages =
    { $count ->
        [one] { $count } paket som du installerat från Fedora följer inte med.
       *[other] { $count } paket som du installerat från Fedora följer inte med.
    }
setup-replace-apps = Appar som är installerade där följer inte med. Hämta dem igen från Schelf.

setup-replace-blocked-encrypted = Systemet är krypterat, så det går ännu inte att ersätta det och behålla dina filer.
setup-replace-blocked-single = Dina filer delar partition med systemet, så det går ännu inte att ersätta det och behålla dem.
setup-replace-blocked-layout = Diskens partitionsindelning kan ännu inte ersättas av Luft.
setup-replace-blocked-startup = EFI-systempartitionen är för liten för Luft, och det finns ingen /boot-partition att använda i stället.
setup-replace-blocked-no-account = Det finns inget konto att ta med.
setup-replace-blocked-full = Dess disk har för lite ledigt utrymme för Luft. Frigör ungefär { $size } på den och starta sedan Luft igen.
setup-replace-blocked-too-small = Systempartitionen är för liten. Luft behöver minst { $size }.
setup-replace-blocked-running = Luft startar från systemet just nu. Starta Luft från ett USB-minne för att ersätta det.
setup-replace-blocked-read-only = Disken är skrivskyddad.

## Connecting to the internet

setup-network-title = Anslut till internet
setup-network-intro = Valfritt. Det låter Luft ställa in klockan och tidszonen och håller dig ansluten när Luft har installerats.
setup-network-intro-owner = Valfritt. Det låter Luft ställa in klockan och hämta uppdateringar.
setup-network-unavailable = Inga nätverk är tillgängliga just nu. Du kan ansluta senare från Snabbinställningar.
setup-network-looking = Letar efter nätverk
setup-network-cable = Ansluten med kabel
setup-network-show-all = Visa alla nätverk
setup-network-skip = Hoppa över
setup-network-failed = Det gick inte att ansluta
setup-network-wrong-password = Fel lösenord
setup-network-connected = Ansluten
setup-network-connecting = Ansluter
setup-network-saved = Sparat
setup-network-password = Lösenord
setup-network-join = Anslut

## Account

setup-account-title = Vem använder den här datorn?
setup-account-password-title = Välj ett lösenord för { $name }
setup-account-description = Det här är kontot du loggar in med. Du kan lägga till fler personer senare i Inställningar.
setup-account-full-name = Ditt namn
setup-account-full-name-example = Astrid Lindgren
setup-account-user-name = Användarnamn
setup-account-password = Lösenord
setup-account-repeat = Skriv det igen
setup-account-user-name-invalid = Använd gemener, siffror, - och _
setup-account-computer-name = Datornamn
setup-account-computer-name-invalid = Använd små bokstäver, siffror och bindestreck, utan bindestreck i början eller slutet
setup-account-full-name-invalid = Utelämna kommatecken och kolon
setup-account-mismatch = Lösenorden stämmer inte överens

## Installing

setup-finishing-failed-title = Det gick inte att installera Luft
setup-finishing-failed-stick = Datorn startar fortfarande som förut. Försök igen eller fortsätt använda Luft från USB-minnet.
setup-finishing-failed-erased = Det som Luft ersätter har redan raderats, så datorn kanske inte startar. Försök igen innan du startar om den.
setup-finishing-failed-trying = Datorn startar fortfarande som förut. Försök igen eller fortsätt använda Luft som det är nu.
setup-finishing-try-again = Försök igen
setup-finishing-details = Detaljer
setup-finishing-details-title = Vad gick fel
setup-finishing-use-stick = Använd Luft från USB-minnet
setup-finishing-keep-trying = Fortsätt prova Luft
setup-finishing-installed-title = Luft är installerat
setup-finishing-secure-boot-stick = Efter omstarten visas en blå skärm som ber om den här koden för att slutföra konfigurationen av säker start. Ta ut USB-minnet när Luft har startat.
setup-finishing-secure-boot = Efter omstarten visas en blå skärm som ber om den här koden för att slutföra konfigurationen av säker start.
setup-finishing-restart-started-stick = Starta om för att börja använda det. Ta ut USB-minnet när Luft har startat.
setup-finishing-restart = Starta om för att börja använda det.
setup-handover-secure-boot-stick = Efter omstarten visas en blå skärm som ber om den här koden. Ta ut USB-minnet när Luft har startat.
setup-handover-secure-boot = Efter omstarten visas en blå skärm som ber om den här koden.
setup-handover-restart-stick = Starta om för att förbereda datorn för ägaren. Ta ut USB-minnet när Luft har startat.
setup-handover-restart = Starta om för att förbereda datorn för ägaren.
setup-finishing-installing-title = Installerar Luft
setup-finishing-description = Luft kopieras till datorn. Det tar några minuter.
setup-finishing-plug-in = Låt datorn vara ansluten till laddaren tills det är klart.
setup-stage-idle = Förbereder
setup-stage-preparing = Gör plats för Luft
setup-stage-copying = Kopierar Luft
setup-stage-waiting = Slutför
setup-stage-configuring = Konfigurerar ditt konto
setup-stage-finished = Klart

## What kind of network the computer is on, asked on the first start

setup-network-type-title = Vad är det här för slags nätverk?
setup-network-type-description = Du är ansluten till { $network }.
setup-network-type-home = Hemma
    .detail = Hemma eller på jobbet. Strömning, spel och fildelning fungerar direkt
setup-network-type-public = Offentligt
    .detail = På ett kafé, hotell eller en flygplats. Ingenting på nätverket kan nå datorn

## Finishing Secure Boot at startup (adding Luft's key on shim's blue screen)
## The blue screen is always in English, so $option, $question and $prompt are its
## own words, which stay in English and in quotes.

setup-enroll-press-any-key = Tryck på valfri tangent. Du har en minut på dig.
setup-enroll-choose = Välj ”{ $option }”
setup-enroll-confirm = Vid ”{ $question }”, välj ”{ $option }”
setup-enroll-type = Vid ”{ $prompt }”, skriv koden och tryck på Enter, välj sedan ”{ $option }”
setup-enroll-code-label = Kod { $code }
setup-enroll-code-hint = Skriv alla åtta siffror utan mellanslag. Ingenting visas medan du skriver.
setup-enroll-missed = Om du missar den blå skärmen startar Luft ändå och du kan försöka igen.
setup-secure-boot-finish-title = Slutför konfigurationen av säker start
setup-secure-boot-pending = Efter nästa omstart visas en blå skärm som ber om den här koden för att slutföra konfigurationen av säker start.
setup-secure-boot-not-set-up = Säker start är ännu inte konfigurerad för Luft, så Luft startar utan sin startmeny. Hämta en kod, starta om och använd tangentbordet på den blå skärmen.
setup-secure-boot-getting = Hämtar din kod
setup-secure-boot-get-code = Hämta en kod

## Fingerprint

setup-fingerprint-title = Logga in med fingret
setup-fingerprint-description = Lås upp Luft med en beröring i stället för att skriva lösenordet. Du kan lägga till fler fingrar senare i Inställningar.
setup-security-key-title = Logga in med din säkerhetsnyckel
setup-security-key-description = Lås upp Luft med din nyckel i stället för lösenordet.
setup-security-key-add = Lägg till en säkerhetsnyckel…
setup-fingerprint-which = Vilket finger?
setup-fingerprint-another = Vill du lägga till ett finger till?
setup-fingerprint-finger = Finger
setup-fingerprint-no-reader = Fingeravtrycksläsaren svarar inte. Du kan lägga till ett fingeravtryck senare i Inställningar.
setup-fingerprint-add = Lägg till fingeravtryck
setup-fingerprint-choose-another = Välj ett annat finger

## Done

setup-ready-title = Allt är klart
setup-ready-secure-boot = Starta om en gång till för att slutföra konfigurationen av säker start. En blå skärm ber då om den här koden.
setup-ready-done = Skrivbordet är klart. Ha det så kul med Luft.
setup-ready-start-title = Start
setup-ready-start-detail = Dina appar, filer och sökning nås från aktivitetsfältet eller med Super-tangenten.
setup-ready-schelf-title = Schelf
setup-ready-schelf-detail = Hämta fler appar och håll dem uppdaterade.
setup-ready-settings-title = Inställningar
setup-ready-settings-detail = Wi-Fi, konton, bakgrundsbild och allt annat.
setup-ready-settings-secure-boot = Slutför konfigurationen av säker start när du vill, under Säkerhet.
setup-ready-start = Börja använda Luft

## Installed for someone else: the last screen of whoever installed it

setup-handed-over-title = Redo för ägaren
setup-handed-over-description = När datorn startas väljer ägaren språk, konto och lösenord.
setup-handed-over-secure-boot = Säker start är aktiverad
setup-handed-over-sealed = Disken är förseglad
setup-shut-down = Stäng av

## The first screen its owner sees

setup-welcome-title = Välkommen till din nya dator
setup-welcome-line = Några frågor, sedan är den din.
setup-welcome-organization = Datorn tillhör { $organization } och följer dess policy.
setup-welcome-start = Kom igång
