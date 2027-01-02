ludusavi = Ludusavi
language = Språk
game-name = Namn
total-games = Spel
file-size = Storlek
file-location = Plats
overall = Sammanlagt
status = Status
cli-unrecognized-games = Ingen information för dessa spel:
cli-unable-to-request-confirmation = Kunde inte begära bekräftelse.
    .winpty-workaround = Om du använder en Bash-emulator (som Git Bash) kan du prova att köra winpty.
cli-backup-id-with-multiple-games = Det går inte att ange säkerhetskopians ID vid återställning av flera spel.
cli-invalid-backup-id = Ogiltigt ID för säkerhetskopian.
badge-failed = MISSLYCKADES
badge-duplicates = DUPLIKATER
badge-duplicated = DUPLICERAD
badge-ignored = IGNORERAD
badge-redirected-from = FRÅN: { $path }
badge-redirecting-to = TILL: { $path }
some-entries-failed = Vissa poster kunde inte behandlas. Leta efter { badge-failed } i utmatningen för mer information. Kontrollera att du har åtkomst till filerna och att sökvägarna inte är för långa.
cli-game-line-item-redirected = Omdirigerad från: { $path }
cli-game-line-item-redirecting = Omdirigeras till: { $path }
button-backup = Säkerhetskopiera
button-preview = Förhandsgranska
button-restore = Återställ
button-nav-backup = SÄKERHETSKOPIERING
button-nav-restore = ÅTERSTÄLLNING
button-nav-custom-games = ANPASSADE SPEL
button-nav-other = ÖVRIGT
button-add-game = Lägg till spel
button-continue = Fortsätt
button-cancel = Avbryt
button-cancelling = Avbryter…
button-okay = OK
button-select-all = Markera alla
button-deselect-all = Avmarkera alla
button-enable-all = Aktivera alla
button-disable-all = Inaktivera alla
button-customize = Anpassa
button-exit = Avsluta
button-show = Visa
button-comment = Kommentera
button-lock = Lås
button-unlock = Lås upp
# This opens a download page.
button-get-app = Hämta { $app }
button-validate = Kontrollera giltighet
button-override-manifest = Åsidosätt manifestet
button-extend-manifest = Utöka manifestet
button-sort = Sortera
button-download = Hämta
button-upload = Ladda upp
button-ignore = Ignorera
no-roots-are-configured = Lägg till rotmappar för att säkerhetskopiera ännu mer data.
config-is-invalid = Fel: Konfigurationsfilen är ogiltig.
manifest-is-invalid = Fel: Manifestfilen är ogiltig.
manifest-cannot-be-updated = Fel: Det gick inte att söka efter en uppdatering av manifestfilen. Är internetanslutningen bruten?
cannot-prepare-backup-target = Fel: Det gick inte att förbereda målmappen för säkerhetskopieringen (skapa eller tömma mappen). Om mappen är öppen i filhanteraren kan du prova att stänga den: { $path }
unreadable-backup-mapping = Fel: Det gick inte att läsa spelets säkerhetskopieringshistorik, så spelet kommer inte att säkerhetskopieras. Reparera den här filen eller flytta spelets säkerhetskopieringsmapp för att fortsätta: { $path }
missing-backup-mapping = Fel: Filen med spelets säkerhetskopieringshistorik saknas, så spelet kommer inte att säkerhetskopieras. Återställ den här filen eller flytta spelets säkerhetskopieringsmapp för att fortsätta: { $path }
restoration-source-is-invalid = Fel: Återställningskällan är ogiltig (den finns inte eller är inte en mapp). Kontrollera platsen: { $path }
registry-issue = Fel: Vissa registerposter hoppades över.
unable-to-browse-file-system = Fel: Det gick inte att bläddra i filsystemet.
unable-to-open-directory = Fel: Det gick inte att öppna mappen:
unable-to-open-url = Fel: Det gick inte att öppna URL:en:
unable-to-configure-cloud = Det gick inte att konfigurera molnet.
unable-to-synchronize-with-cloud = Det gick inte att synkronisera med molnet.
cloud-synchronize-conflict = Det finns en konflikt mellan dina lokala säkerhetskopior och dem i molnet. Skicka upp eller hämta filerna för att lösa konflikten.
command-unlaunched = Kommandot startades inte: { $command }
command-terminated = Kommandot avslutades oväntat: { $command }
command-failed = Kommandot misslyckades med koden { $code }: { $command }
processed-games =
    { $total-games } { $total-games ->
        [one] spel
       *[other] spel
    }
processed-games-subset =
    { $processed-games } av { $total-games } { $total-games ->
        [one] spel
       *[other] spel
    }
processed-size-subset = { $processed-size } av { $total-size }
field-backup-target = Säkerhetskopiera till:
field-restore-source = Återställ från:
field-custom-files = Sökvägar:
field-custom-registry = Register:
field-sort = Sortera:
field-redirect-source =
    .placeholder = Källa (ursprunglig plats)
field-redirect-target =
    .placeholder = Mål (ny plats)
field-roots = Rotmappar:
field-backup-excluded-items = Undantag vid säkerhetskopiering:
field-redirects = Omdirigeringar:
# This appears next to the number of full backups that you'd like to keep.
# A full backup includes all save files for a game.
field-retention-full = Fullständiga:
# This appears next to the number of differential backups that you'd like to keep.
# A differential backup includes only the files that have changed since the last full backup.
field-retention-differential = Differentiella:
field-backup-format = Format:
field-backup-compression = Komprimering:
# The compression level determines how much compresison we perform.
field-backup-compression-level = Nivå:
label-manifest = Manifest
# This shows the time when we checked for an update to the manifest.
label-checked = Kontrollerat
# This shows the time when we found an update to the manifest.
label-updated = Uppdaterat
label-new = Ny
label-removed = Borttagen
label-comment = Kommentar
label-unchanged = Oförändrad
label-backup = Säkerhetskopiering
label-scan = Genomsökning
label-filter = Filter
label-unique = Unik
label-complete = Fullständig
label-partial = Partiell
label-enabled = Aktiverad
label-disabled = Inaktiverad
# https://en.wikipedia.org/wiki/Thread_(computing)
label-threads = Trådar
label-cloud = Moln
# A "remote" is what Rclone calls cloud systems like Google Drive.
label-remote = Fjärrlagring
label-remote-name = Namn på fjärrlagringen
label-folder = Mapp
# An executable file
label-executable = Körbar fil
# Options given to a command line program
label-arguments = Argument
label-url = URL
# https://en.wikipedia.org/wiki/Host_(network)
label-host = Värd
# https://en.wikipedia.org/wiki/Port_(computer_networking)
label-port = Port
label-username = Användarnamn
label-password = Lösenord
# This is a specific website or service that provides some cloud functionality.
# For example, Nextcloud and Owncloud are providers of WebDAV services.
label-provider = Leverantör
label-custom = Anpassad
label-none = Ingen
label-change-count = Ändringar: { $total }
label-unscanned = Inte genomsökt
# This refers to a local file on the computer
label-file = Fil
label-game = Spel
# Aliases are alternative titles for the same game.
label-alias = Alias
label-original-name = Ursprungligt namn
# Which manifest a game's data came from
label-source = Källa
# This refers to the main Ludusavi manifest: https://github.com/mtkennerly/ludusavi-manifest
label-primary-manifest = Huvudmanifest
# This refers to how we integrate a custom game with the manifest data.
label-integration = Integrering
# This is a folder name where a specific game is installed
label-installed-name = Installationsmappens namn
# This refers to how many backups to keep for a game.
label-retention = Antal att behålla
label-running = Körs
label-pending = Väntar
store-ea = EA
store-epic = Epic
store-faugus = Faugus
store-gog = GOG
store-gog-galaxy = GOG Galaxy
store-heroic = Heroic
store-legendary = Legendary
store-lutris = Lutris
store-microsoft = Microsoft
store-origin = Origin
store-prime = Prime Gaming
store-steam = Steam
store-uplay = Uplay
store-other-home = Hemmapp
# This would be a folder acting as a virtual C: drive, created by Wine.
store-other-wine = Wine-prefix
# This would be a folder with typical Windows system folders,
# like "Program Files (x86)" and "Users".
store-other-windows = Windows-enhet
# This would be a folder with typical Linux system folders,
# like "home" and "opt".
store-other-linux = Linux-enhet
# This would be a folder with typical Mac system folders,
# like "Applications" and "Users".
store-other-mac = Mac-enhet
store-other = Annan
backup-format-simple = Enkelt
backup-format-zip = Zip
compression-none = Ingen
# "Deflate" is a proper noun: https://en.wikipedia.org/wiki/Deflate
compression-deflate = Deflate
compression-bzip2 = Bzip2
compression-zstd = Zstd
theme = Tema
theme-light = Ljust
theme-dark = Mörkt
redirect-bidirectional = Dubbelriktad
reverse-redirects-when-restoring = Vänd ordningen på omdirigeringarna vid återställning
redirect-wine = Omdirigera automatiskt mellan Windows och Wine
show-disabled-games = Visa inaktiverade spel
show-unchanged-games = Visa oförändrade spel
show-unscanned-games = Visa spel som inte har genomsökts
override-max-threads = Åsidosätt högsta antalet trådar
synchronize-automatically = Synkronisera automatiskt
prefer-alias-display = Visa alias i stället för det ursprungliga namnet
skip-unconstructive-backups = Hoppa över säkerhetskopiering när data skulle tas bort utan att läggas till eller uppdateras
explanation-for-exclude-store-screenshots = Undanta butiksspecifika skärmbilder vid säkerhetskopiering
explanation-for-exclude-cloud-games = Säkerhetskopiera inte spel med molnstöd på dessa plattformar
consider-doing-a-preview =
    Om du inte redan har gjort det kan du förhandsgranska först
    för att undvika överraskningar.
confirm-backup =
    Vill du verkligen fortsätta med säkerhetskopieringen? { $path-action ->
        [merge] Nya sparade speldata kommer att slås samman med innehållet i målmappen:
       *[create] Målmappen kommer att skapas:
    }
confirm-restore =
    Vill du verkligen fortsätta med återställningen?
    Befintliga filer kommer att skrivas över med säkerhetskopiorna härifrån:
confirm-cloud-upload =
    Vill du ersätta filerna i molnet med dina lokala filer?
    Dina filer i molnet ({ $cloud-path }) blir en exakt kopia av dina lokala filer ({ $local-path }).
    Filer i molnet kommer att uppdateras eller tas bort efter behov.
confirm-cloud-download =
    Vill du ersätta dina lokala filer med filerna i molnet?
    Dina lokala filer ({ $local-path }) blir en exakt kopia av dina filer i molnet ({ $cloud-path }).
    Lokala filer kommer att uppdateras eller tas bort efter behov.
confirm-add-missing-roots = Vill du lägga till dessa rotmappar?
no-missing-roots = Inga ytterligare rotmappar hittades.
loading = Läser in…
preparing-backup-target = Förbereder säkerhetskopieringsmappen…
updating-manifest = Uppdaterar manifestet…
no-cloud-changes = Inga ändringar att synkronisera
backups-are-valid = Dina säkerhetskopior är giltiga.
backups-are-invalid =
    Säkerhetskopiorna för dessa spel verkar vara ogiltiga.
    Vill du skapa nya fullständiga säkerhetskopior för dessa spel?
saves-found = Sparade speldata hittades.
no-saves-found = Inga sparade speldata hittades.
# This is tacked on to form something like "Back up (no confirmation)",
# meaning we would perform an action without asking the user if they're sure.
suffix-no-confirmation = utan bekräftelse
# This is shown when a setting will only take effect after closing and reopening Ludusavi.
suffix-restart-required = omstart krävs
# This is shown next to experimental settings, like "Redirect Wine (experimental)".
suffix-experimental = experimentell
prefix-error = Fel: { $message }
prefix-warning = Varning: { $message }
cloud-app-unavailable = Säkerhetskopiering till molnet är inaktiverad eftersom { $app } inte är tillgängligt.
cloud-not-configured = Säkerhetskopiering till molnet är inaktiverad eftersom ingen molnlagring har konfigurerats.
cloud-path-invalid = Säkerhetskopiering till molnet är inaktiverad eftersom sökvägen för säkerhetskopiering är ogiltig.
game-is-unrecognized = Ludusavi känner inte igen det här spelet.
game-has-nothing-to-restore = Det här spelet har ingen säkerhetskopia att återställa.
launch-game-after-error = Vill du starta spelet ändå?
game-did-not-launch = Det gick inte att starta spelet.
backup-is-newer-than-current-data = Den befintliga säkerhetskopian är nyare än aktuella data.
backup-is-older-than-current-data = Den befintliga säkerhetskopian är äldre än aktuella data.
back-up-specific-game =
    .confirm = Vill du säkerhetskopiera sparade speldata för { $game }?
    .failed = Det gick inte att säkerhetskopiera sparade speldata för { $game }
restore-specific-game =
    .confirm = Vill du återställa sparade speldata för { $game }?
    .failed = Det gick inte att återställa sparade speldata för { $game }
new-version-check = Sök automatiskt efter programuppdateringar
new-version-available = En programuppdatering är tillgänglig: { $version }. Vill du visa versionsinformationen?
custom-game-will-override = Det här anpassade spelet åsidosätter en manifestpost
custom-game-will-extend = Det här anpassade spelet utökar en manifestpost
operation-will-only-include-listed-games = Endast de spel som visas i listan kommer att behandlas
automatic-backup-enabled = Säkerhetskopiera aktiverade spel automatiskt när de avslutas medan Ludusavi körs
automatic-backup-exit-delay = Fördröjning efter att spelet avslutats (sekunder)
automatic-backup-flatpak-warning = Automatisk säkerhetskopiering kan inte upptäcka spel utanför Flatpaks sandlåda.
automatic-backup-notifications = Visa skrivbordsaviseringar när automatisk säkerhetskopiering är klar
automatic-backup-poll-interval = Kontrollintervall (sekunder)
automatic-backup-completed = Automatisk säkerhetskopiering slutförd
automatic-backup-unchanged = Automatisk säkerhetskopiering hittade inga ändringar
automatic-backup-failed = Automatisk säkerhetskopiering misslyckades
# {$time} is a clock time, such as 14:30.
backup-at-time = Säkerhetskopia från { $time }
close-to-tray = Fortsätt köra i systemfältet när fönstret stängs
