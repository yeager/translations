browse-try-again = Försök igen
browse-no-extensions = Det finns inga tillägg ännu.
browse-extensions = Tillägg ger skrivbordet fler funktioner, från bakgrundsbilden till snabbinställningarna och aktivitetsfältet.

discover-offline = Det går inte att nå schelf.store just nu. Dina appar finns kvar.
discover-try-again = Försök igen
discover-empty = Det finns inga appar här ännu. Titta in igen senare.

installed-show = Visa
installed-apps = Appar
installed-packages = Paket
installed-extensions = Tillägg
installed-kind = Typ av app
installed-kind-any = Alla typer
installed-kind-store = Från schelf.store
installed-kind-folder = Från en mapp
installed-sources = Programkällor
installed-empty = Inga appar här ännu.
installed-empty-packages = Verktyg och paket som du installerar från Fedora, dina programkällor och schelf.store visas här.
installed-count-apps = { $count ->
    [one] { $count } app
   *[other] { $count } appar
}
installed-count-packages = { $count ->
    [one] { $count } paket
   *[other] { $count } paket
}
installed-count-extensions = { $count ->
    [one] { $count } tillägg
   *[other] { $count } tillägg
}
installed-count-apps-size = { $count ->
    [one] { $count } app · { $size }
   *[other] { $count } appar · { $size }
}
installed-count-packages-size = { $count ->
    [one] { $count } paket · { $size }
   *[other] { $count } paket · { $size }
}
installed-count-extensions-size = { $count ->
    [one] { $count } tillägg · { $size }
   *[other] { $count } tillägg · { $size }
}
installed-runs = Kör { $services }
installed-open = Öppna
installed-more = Fler alternativ för { $name }
installed-details = Detaljer
installed-remove = Ta bort

search-on-computer = På den här datorn
search-extensions = Tillägg
search-apps = Appar
search-apps-failed = Det går inte att söka efter appar just nu. { $error }
search-nothing = Ingenting matchar ”{ $query }”.
search-packages = Paket
search-packages-description = Från Fedora och dina programkällor, för alla på datorn.
search-packages-failed = Det går inte att söka efter paket just nu. { $error }
search-installed = Installerade
search-install = Installera

sources-intro = Programvara från företag som Docker eller 1Password blir en del av systemet och uppdateras tillsammans med { -luft }.
sources-add-title = Lägg till en källa
sources-add-description = Skriv 1password, docker, google-chrome eller vscode, eller klistra in adressen från utvecklaren.
sources-source = Källa
sources-checking = Kontrollerar
sources-add = Lägg till
sources-other = Andra slags adresser
sources-other-description = För källor som anger en filadress eller ett projektnamn.
sources-show = Visa
sources-already-added = { $name } är redan en programkälla.
sources-added = Tillagd
sources-installed-from = Installerat från källan: { $packages }
sources-remove = Ta bort
sources-remove-title = Ta bort { $name }?
sources-remove-nothing = Ingenting installerat kommer från den här källan.
sources-remove-packages = { $count ->
    [one] Detta tar också bort { $packages } från systemet, inklusive allt som paketet lade till.
   *[other] Detta tar också bort { $packages } från systemet, inklusive allt som paketen lade till.
}
sources-cancel = Avbryt
sources-repo-file = En .repo-fil
sources-repo-file-description = Dess fullständiga https-adress från utvecklarens installationsanvisningar.
sources-copr = Ett COPR-projekt
sources-copr-description = Gemenskapsbyggen för Fedora, angivna som copr:owner/project.
sources-done = Klar

updates-checking = Söker efter uppdateringar
updates-title = Uppdateringar
updates-none-found = Inga uppdateringar hittades
updates-up-to-date = Dina appar är uppdaterade
updates-available = { $count ->
    [one] { $count } uppdatering tillgänglig
   *[other] { $count } uppdateringar tillgängliga
}
updates-batch = { $count ->
    [one] { $count } app
   *[other] { $count } appar
}
updates-looking = Kontrollerar schelf.store, Flathub, dina AppImages och dina verktyg
updates-checked = Kontrollerade { $when }
updates-checked-size = { $size } att hämta · Kontrollerade { $when }
updates-check-now = Kontrollera nu
updates-update-all = Uppdatera alla
updates-apps = Appar
updates-system = Systempaket
updates-platforms = Plattformar för appar
updates-platforms-description = Delade komponenter som appar byggs på
updates-moves-inside = Godkänd för körning inuti { -luft }
updates-moves-out = Inte längre godkänd för körning inuti { -luft }
updates-widens = Begär mer åtkomst
updates-review = Granska
updates-update = Uppdatera
updates-with-restart = Redo för omstart
updates-sabine-waiting = Sabine { $version } väntar
updates-sabine-waiting-for = Uppdatera eller ta bort { $apps } för att få den
updates-sabine-stranded = Väntar på uppdateringar som fungerar med den här versionen av Sabine
updates-sabine-stranded-for = { $apps } kan inte öppnas förrän dess
app-places-choose-folder = Välj en mapp
