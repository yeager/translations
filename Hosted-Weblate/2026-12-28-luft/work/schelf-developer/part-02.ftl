developer-overview-latest = Senaste utgåva
developer-overview-latest-on = { $version } på { $channel }
developer-overview-published = Publicerad { $date }
developer-overview-each-channel = På varje kanal
developer-overview-channel-live = { $version } · { $rollout }
developer-overview-channel-ended = Avslutad, användarna flyttades till { $channel }
developer-overview-channel-empty = Ingen har fått något ännu
developer-overview-project = Projekt
developer-overview-installs-week = Installationer den här veckan
developer-overview-page = Sida
developer-overview-open = Öppna
developer-overview-visibility = Synlighet
developer-overview-listed = Listad
developer-overview-unlisted = Olistad
developer-overview-source = Källa
developer-overview-visit = Besök
developer-overview-publishes-from = Publicerar från
developer-overview-workflow = { $repository }, { $workflow }
developer-overview-workflow-environment = { $repository }, { $workflow }, { $environment }
developer-overview-licence = Licens
developer-overview-privacy = Integritet
developer-overview-privacy-facts = { $telemetry ->
    [opt-in] Användningsdata om användarna aktiverar det
    [opt-out] Användningsdata om användarna inte avaktiverar det
   *[none] Inga användningsdata
}, { $ads ->
    [yes] visar annonser
   *[no] inga annonser
}, { $ai ->
    [on-device] AI på datorn
    [online] AI-funktioner online
   *[none] inga AI-funktioner
}

developer-releases-every-channel = Alla kanaler
developer-releases-channel = Kanal
developer-releases-facts = { $promoted ->
    [yes] { $channel } · { $date } · befordrad
   *[no] { $channel } · { $date }
}
developer-releases-empty = Utgåvor visas här när publiceringsflödet skickar en.

developer-stats-days = { $count ->
    [one] { $count } dag
   *[other] { $count } dagar
}
developer-stats-period = Period
developer-stats-measure = Mått
developer-stats-downloads = Hämtningar
developer-stats-installs = Installationer
developer-stats-updates = Uppdateringar
developer-stats-busiest = På den mest aktiva dagen
developer-stats-by-version = Efter version
developer-stats-by-system = Efter system
developer-stats-by-source = Efter källa
developer-source-app = Schelf
developer-source-cli = Kommandorad
developer-source-sabine = Appen själv
developer-source-other = Annorstädes
developer-stats-chart = { $downloads ->
    [yes] Hämtningar och uppdateringar per dag
   *[no] Installationer och uppdateringar per dag
}
developer-stats-chart-day = { $downloads ->
    [yes] { $date }: { $installs ->
        [one] { $installs } hämtning
       *[other] { $installs } hämtningar
    }, { $updates ->
        [one] { $updates } uppdatering
       *[other] { $updates } uppdateringar
    }
   *[no] { $date }: { $installs ->
        [one] { $installs } installation
       *[other] { $installs } installationer
    }, { $updates ->
        [one] { $updates } uppdatering
       *[other] { $updates } uppdateringar
    }
}

developer-channels-facts = { $gradual ->
    [yes] Når användarna stegvis
   *[no] Når alla på en gång
}{ $keep ->
    [0] {""}
   *[other] , behåller de senaste { $keep }
}{ $ended ->
    [yes] , avslutades till { $endedInto }
   *[no] {""}
}
developer-channels-people = Personer
developer-channels-where = Kanaler anges under [channels] i schelf.toml.

developer-people-invited-by = Inbjuden av { $by }, { $date }
developer-people-remove = Ta bort
developer-people-nobody = Ingen ännu
developer-people-tokens = Hämtningstoken
developer-people-last-used = Senast använd { $date }
developer-people-not-used = Inte använd ännu
developer-people-revoke = Återkalla
developer-people-revoke-title = Återkalla { $name }?
developer-people-revoke-description = Allt som använder den slutar få den här kanalen.
developer-people-revoked = { $name } fungerar inte längre
developer-people-remove-title = Ta bort { $name }?
developer-people-remove-description = Personen behåller det som installerats och återgår till offentliga utgåvor.
developer-people-removed = { $name } kan inte längre hämta den
developer-people-invite-title = Bjud in till { $channel }
developer-people-invite-description = schelf.store skickar ett mejl till personen efter att du godkänt det i webbläsaren.
developer-people-email = E-postadress
developer-people-email-placeholder = name@example.com
developer-people-invite-approval = Bjud in { $email }

developer-files-parts = Delar
developer-files-part = { $files } · { $systems }
developer-files-installs = Installerar { $tool }
developer-files-systems = System
developer-files-links = Hämtningslänkar
developer-files-newest = Nyaste utgåva
developer-files-json = Som JSON
developer-files-feed = Uppdateringsflöde
developer-files-feed-part = Uppdateringsflöde för { $part }

developer-tools-short-resolves = Installeras även med sitt kortnamn
developer-tools-short-paused = Kortnamnet fungerar igen när utgivaren har verifierats
developer-tools-short-free = Kortnamnet är ledigt
developer-tools-short-taken = Kortnamnet tillhör en annan utgivare
developer-tools-short-reserved = Kortnamnet är reserverat för systemet
developer-tools-facts = { $address } · { $short }
developer-tools-copy-install = Kopiera installationskommandot
developer-tools-copy-schelf = Kopiera schelf-kommandot
developer-tools-part = { $project }, delen { $part }
developer-tools-empty = En del med tool = "name" i sin schelf.toml blir ett kommandoradsverktyg.
