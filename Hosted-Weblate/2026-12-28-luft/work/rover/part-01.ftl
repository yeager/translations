rover-cancel = Avbryt
rover-close = Stäng
rover-open = Öppna
rover-ok = OK
rover-dismiss = Stäng
rover-new-folder = Ny mapp
rover-new-file = Ny fil
rover-free-up-space = Frigör utrymme
rover-empty-trash = Töm papperskorgen
rover-history-undo = Ångra
rover-history-redo = Gör om
rover-cloud-mark-online = Endast online, hämtas när filen öppnas
rover-cloud-mark-local = På den här enheten
rover-cloud-mark-syncing = Synkroniserar
rover-cloud-freeing = Skickar ändringar till molnet innan utrymme frigörs
rover-cloud-freed-one = { $name } finns nu bara online
rover-cloud-freed = Utrymme frigjort
rover-cloud-link-copied = Delningslänken kopierades
rover-cloud-sign-in-again = Logga in igen i Inställningar
rover-cloud-offline = Offline
rover-cloud-offline-kept = Offline, visar det som finns på den här enheten
rover-cloud-connecting = Ansluter
rover-cloud-not-connected = Inte ansluten
rover-document-open = { $kind ->
    [document] Öppna i Docs
    [spreadsheet] Öppna i Sheets
    [presentation] Öppna i Slides
    [drawing] Öppna i Drawings
    [form] Öppna i Forms
   *[other] Öppna i webbläsaren
}
rover-document-save-as = Hämta som
rover-document-format = { $format ->
    [office] { $kind ->
        [spreadsheet] Excel (.xlsx)
        [presentation] PowerPoint (.pptx)
       *[document] Word (.docx)
    }
    [openDocument] { $kind ->
        [spreadsheet] OpenDocument (.ods)
        [presentation] OpenDocument (.odp)
       *[document] OpenDocument (.odt)
    }
    [csv] CSV, första bladet
    [png] PNG-bild
    [svg] SVG-bild
   *[pdf] PDF
}
rover-menu-copy-link = Kopiera länk
rover-document-link-copied = Länken kopierades
rover-document-trash = Flytta till papperskorgen i Drive
rover-document-saving = Hämtar { $name }
rover-document-saved = { $name } finns i Hämtningar
rover-document-trashed-one = { $name } finns i papperskorgen i Drive
rover-document-trashed = { $count ->
    [one] { $count } dokument finns i papperskorgen i Drive
   *[other] { $count } dokument finns i papperskorgen i Drive
}
rover-cloud-paused-metered = Synkroniseringen är pausad på en anslutning med datapriser
rover-cloud-paused-battery = Synkroniseringen är pausad när batterinivån är låg
rover-cloud-syncing-changes = { $count ->
    [one] Synkroniserar { $count } ändring
   *[other] Synkroniserar { $count } ändringar
}
rover-cloud-usage = { $used } av { $total } används
rover-cloud-conflict = { $file } ändrades samtidigt på den här datorn och i { $provider }. Båda versionerna behålls. Den andra heter { $copy }.
rover-cloud-conflict-server = { $file } ändrades samtidigt på den här datorn och på servern. Båda versionerna behålls. Den andra heter { $copy }.
rover-cloud-conflict-show = Visa
rover-drive-foreign = Filerna på { $drive } tillhör ett annat konto, kanske från ett tidigare system. Du kan öppna dem men inte ändra dem. Kör { $command } i Terminal för att göra dem till dina.
rover-drive-foreign-copy = Kopiera kommando
rover-details = Detaljer
rover-details-items = { $count ->
    [one] { $count } objekt
   *[other] { $count } objekt
}
rover-details-folders = { $folders ->
    [one] { $folders } mapp
   *[other] { $folders } mappar
}
rover-details-files = { $files ->
    [one] { $files } fil
   *[other] { $files } filer
}
rover-details-folders-and-files = { $folders ->
    [one] { $folders } mapp
   *[other] { $folders } mappar
}, { $files ->
    [one] { $files } fil
   *[other] { $files } filer
}
rover-details-size = Storlek
rover-details-where = Plats
rover-details-free-space = Ledigt utrymme
rover-details-free-space-value = { $free } av { $total }
rover-open-with = Öppna med
rover-open-with-default = Öppna
rover-open-with-fewer = Visa färre
rover-open-with-more = { $count ->
    [one] { $count } till
   *[other] { $count } till
}
rover-pane-label = Filbläddrare
rover-empty-go-back = Gå tillbaka
rover-empty-go-home = Gå till Hem
rover-empty-denied-title = Du kan inte öppna den här mappen
rover-empty-denied-message = Du har inte behörighet att se innehållet.
rover-empty-missing-title = Mappen finns inte längre här
rover-empty-missing-message = Den kan ha flyttats, bytt namn eller raderats.
rover-empty-failed-title = Det gick inte att öppna mappen
rover-empty-no-matches-title = Inga träffar
rover-empty-no-matches-message = Ingenting här matchar ”{ $query }”.
rover-empty-clear-search = Rensa sökning
rover-empty-recent-title = Inget öppnat nyligen
rover-empty-recent-message = Filer du öppnar visas här.
rover-empty-folder-title = Mappen är tom
rover-trash-empty = Papperskorgen är tom
rover-trash-location = Papperskorgens plats
rover-trash-items = { $count ->
    [one] { $count } objekt
   *[other] { $count } objekt
}
rover-trash-restore = Återställ
rover-quicklook-label = Förhandsvisning av { $name }
rover-quicklook-folder-subtitle = { $kind } · { $position } av { $count }
rover-quicklook-file-subtitle = { $kind } · { $size } · { $position } av { $count }
rover-preview-binary = Filen kan inte visas som text.
rover-chooser-save-as = Spara som
rover-chooser-files = { $count ->
    [one] { $count } fil
   *[other] { $count } filer
}
rover-chooser-selected = { $count ->
    [one] { $count } vald
   *[other] { $count } valda
}
rover-chooser-pick-folder = Välj en mapp
rover-chooser-pick-file = Välj en fil
rover-chooser-save = Spara
rover-chooser-select = Välj
rover-chooser-filter = Filtyp
rover-chooser-name = Namn
rover-chooser-untitled = Namnlöst
rover-chooser-file-name = Filnamn
rover-chooser-no-new-folder = Du kan inte skapa mappar här
rover-chooser-no-save = Du kan inte spara här
rover-chooser-replace-title = { $count ->
    [one] Ersätta ”{ $name }”?
   *[other] Ersätta { $count } filer?
}
rover-chooser-replace-description = { $count ->
    [one] En fil med det här namnet finns redan här.
   *[other] { $names } finns redan här.
}
rover-chooser-replace = Ersätt
rover-chooser-missing-folder = Det finns ingen mapp på { $path }
rover-menu-changes = Ändringar
rover-menu-share = Dela
rover-menu-more = Mer
rover-menu-quick-look = Snabbvisning
rover-menu-view-project-changes = Visa projektändringar
rover-menu-view-changes = Visa ändringar
