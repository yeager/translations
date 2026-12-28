rover-properties-owner-value = { $owner } · grupp { $group }
rover-properties-permissions = Behörigheter
rover-properties-owner-only = Bara { $owner } kan ändra dem.
rover-properties-opens-with = Öppnas med
rover-properties-allow-running = Tillåt körning
rover-properties-choose-app = Välj en app
rover-properties-no-app = Ingen installerad app öppnar den här filtypen
rover-properties-done = Klar
rover-permissions-owner = Ägare
rover-permissions-group = Grupp
rover-permissions-everyone = Alla
rover-permissions-read = Läsa
rover-permissions-write = Skriva
rover-permissions-open = Öppna
rover-permissions-run = Köra
rover-permissions-can = { $who ->
    [owner] { $right ->
        [read] Ägaren kan läsa
        [write] Ägaren kan skriva
        [open] Ägaren kan öppna
       *[run] Ägaren kan köra
    }
    [group] { $right ->
        [read] Gruppen kan läsa
        [write] Gruppen kan skriva
        [open] Gruppen kan öppna
       *[run] Gruppen kan köra
    }
   *[everyone] { $right ->
        [read] Alla kan läsa
        [write] Alla kan skriva
        [open] Alla kan öppna
       *[run] Alla kan köra
    }
}
rover-rename-title = { $count ->
    [one] Byt namn på { $count } objekt
   *[other] Byt namn på { $count } objekt
}
rover-rename-how = Hur namn ska ändras
rover-rename-mode-replace = Ersätt text
rover-rename-mode-number = Numrera
rover-rename-mode-case = Ändra skiftläge
rover-rename-find = Sök
rover-rename-replacement = Ersätt med
rover-rename-match-case = Matcha skiftläge
rover-rename-base = Namn
rover-rename-base-placeholder = Namn före numret
rover-rename-start = Börja vid
rover-rename-digits = Siffror
rover-rename-case = Skiftläge
rover-rename-case-lower = gemener
rover-rename-case-upper = VERSALER
rover-rename-case-title = Stor Bokstav För Varje Ord
rover-rename-case-sentence = Stor bokstav först
rover-rename-confirm = Byt namn
rover-rename-confirm-count = { $count ->
    [one] Byt namn på { $count } objekt
   *[other] Byt namn på { $count } objekt
}
rover-search-title = Sök i { $folder }
rover-search-field = Namn eller text
rover-search-start = Skriv för att söka i mappen och allt som finns i den
rover-search-searching = Söker
rover-search-so-far = { $count ->
    [one] { $count } träff hittills
   *[other] { $count } träffar hittills
}
rover-search-nothing = Inga träffar
rover-search-results = { $count ->
    [one] { $count } träff
   *[other] { $count } träffar
}
rover-search-truncated = { $count ->
    [one] Visar de första { $shown } av { $count } träffar. Begränsa sökningen för att se färre.
   *[other] Visar de första { $shown } av { $count } träffar. Begränsa sökningen för att se färre.
}
rover-search-results-label = Resultat
rover-search-kind = Typ
rover-search-kind-any = Alla typer
rover-search-kind-folder = Mappar
rover-search-kind-document = Dokument
rover-search-kind-image = Bilder
rover-search-kind-video = Videor
rover-search-kind-audio = Ljud
rover-search-kind-archive = Arkiv
rover-search-kind-code = Kod
rover-search-modified = Ändrad
rover-search-modified-any = När som helst
rover-search-modified-day = Senaste dygnet
rover-search-modified-week = Senaste veckan
rover-search-modified-month = Senaste månaden
rover-search-modified-year = Senaste året
rover-search-size = Storlek
rover-search-size-any = Alla storlekar
rover-search-size-small = Under 1 MB
rover-search-size-medium = 1 till 100 MB
rover-search-size-large = Över 100 MB
rover-search-contents = Sök inuti filer
rover-rename-problem-empty = Tomt namn
rover-rename-problem-slash = Namn får inte innehålla /
rover-rename-problem-repeated = Används mer än en gång
rover-rename-problem-taken = Finns redan i mappen
rover-compress-default-name = Arkiv
rover-look-icon-folder = Mapp
rover-look-icon-star = Stjärna
rover-look-icon-heart = Hjärta
rover-look-icon-bookmark = Bokmärke
rover-look-icon-file-text = Dokument
rover-look-icon-download = Hämtningar
rover-look-icon-image = Bilder
rover-look-icon-video = Videor
rover-look-icon-music = Musik
rover-look-icon-monitor = Skrivbord
rover-look-icon-briefcase = Arbete
rover-look-icon-graduation-cap = Skola
rover-look-icon-book-open = Läsning
rover-look-icon-code = Kod
rover-look-icon-terminal = Terminal
rover-look-icon-flask-conical = Vetenskap
rover-look-icon-lightbulb = Idéer
rover-look-icon-palette = Konst
rover-look-icon-pen-tool = Design
rover-look-icon-camera = Foton
