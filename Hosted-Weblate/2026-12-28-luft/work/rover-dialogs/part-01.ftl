rover-closing-title = Rover arbetar fortfarande
rover-closing-description = Filer kopieras, flyttas eller raderas fortfarande. Om du stänger nu avbryts arbetet.
rover-closing-close = Stäng ändå
rover-closing-keep = Håll öppet
rover-compress-title-one = Komprimera ”{ $name }”
rover-compress-title = { $count ->
    [one] Komprimera { $count } objekt
   *[other] Komprimera { $count } objekt
}
rover-compress-name = Arkivnamn
rover-compress-format = Format
rover-compress-zip-hint = Öppnas på alla datorer.
rover-compress-tar-hint = Mindre och snabbare, för Linux och andra Unix-system.
rover-compress-confirm = Komprimera
rover-conflict-title = { $kind ->
    [folder] En mapp med namnet ”{ $name }” finns redan här
   *[other] Ett objekt med namnet ”{ $name }” finns redan här
}
rover-conflict-merge-description = Om du slår ihop behålls båda och du får en ny fråga om filer med samma namn.
rover-conflict-replace-description = Om du ersätter flyttas det befintliga objektet till papperskorgen.
rover-conflict-existing = Finns redan här
rover-conflict-moving = Flyttas
rover-conflict-copying = Kopieras
rover-conflict-in = I { $folder }
rover-conflict-size = Storlek
rover-conflict-modified = Ändrad
rover-conflict-modified-unknown = Okänt
rover-conflict-apply-to-all = Gör så vid alla konflikter
rover-conflict-stop = Stoppa
rover-conflict-skip = Hoppa över
rover-conflict-keep-both = Behåll båda
rover-conflict-merge = Slå ihop
rover-conflict-replace = Ersätt
rover-look-title-one = Ikon för ”{ $name }”
rover-look-title = { $count ->
    [one] Ikon för { $count } mapp
   *[other] Ikon för { $count } mappar
}
rover-look-color = Färg
rover-look-color-default = Standard
rover-look-icon = Ikon
rover-look-reset = Återställ
rover-look-save = Spara
rover-ask-title = Logga in
rover-ask-as = Logga in som
rover-ask-as-user = Registrerad användare
rover-ask-as-guest = Gäst
rover-ask-username = Användarnamn
rover-ask-domain = Domän
rover-ask-password = Lösenord
rover-ask-remember = Kom ihåg lösenordet
rover-connect-title = Anslut till server
rover-connect-address = Serveradress
rover-connect-address-example = sftp://example.com eller smb://server/share
rover-connect-protocol = Ansluter med { $protocol }
rover-connect-protocols = SFTP, Windows-delningar (SMB), FTP, WebDAV eller NFS
rover-connect-keep = Behåll i sidofältet
rover-connect-recent = Senaste
rover-connect-nearby = På det här nätverket
rover-connect-looking = Söker efter servrar
rover-connect-forget = Glöm { $address }
rover-connect = Anslut
rover-delete-forever-title = { $count ->
    [1] Vill du radera objektet permanent?
   *[other] Vill du radera { $count } objekt permanent?
}
rover-delete-forever-description = Det går inte att ångra.
rover-delete-forever-confirm = Radera
rover-empty-trash-title = Vill du tömma papperskorgen?
rover-empty-trash-description = Allt i den raderas permanent.
rover-properties-items = { $count ->
    [one] { $count } objekt
   *[other] { $count } objekt
}
rover-properties-kind = Typ
rover-properties-kind-drive = Disk
rover-properties-kind-folders = { $folders ->
    [one] { $folders } mapp
   *[other] { $folders } mappar
}
rover-properties-kind-files = { $files ->
    [one] { $files } fil
   *[other] { $files } filer
}
rover-properties-kind-mixed = { $folders ->
    [one] { $folders } mapp
   *[other] { $folders } mappar
} och { $files ->
    [one] { $files } fil
   *[other] { $files } filer
}
rover-properties-size = Storlek
rover-properties-drive-size = Av { $total } används { $used }
rover-properties-file-size = { $size } ({ $bytes ->
    [one] { $bytes } byte
   *[other] { $bytes } byte
})
rover-properties-measuring = Mäter
rover-properties-contents = { $size } · { $files ->
    [one] { $files } fil
   *[other] { $files } filer
}
rover-properties-contents-folders = { $size } · { $files ->
    [one] { $files } fil
   *[other] { $files } filer
}, { $folders ->
    [one] { $folders } mapp
   *[other] { $folders } mappar
}
rover-properties-free = Ledigt
rover-properties-location = Plats
rover-properties-several-folders = Flera mappar
rover-properties-points-to = Pekar på
rover-properties-dimensions = Mått
rover-properties-pixels = { $width } × { $height } pixlar
rover-properties-created = Skapad
rover-properties-modified = Ändrad
rover-properties-opened = Öppnad
rover-properties-owner = Ägare
