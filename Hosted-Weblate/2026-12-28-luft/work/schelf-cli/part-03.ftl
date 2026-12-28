cli-remove-pick-source = Välj med --flathub eller --appimage, eller ta bort systempaketet med dnf remove.
cli-remove-confirm = Ta bort { $names }?
cli-remove-confirm-places = Ta bort { $names }? Om du installerar appen senare måste du ge åtkomst till diskar och mappar igen.
cli-remove-confirm-system = { $count ->
        [one] Ta bort { $names }? Det som paketet lade till i /etc och /var tas också bort.
       *[other] Ta bort { $names }? Det som paketen lade till i /etc och /var tas också bort.
    }

cli-list-for-everyone = för alla
cli-list-from = från { $source }
cli-list-runs = kör { $services }
cli-list-being-set-up = håller på att konfigureras
cli-list-no-appimages = Inga AppImages är installerade.
cli-list-no-system-packages = Det finns inga systempaket.
cli-list-nothing-from = Ingenting från { $source } är installerat.
cli-list-nothing = Ingenting är installerat ännu.

cli-search-searching = Söker efter { $query }
cli-search-failed = Det går inte att söka på { $source } just nu. { $error }
cli-search-nothing = Inga träffar för { $query } någonstans.
cli-search-nothing-on = Inga träffar för { $query } på { $source }.
cli-search-installed = installerad
cli-search-more = { $count ->
        [one] Ytterligare { $count } träff. Visa alla med { $command }.
       *[other] Ytterligare { $count } träffar. Visa alla med { $command }.
    }

cli-info-source = Källa
cli-info-id = ID
cli-info-version = Version
cli-info-installed = Installerad
cli-info-yes = ja
cli-info-no = nej
cli-info-download = Hämtning
cli-info-size = Storlek
cli-info-license = Licens
cli-info-developer = Utvecklare
cli-info-website = Webbplats
cli-info-commands = Kommandon
cli-info-file = Fil
cli-info-updates = Uppdateringar
cli-info-updates-automatic = automatiska
cli-info-updates-none = inga erbjuds
cli-info-channel = Kanal
cli-info-built = Byggd
cli-info-runs = Körs
cli-info-can-use = Kan använda
cli-info-address = Adress
cli-info-publisher = Utgivare
cli-info-source-code = Källkod
cli-info-runs-with = Körs med
cli-info-source-flathub = Flathub, { $kind ->
        [desktop] skrivbordsapp
        [command] kommandoradsverktyg
        [system] systempaket
       *[extension] tillägg till { -luft }
    }
cli-info-source-fedora = Fedora, { $kind ->
        [desktop] en skrivbordsapp
        [command] ett kommandoradsverktyg
        [system] ett systempaket
       *[extension] ett tillägg till { -luft }
    } i systemet för alla
cli-info-source-store = schelf.store, { $kind ->
        [desktop] skrivbordsapp
        [command] kommandoradsverktyg
        [system] systempaket
       *[extension] tillägg till { -luft }
    }
cli-info-source-system = Systempaket, från { $source }
cli-info-gone = Det är inte längre tillgängligt.
cli-info-gone-from-store = Det finns inte längre på schelf.store.
cli-info-access-everything = Allt du kan göra, utanför en sandlåda
cli-info-runs-after-review = Inte ännu. Det behöver kunna { $needs } och får köras inuti { -luft } först när schelf.store har godkänt det
cli-info-runs-inside-luft = Inuti { -luft }, godkänt av schelf.store
cli-info-runs-sandboxed = I en sandlåda
cli-info-built-from = med GitHub Actions, från { $repository } vid { $commit }
cli-info-built-on-actions = med GitHub Actions
cli-info-built-by-developer = uppladdad av utvecklaren
cli-info-publisher-verified = { $publisher }, verifierad
cli-info-publisher-unverified = { $publisher }, inte verifierad av schelf.store
cli-info-runs-with-everything = Allt du kan göra
cli-info-look-failed = Det gick inte att söka i { $source }. { $error }
cli-info-nothing-called = Det finns inget som heter { $name }.
cli-info-details-failed = Det gick inte att hämta detaljer om { $name }. { $error }
