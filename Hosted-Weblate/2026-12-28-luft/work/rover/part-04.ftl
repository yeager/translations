rover-vcs-files = Filer
rover-vcs-syncing = Synkroniserar
rover-vcs-committing = Registrerar ändringar
rover-vcs-committed = Ändringar incheckade
rover-vcs-synced = Synkroniserat
rover-vcs-attention = Versionshanteringen behöver åtgärdas
rover-vcs-status-conflicted = I konflikt
rover-vcs-status-deleted = Raderad
rover-vcs-status-added = Tillagd
rover-vcs-status-untracked = Ospårad
rover-vcs-status-renamed = Omdöpt
rover-vcs-status-modified = Ändrad
rover-vcs-status-ignored = Ignorerad
rover-vcs-trust-title = Visa Git-status för ”{ $folder }”?
rover-vcs-trust-description = Git följer den här mappens egna inställningar, som kan köra program. Gör det bara för mappar från någon du litar på.
rover-vcs-trust-confirm = Visa status
rover-view-files = Filer
rover-view-folder-columns = Mappkolumner
rover-name-field-folder = Mappnamn
rover-default-folder-name = Ny mapp
rover-default-file-name = Ny fil
rover-list-items = { $count ->
    [one] { $count } objekt
   *[other] { $count } objekt
}
rover-list-reset-columns = Återställ kolumner
rover-list-resize = Ändra storlek på { $column }
rover-list-location = Plats
rover-list-deleted = Raderad
rover-cloud-unreachable = Anslut till internet för att öppna filer som inte finns på den här enheten
rover-details-contains = Innehåller
rover-details-duration = Längd
rover-details-dimensions = { $width } × { $height }
rover-vcs-status-unchanged = Oförändrad
rover-details-git-branch = { $state } på { $branch }
rover-group-folder = Mappar
rover-group-document = Dokument
rover-group-image = Bilder
rover-group-video = Videor
rover-group-audio = Ljud
rover-group-code = Text och kod
rover-group-archive = Arkiv
rover-group-package = Appar och paket
rover-group-file = Övrigt
rover-group-today = I dag
rover-group-yesterday = I går
rover-group-week = Föregående 7 dagar
rover-group-month = Föregående 30 dagar
rover-group-no-date = Inget datum
rover-kind-folder = Mapp
rover-kind-txt = Oformaterad text
rover-kind-pdf = PDF-dokument
rover-kind-rs = Rust-källkod
rover-kind-py = Python-skript
rover-kind-sh = Skalskript
rover-kind-html = Webbsida
rover-kind-css = Stilmall
rover-kind-svelte = Svelte-komponent
rover-kind-svg = SVG-bild
rover-kind-extension = { $kind ->
    [image] { $extension }-bild
    [video] { $extension }-video
    [audio] { $extension }-ljud
    [archive] { $extension }-arkiv
    [document] { $extension }-dokument
    [package] { $extension }-paket
   *[file] { $extension }-fil
}
rover-kind-google = { $kind ->
    [document] Google Docs
    [spreadsheet] Google Sheets
    [presentation] Google Slides
    [drawing] Google Drawings
    [form] Google Forms
   *[other] Google-dokument
}
rover-kind = { $kind ->
    [image] Bild
    [video] Video
    [audio] Ljud
    [archive] Arkiv
    [document] Dokument
    [package] Paket
   *[file] Fil
}
rover-protocol-sftp = SFTP
rover-protocol-smb = Fildelning i Windows (SMB)
rover-protocol-ftp = FTP
rover-protocol-ftps = FTP med kryptering
rover-protocol-dav = WebDAV
rover-protocol-davs = WebDAV med kryptering
rover-protocol-nfs = NFS
rover-protocol-afp = Fildelning i Apple
rover-protocol-mtp = Telefon eller kamera
rover-protocol-gphoto2 = Kamera
rover-protocol-afc = iPhone eller iPad
rover-address-name = { $folder } på { $host }
rover-connect-invalid-address = Det ser inte ut som en serveradress
