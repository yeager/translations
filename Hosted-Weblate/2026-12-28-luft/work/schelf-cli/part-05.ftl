cli-places-unnamed-drive = disken på { $size }
cli-places-can-change = kan läsa och ändra den
cli-places-can-read = kan läsa den
cli-places-only-sandbox = { $name } har bara tillgång till sin sandlåda.
cli-places-drives-to-give = Diskar du kan ge åtkomst till:
cli-places-nothing-called = Det finns ingen disk eller mapp som heter { $name }.
cli-places-unplugged = { $drive } är inte ansluten. Anslut den för att ge { $name } åtkomst till den.
cli-places-given = { $name } kan använda { $place } nästa gång appen öppnas.
cli-places-given-read-only = { $name } kan läsa { $place } nästa gång appen öppnas.
cli-places-taken = { $name } kan inte längre använda { $place } från nästa gång appen öppnas.
cli-places-one-at-a-time = Ange en disk eller mapp i taget.

cli-repo-signed-with = Paketen är signerade med:
cli-repo-warning = Paketen blir en del av systemet med fullständig åtkomst till datorn och uppdateras med { -luft }. Lägg bara till källor du litar på.
cli-repo-confirm = Lägg till { $name }?
cli-repo-fetching = Hämtar { $source }
cli-repo-already = { $name } är redan en programkälla.
cli-repo-added = { $name } har lagts till. Installera dess paket med { $command }.
cli-repo-nothing-called = Det finns ingen programkälla som heter { $name }.
cli-repo-remove-confirm = Om du tar bort { $name } tas även { $packages } bort från systemet. Fortsätta?
cli-repo-none = Inga programkällor har lagts till. Lägg till en med { $command }.

cli-row-waiting = { $verb ->
        [add] Väntar på att lägga till { $name }
        [remove] Väntar på att ta bort { $name }
        [update] Väntar på att uppdatera { $name }
       *[install] Väntar på att installera { $name }
    }
cli-row-queued = { $verb ->
        [add] Väntar på att { -schelf } lägger till { $name }
        [remove] Väntar på att { -schelf } tar bort { $name }
        [update] Väntar på att { -schelf } uppdaterar { $name }
       *[install] Väntar på att { -schelf } installerar { $name }
    }
cli-row-waiting-for-other = { $verb ->
        [add] Väntar med att lägga till { $name } tills en annan programändring är klar
        [remove] Väntar med att ta bort { $name } tills en annan programändring är klar
        [update] Väntar med att uppdatera { $name } tills en annan programändring är klar
       *[install] Väntar med att installera { $name } tills en annan programändring är klar
    }
cli-row-preparing = Förbereder { $name }
cli-row-downloading = Hämtar { $name }
cli-row-downloading-size = Hämtar { $name }, { $size }
cli-row-working = { $verb ->
        [add] Lägger till { $name }
        [remove] Tar bort { $name }
        [update] Uppdaterar { $name }
       *[install] Installerar { $name }
    }
cli-row-removing = Tar bort { $name }
cli-row-finishing = Slutför { $name }
cli-row-speed = { $speed }/s
cli-row-percent = { $percent }%
cli-row-done = { $verb ->
        [add] <done>La till</done> <b>{ $name }</b>
        [remove] <done>Tog bort</done> <b>{ $name }</b>
        [update] <done>Uppdaterade</done> <b>{ $name }</b>
       *[install] <done>Installerade</done> <b>{ $name }</b>
    }
cli-row-done-from = { $verb ->
        [add] <done>La till</done> <b>{ $name }</b> från { $source }
        [remove] <done>Tog bort</done> <b>{ $name }</b> från { $source }
        [update] <done>Uppdaterade</done> <b>{ $name }</b> från { $source }
       *[install] <done>Installerade</done> <b>{ $name }</b> från { $source }
    }
cli-row-failed = { $verb ->
        [add] <failed>Kunde inte lägga till</failed> <b>{ $name }</b>: { $error }
        [remove] <failed>Kunde inte ta bort</failed> <b>{ $name }</b>: { $error }
        [update] <failed>Kunde inte uppdatera</failed> <b>{ $name }</b>: { $error }
       *[install] <failed>Kunde inte installera</failed> <b>{ $name }</b>: { $error }
    }
cli-row-stopped = { $verb ->
        [add] Slutade lägga till { $name }.
        [remove] Slutade ta bort { $name }.
        [update] Slutade uppdatera { $name }.
       *[install] Slutade installera { $name }.
    }
cli-board-more = { $count ->
        [one] Och ytterligare { $count }
       *[other] Och ytterligare { $count }
    }
cli-board-starting = { $verb ->
        [add] Lägger till { $names }
        [remove] Tar bort { $names }
        [update] Uppdaterar { $names }
       *[install] Installerar { $names }
    }
cli-perform-in-app = { -schelf } är öppet och utför och visar därför åtgärden där.
cli-perform-app-closed = { -schelf } stängdes innan åtgärden slutfördes.

cli-summary-all = { $verb ->
        [add] <done>La till</done> alla { $count }.
        [remove] <done>Tog bort</done> alla { $count }.
        [update] <done>Uppdaterade</done> alla { $count }.
       *[install] <done>Installerade</done> alla { $count }.
    }
cli-summary-done = { $verb ->
        [add] La till { $names }.
        [remove] Tog bort { $names }.
        [update] Uppdaterade { $names }.
       *[install] Installerade { $names }.
    }
cli-summary-failed = { $verb ->
        [add] <failed>Kunde inte lägga till</failed> { $names }.
        [remove] <failed>Kunde inte ta bort</failed> { $names }.
        [update] <failed>Kunde inte uppdatera</failed> { $names }.
       *[install] <failed>Kunde inte installera</failed> { $names }.
    }
cli-summary-stopped = { $verb ->
        [add] Stoppade innan { $names } lades till.
        [remove] Stoppade innan { $names } togs bort.
        [update] Stoppade innan { $names } uppdaterades.
       *[install] Stoppade innan { $names } installerades.
    }

cli-size-bytes = { $count ->
        [one] { $count } byte
       *[other] { $count } byte
    }
cli-size-kb = { $amount } kB
cli-size-mb = { $amount } MB
cli-size-gb = { $amount } GB
cli-size-tb = { $amount } TB

cli-manager-not-dnf = Luft bygger på Fedora och använder därför dnf i stället för { $manager }.
cli-manager-read-only = Systemet är skrivskyddat, så programvara hämtas via Schelf i stället:
cli-manager-schelf = { $command } installerar appar från Flathub och verktyg från Fedora,
cli-manager-dnf = { $command } lägger till valfritt paket från Fedora i systemet, till exempel Tailscale.
cli-manager-updates = Luft uppdateras automatiskt. Uppdateringar finns i Inställningar under Uppdateringar.
cli-manager-updates-schelf = Appar, AppImages och systempaket uppdateras med { $command }.
cli-manager-install = Luft installerar detta med Schelf. Installera { $names }?
cli-manager-remove = Luft tar bort detta med Schelf. Ta bort { $names }?
cli-manager-search = Luft söker efter programvara med Schelf. Söka efter { $names }?
cli-manager-sources = Luft lägger till programkällor för systempaket med Schelf.
