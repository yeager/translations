cli-update-checking = Söker efter uppdateringar
cli-update-up-to-date = { $name } är uppdaterad.
cli-update-all-up-to-date = Allt är uppdaterat.
cli-update-heading = { $count ->
        [one] { $count } uppdatering
       *[other] { $count } uppdateringar
    }
cli-update-heading-with-runtimes = { $count ->
        [one] { $count } uppdatering
       *[other] { $count } uppdateringar
    }, och { $runtimes ->
        [one] { $runtimes } körmiljö
       *[other] { $runtimes } körmiljöer
    } som apparna körs på
cli-update-waits-inside-luft = { $name } har godkänts för körning inuti { -luft } och väntar därför tills du granskar appen i { -schelf }.
cli-update-waits-more-access = { $name } begär mer åtkomst än du godkänt och väntar därför tills du granskar appen i { -schelf }.
cli-update-flatpaks = { $count ->
        [one] { $count } Flatpak-app
       *[other] { $count } Flatpak-appar
    }
cli-update-flatpaks-and-runtimes = { $count } Flatpak-appar och körmiljöer
cli-update-flatpaks-for-everyone = { $count ->
        [one] { $count } Flatpak-app för alla
       *[other] { $count } Flatpak-appar för alla
    }
cli-update-flatpaks-and-runtimes-for-everyone = { $count } Flatpak-appar och körmiljöer för alla
cli-update-system = { $count ->
        [one] { $count } systempaket
       *[other] { $count } systempaket
    }
cli-update-debs = { $count ->
        [one] { $count } app från .deb-filer
       *[other] { $count } appar från .deb-filer
    }

cli-system-comes-from = { $command } kommer från { $package }.
cli-system-already = { $name } är redan ett systempaket.
cli-system-left-out = { $name } finns på din lista men är inte installerat ännu. { $reason }
cli-system-from-fedora = Fedora till systemet
cli-system-from-fedora-and-sources = Fedora och dina programkällor till systemet
cli-system-installed-note = { $count ->
        [one] Det uppdateras automatiskt och dess tjänster startar med datorn.
       *[other] De uppdateras automatiskt och deras tjänster startar med datorn.
    }

cli-trust-not-sandboxed = { $name } körs inte i en sandlåda och har därför redan fullständig åtkomst.
cli-trust-name-by-id = Ange i stället appens ID.
cli-trust-abilities = Med fullständig åtkomst kan { $name }:
cli-trust-ability-files = läsa, ändra och radera alla dina filer
cli-trust-ability-devices = använda alla enheter, till exempel USB-enheter, kameror och spelkontroller
cli-trust-ability-clipboard = läsa det du kopierar, även i bakgrunden
cli-trust-ability-keyring = läsa lösenorden och nycklarna i din nyckelring, även andra appars
cli-trust-ability-programs = starta valfritt program som du, utanför en sandlåda
cli-trust-warning = Ge bara fullständig åtkomst till appar du litar på. Ändringen gäller nästa gång appen öppnas.
cli-trust-give-instead = Låt appen använda bara en disk eller mapp med kommandot { $command }
cli-trust-confirm = Ge { $name } fullständig åtkomst?
cli-trust-already = { $name } har redan fullständig åtkomst.
cli-trust-not-trusted = { $name } har inte fullständig åtkomst.
cli-trust-given = { $name } får fullständig åtkomst nästa gång appen öppnas.
cli-trust-taken = { $name } återgår till sin sandlåda nästa gång appen öppnas.
cli-trust-only-sandboxed = Bara Flatpak-appar och AppImages körs i en sandlåda.
