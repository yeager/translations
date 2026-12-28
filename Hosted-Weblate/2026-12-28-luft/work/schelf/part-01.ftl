-schelf = Schelf
-luft = Luft

title-back = Tillbaka
title-discover = Upptäck
title-installed = Installerade
title-updates = Uppdateringar
title-extensions = Tillägg
title-popular = Populära
title-updated = Nya och uppdaterade
title-search = Resultat för ”{ $query }”
title-sources = Programkällor
title-release = { $project } { $version }

sidebar-search = Sök efter appar
sidebar-discover = Upptäck
sidebar-installed = Installerade
sidebar-updates = Uppdateringar
sidebar-extensions = Tillägg
sidebar-account = Konto

access-title = Vad appen kan komma åt
tile-installed = Installerad
shelf-see-all = Visa alla
progress-cancel = Avbryt
consent-cancel = Avbryt
consent-install = Installera
consent-flathub-title = Installera { $name }?
consent-flathub-description = { $name } körs i en sandlåda men begär mer åtkomst än de flesta appar behöver. Appen kan använda:

category-office = Produktivitet
category-graphics = Grafik och foton
category-audiovideo = Ljud och video
category-game = Spel
category-development = Utvecklingsverktyg
category-education = Utbildning
category-science = Vetenskap
category-network = Internet
category-utility = Verktyg
category-system = System

screenshots-numbered = Skärmbild { $number }
screenshots-one = Skärmbild
screenshots-close = Stäng
screenshots-previous = Föregående skärmbild
screenshots-next = Nästa skärmbild

operation-installing = Installerar
    .named = Installerar { $name }
operation-removing = Tar bort
    .named = Tar bort { $name }
operation-updating = Uppdaterar
    .named = Uppdaterar { $name }
operation-waiting-install = Väntar på installation
    .named = Väntar på att installera { $name }
operation-waiting-remove = Väntar på borttagning
    .named = Väntar på att ta bort { $name }
operation-waiting-update = Väntar på uppdatering
    .named = Väntar på att uppdatera { $name }
operation-preparing = Förbereder
    .named = Förbereder { $name }
operation-downloading = Hämtar
    .named = Hämtar { $name }
operation-transferred = { $done } av { $total }
operation-more-waiting = { $count ->
    [one] Ytterligare { $count } väntar
   *[other] Ytterligare { $count } väntar
}

source-store = schelf.store
source-store-extension = Tillägg från schelf.store
source-file = Installerad från en fil
source-folder = Installerad från en mapp
source-store-tool = Kommandoradsverktyg från schelf.store
source-ubuntu = Utvecklad för Ubuntu
source-system = Del av systemet
source-system-from = Del av systemet, från { $origin }
source-flathub = Flathub

permission-files-read-only = { $count ->
    [one] Appen kan läsa den men inte ändra den.
   *[other] Appen kan läsa dem men inte ändra dem.
}
permission-files-read-write = { $count ->
    [one] Appen kan läsa och ändra den.
   *[other] Appen kan läsa och ändra dem.
}
permission-all-files = Alla filer på den här datorn
permission-home = Din hemkatalog
permission-folders = { $count ->
    [one] Mappen { $folders }
   *[other] Mapparna { $folders }
}
permission-folder-downloads = Hämtningar
permission-folder-documents = Dokument
permission-folder-pictures = Bilder
permission-folder-music = Musik
permission-folder-videos = Videor
permission-folder-desktop = Skrivbord
permission-folder-public = Allmänt
permission-folder-templates = Mallar
permission-other-folders = Andra mappar
permission-outside-sandbox = Körs utanför sin sandlåda
permission-outside-sandbox-description = Appen kan starta program eller nå tjänster med dina fullständiga behörigheter.
permission-internet = Internet
permission-internet-description = Appen kan ansluta till internet.
permission-all-devices = Alla enheter
permission-all-devices-description = Inklusive kameror, mikrofoner och USB-enheter.
permission-usb = USB-enheter
permission-usb-description = Appen kan använda USB-enheterna som är anslutna till datorn.
permission-serial = Seriella enheter
permission-serial-description = Appen kan kommunicera med kort och andra enheter via en seriell port.
permission-input = Spelkontroller
permission-input-description = Appen kan läsa av spelkontroller och andra inmatningsenheter.
permission-x11 = Äldre fönstersystem
permission-x11-description = Appen kan använda X11, där appar kan se varandras fönster och vad du skriver i dem.
permission-microphone = Mikrofon
permission-microphone-description = Appen kan spela in ljud från mikrofonen och det som datorn spelar upp.
permission-camera = Kamera
permission-camera-description = Appen kan använda datorns kameror.
permission-windows = Dina fönster
permission-windows-description = Appen kan spela in valfritt fönster och visa anteckningar över spel i helskärm.
permission-sound = Ljud
permission-pulseaudio-description = Appen kan spela upp ljud och kanske även spela in det.
permission-playback-description = Appen kan spela upp ljud.
permission-secrets = Sparade lösenord
permission-secrets-description = Appen kan använda lösenorden som är sparade på datorn.
permission-keys = Dina nycklar
permission-keys-description = Appen kan använda dina SSH- eller GPG-nycklar.
permission-printers = Skrivare
permission-printers-description = Appen kan skriva ut direkt.
permission-none = Ingen särskild åtkomst
permission-none-description = Appen körs avskild från dina filer och andra appar.
permission-session-bus = Kommunicerar med andra appar
permission-session-bus-description = { $count ->
    [one] Appen kan nå { $count } annan tjänst på ditt skrivbord.
   *[other] Appen kan nå { $count } andra tjänster på ditt skrivbord.
}
