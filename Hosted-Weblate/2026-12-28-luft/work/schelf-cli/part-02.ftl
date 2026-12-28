cli-usage-unknown-command = Det finns inget kommando som heter { $command }.
cli-usage-see-help = Kör { $program } --help för att se vad det kan göra.
cli-usage-no-command = Inget kommando angivet.
cli-usage-unknown-option = { $command } känner inte igen { $option }.
cli-usage-one-source = Välj en källa i taget.
cli-usage-needs-name = { $command } behöver ett namn.
cli-usage-take-needs-place = take behöver en app och den disk eller mapp som åtkomsten ska tas tillbaka från.
cli-usage-list-takes-no-names = list tar inga namn.
cli-usage-no-sudo = { -schelf } arbetar i ditt eget konto, så kör det utan sudo.
cli-open-failed = Det gick inte att öppna { -schelf }: { $error }

cli-needs-luft-system = Systempaket kräver { -luft }, som den här datorn inte kör.
cli-needs-luft-sources = Programkällor för systempaket kräver { -luft }, som den här datorn inte kör.
cli-needs-luft-full-access = Fullständig åtkomst för Flatpak-appar och AppImages kräver { -luft }, som den här datorn inte kör.
cli-needs-luft-places = Åtkomst till diskar och mappar för Flatpak-appar och AppImages kräver { -luft }, som den här datorn inte kör.
cli-catalog-needs-flatpak = Appar från Flathub kräver Flatpak, som inte är installerat här.
cli-appimage-no-catalog = AppImages har ingen katalog att söka i. Installera från filen, till exempel ./App.AppImage.

cli-confirm-needs-yes = { $question } Lägg till --yes för att fortsätta utan att få frågan.
cli-prompt-yes-or-no = Svara y eller n.
cli-prompt-which = Vilken? [1-{ $count }]
cli-prompt-number = Svara med ett tal från 1 till { $count }.
cli-pick-several = { $name } finns på flera ställen:

cli-list-separator = {", "}
cli-list-and = { $rest } och { $last }
cli-list-or = { $rest } eller { $last }

cli-origin-deb = en .deb-fil
cli-origin-system = Systempaket
cli-origin-folder = en mapp
cli-catalog-system = dina programkällor
cli-heading-appimages = AppImages
cli-heading-debs = Appar från .deb-filer
cli-heading-folders = Appar från mappar
cli-heading-system = Systempaket
cli-heading-store = { -schelf }
cli-candidate = { $name }, { $kind ->
        [desktop] en skrivbordsapp
        [command] ett kommandoradsverktyg
        [system] ett systempaket
       *[extension] ett tillägg till { -luft }
    } från { $source }
cli-candidate-with-id = { $name } ({ $id }), { $kind ->
        [desktop] en skrivbordsapp
        [command] ett kommandoradsverktyg
        [system] ett systempaket
       *[extension] ett tillägg till { -luft }
    } från { $source }
cli-installed-system = { $name }, ett systempaket
cli-installed-from = { $name }, från { $source }
cli-installed-from-with-id = { $name } ({ $id }), från { $source }
cli-tool-by = Av { $publisher }

cli-looking-for = Söker efter { $name }
cli-not-installed = { $name } är inte installerad.

cli-install-nothing-called = Det finns inget som heter { $name } på { $places }.
cli-install-close-matches = Liknande träffar:
cli-install-name-by-id = Ange önskat alternativ med dess ID eller adress, till exempel { $example }.
cli-install-pick-source = Välj en källa med --store eller --flathub, eller installera paketet från Fedora med dnf install.
cli-install-already = { $name } är redan installerad.
cli-install-already-from = { $name } är redan installerad från { $source }.
cli-install-own-source = { $name } får uppdateringar från en egen programkälla:
cli-install-look-failed = Det gick inte att söka efter { $name }. { $error }
cli-install-comes-with-luft = { $name } medföljer { -luft }.
cli-install-run-as = Kör det som { $command }.
cli-install-commands = Dess kommandon är { $commands }.
cli-install-commands-and-more = Dess kommandon är { $commands } och ytterligare { $count }.
cli-install-open-or-run = Öppna det från Start eller kör { $command }.
cli-install-open = Öppna det från Start.
cli-install-system-file-updates = Det ingår nu i systemet och uppdateras med { -luft }.
cli-install-system-file = Det ingår nu i systemet. Det får inga egna uppdateringar, så ta bort det och installera en nyare fil när en sådan blir tillgänglig.
cli-install-confirm = Installera { $names }?

cli-file-missing = Det finns ingen fil på { $path }.
cli-file-needs-flatpak = Flatpak-filer kräver Flatpak, som inte är installerat här.
cli-file-needs-luft = Paketfiler installeras via { -luft }, som den här datorn inte kör. Använd datorns egen pakethanterare för dem.
cli-file-deb-on-flathub = { $name } finns också på Flathub, där appen körs i en sandlåda och håller sig uppdaterad. { $command } installerar den versionen i stället.
cli-file-appimage-unsandboxed = { $name } begär att få köras utanför sin sandlåda: { $reason } Appen installeras i sin sandlåda och schelf trust ger den fullständig åtkomst om du litar på den.
cli-file-source-unusable = Den innehåller en programkälla som { -luft } inte kan använda och installeras därför separat utan uppdateringar. { $error }
cli-file-program = { $name } är ett fristående program, så inget behöver installeras. Kör det där det finns.
cli-file-program-elsewhere = { $name } är byggt för en annan typ av processor och kan därför inte köras här.
cli-file-program-blocked = Din organisation tillåter bara att den här datorns egna program körs.

cli-tool-verified = { $name } publiceras av { $publisher }, en verifierad utgivare. Verktyget körs med alla dina behörigheter.
cli-tool-unverified = { $name } publiceras av { $publisher }, en utgivare som schelf.store inte har verifierat. Verktyget körs med alla dina behörigheter, så installera det bara om du litar på utgivaren.

cli-store-extension-inside-luft = schelf.store har godkänt att { $name } körs inuti { -luft }. Tillägget kan:
cli-store-extension-sandboxed = { $name } körs i en sandlåda. Det kan:
cli-store-no-sandbox = Den här datorn saknar sandlåda för appar från schelf.store, så { $name } körs med alla dina behörigheter.
cli-store-can-use = { $name } kan använda:
cli-store-unsandboxed = { $name } körs utanför en sandlåda med alla dina behörigheter.
cli-store-unsandboxed-because = { $name } körs utanför en sandlåda med alla dina behörigheter. Appen anger följande: { $reason }
cli-store-asks-unsandboxed = { $name } begär att få köras utanför en sandlåda med alla dina behörigheter.
cli-store-asks-unsandboxed-because = { $name } begär att få köras utanför en sandlåda med alla dina behörigheter. Appen anger följande: { $reason }
cli-store-installs-sandboxed = Appen installeras i sin sandlåda. schelf trust ger den fullständig åtkomst om du litar på den.
cli-store-confirm-full-access = Ge appen fullständig åtkomst?
cli-store-no-channel-version = { $name } har ingen version i kanalen { $channel } för den här datorn.

cli-access-internet = Internet
cli-access-folder-home = din hemkatalog
cli-access-folder-desktop = Skrivbord
cli-access-folder-documents = Dokument
cli-access-folder-downloads = Hämtningar
cli-access-folder-music = Musik
cli-access-folder-pictures = Bilder
cli-access-folder-videos = Videor
cli-access-files = Dina filer i { $folders }
cli-access-files-read-only = Dina filer i { $folders }, för läsning men inte ändring
cli-access-usb = USB-enheter
cli-access-serial = Enheter på en seriell port
cli-access-devices = Alla enheter du ansluter
cli-access-other-apps = Andra appar: { $apps }
cli-access-nothing = Ingenting utöver de egna filerna
cli-access-connect = Ansluta till { $hosts }
cli-access-listen = { $count ->
        [one] Ta emot anslutningar från enheter i ditt nätverk på port { $ports }
       *[other] Ta emot anslutningar från enheter i ditt nätverk på portarna { $ports }
    }
cli-access-helper = Kör ett eget program
cli-access-basics = Ingenting utöver grundläggande åtkomst
