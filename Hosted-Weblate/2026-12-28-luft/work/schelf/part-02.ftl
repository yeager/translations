extension-access-wallpaper = Rita över bakgrundsbilden
    .needs = rita över bakgrundsbilden
extension-access-quick-settings = Lägg till rutor i snabbinställningarna
    .needs = lägga till rutor i snabbinställningarna
extension-access-taskbar = Lägg till knappar i aktivitetsfältet
    .needs = lägga till knappar i aktivitetsfältet
extension-access-search = Lägg till sökresultat
    .needs = lägga till sökresultat
extension-access-notifications = Skicka aviseringar
    .needs = skicka aviseringar
extension-access-weather = Se vädret där du är
    .needs = se vädret där du är
extension-access-location = Se ungefär var du är
    .needs = se ungefär var du är
extension-access-media = Se och styra det som spelas upp
    .needs = se och styra det som spelas upp
extension-access-popups = Visa paneler och små fönster
    .needs = visa paneler och små fönster
extension-access-typing = Skriva i andra appar
    .needs = skriva i andra appar
extension-access-sounds = Spela upp ljud
    .needs = spela upp ljud
extension-access-audio-levels = Följa takten i det som spelas upp
    .needs = följa takten i det som spelas upp
extension-access-calls = Veta när du deltar i ett samtal
    .needs = veta när du deltar i ett samtal
extension-access-locked-sounds = Fortsätta spela ljud när skärmen är låst
    .needs = fortsätta spela ljud när skärmen är låst
extension-access-input-sounds = Spela ett ljud när du skriver och klickar, utan att se vilka tangenter du använder
    .needs = spela ett ljud när du skriver och klickar, utan att se vilka tangenter du använder
extension-access-do-not-disturb = Pausa aviseringar en stund
    .needs = pausa aviseringar en stund
extension-access-screen-effects = Rita över och ändra utseendet på dina fönster och hela skärmen
    .needs = rita över och ändra utseendet på dina fönster och hela skärmen
extension-access-clipboard = Kopiera till urklipp
    .needs = kopiera till urklipp
extension-access-file-actions = Lägga till alternativ i menyn för filer och mappar i Rover
    .needs = lägga till alternativ i menyn för filer och mappar i Rover
extension-access-calendar = Se dina kalendrar och lägga till en egen
    .needs = se dina kalendrar och lägga till en egen
extension-access-network = Ansluta till { $hosts }
extension-access-listen = { $count ->
    [one] Ta emot anslutningar från enheter i ditt nätverk på port { $ports }
   *[other] Ta emot anslutningar från enheter i ditt nätverk på portarna { $ports }
}
    .needs = ta emot anslutningar från enheter i ditt nätverk
extension-access-helper = Kör ett eget program
extension-access-basics = Inget utöver grundläggande åtkomst
extension-inside-luft-input = Se vad du skriver och vad som visas på skärmen
extension-inside-luft-anything = Göra allt som { -luft } själv kan göra

full-access-files = Läsa, ändra och radera alla dina filer
full-access-devices = Använda alla enheter, till exempel USB-enheter, kameror och spelkontroller
full-access-clipboard = Läsa det du kopierar, även i bakgrunden
full-access-keyring = Läsa lösenord och nycklar som sparats i din nyckelring, även andra appars
full-access-programs = Starta valfritt program som du, utanför en sandlåda

verified-as = Verifierad som { $name }
verified-flathub = Verifierad som Flathub
verified-store = Verifierad av schelf.store

remove-title = Ta bort { $name }?
remove-extension = { $name } tas bort från ditt skrivbord.
remove-appimage = { $name } och dess fil i { $folder } raderas, inklusive allt du gav appen åtkomst till.
remove-app = { $name } tas bort från datorn. Dina filer och inställningar finns kvar.
remove-folder = { $name } och dess mapp raderas. Dina filer och inställningar finns kvar.
remove-system = { $name } tas bort för alla, inklusive inställningar och data.
remove-flatpak = { $name } tas bort från datorn och förlorar åtkomsten till de diskar och mappar du gav appen. Dina filer och inställningar finns kvar.
remove-cancel = Avbryt
remove-confirm = Ta bort

open-failed-title = { $name } startade inte
open-failed-need = { $kind ->
    [library] biblioteket { $name }
    [program] programmet { $name }
    [perlModule] Perl-modulen { $name }
    [pythonModule] Python-modulen { $name }
   *[typelib] GObject-bindningarna för { $name }
}
open-failed-missing-package = Appen behöver { $needed }, som saknas på datorn. Paketet { $package } innehåller det.
open-failed-missing = Appen behöver { $needed }, som saknas på datorn och inte finns i något av paketen som { -luft } kan lägga till.
open-failed-crashed = Appen kraschade direkt efter starten.
open-failed-closed = Appen stängdes direkt efter starten.
open-failed-output = Det sista appen skrev innan den stängdes
open-failed-cancel = Avbryt
open-failed-add = Lägg till { $name }
open-failed-close = Stäng

source-trust-add = Lägg till källa
source-trust-title = Lita på { $name }?
source-trust-description = Den som driver källan kan ändra programvaran på datorn. Paketen installeras för alla och kan köras som administratör. Lägg bara till källor du litar på.
source-trust-keys = { $count ->
    [one] Paketen kontrolleras mot den här nyckeln
   *[other] Paketen kontrolleras mot dessa nycklar
}

file-details = Detaljer
file-made-by = Utvecklad av
file-version = Version
file-size = Storlek
file-license = Licens
file-source = Källa
file-needs = Kräver
file-needs-description = Installeras från Flathub tillsammans med appen.
file-updates-from = Uppdateras från
file-updates = Uppdateringar
file-updates-bundle = Installera en nyare fil när en sådan blir tillgänglig.
file-updates-deb = Från utvecklarens programkälla om utvecklaren lägger till en sådan. Annars installerar du en nyare fil.
file-installs-to = Installeras i
file-installs-to-ubuntu = En separat miljö med Ubuntus programvara som kan läsa och ändra dina filer. Den första installationen hämtar Ubuntu, några hundra megabyte.
file-installs-to-appimage = Hålls uppdaterad när { -schelf } kan göra det.
file-installs-to-system = För alla på datorn, uppdateras tillsammans med { -luft }.
file-your-account = Ditt konto
file-system = System
file-file = Fil
file-source-updates = { $name } installeras från { $source } och får därför fortsatta uppdateringar.
file-source-added = Det är redan en av dina programkällor.
file-source-adds = Vid installation läggs den till bland dina programkällor.
file-source-unusable = Den innehåller en programkälla som { -luft } inte kan använda. Därför installeras den separat och får inga uppdateringar.

account-sign-in-title = Logga in på schelf.store
account-sign-in-description = Hämta apparna och versionerna som du har bjudits in att prova.
account-approve-title = Godkänn i webbläsaren
account-approve-description = Kontrollera att sidan visar den här koden och godkänn sedan.
account-declined = Inloggningen nekades i webbläsaren.
account-expired = Koden hann löpa ut innan den godkändes.
account-no-invitations = Du har inte bjudits in till något ännu.
account-sign-in = Logga in
account-sign-in-again = Logga in…
account-try-again = Försök igen
account-sign-out = Logga ut
account-done = Klar
account-cancel = Avbryt
account-open-page = Öppna sidan igen
account-ended = Din inloggning på schelf.store har avslutats
account-ended-description = Logga in igen för att fortsätta få det du bjudits in till.
account-lost-several = Du har inte längre åtkomst till vissa appar
account-lost = Du har inte längre åtkomst till versionen { $channel } av { $name }
account-lost-description = Det du installerade finns kvar och får framöver de offentliga versionerna.
account-close = Stäng
account-not-now = Inte nu

schelf-managed = Hanteras av din organisation
schelf-managed-downloaded = Din organisation tillåter bara att apparna som levereras med datorn körs
