## Notices

# Name shown on notifications that come from the system itself
messages-system-source = System

## Crash reports

# Title when the desktop itself closed and started again
crash-reports-title-desktop = The desktop closed unexpectedly
# Title when one of Luft's apps or named services closed; $app is its name
crash-reports-title-app = { $app } closed unexpectedly
# Title when one of Luft's background services or helpers closed and it has no name of its own
crash-reports-title-part = A part of Luft closed unexpectedly
# Names of Luft's background services and helpers, put into crash-reports-title-app at the start of the sentence
crash-reports-name-post = Post
crash-reports-name-search = Search
crash-reports-name-desktop-settings = The desktop’s settings service
crash-reports-name-watchdog = The graphics watchdog
crash-reports-name-accounts = Online accounts
crash-reports-name-firewall = The firewall
crash-reports-name-handwriting = Handwriting recognition
crash-reports-name-keyring = Luft Keyring
crash-reports-name-printers = Printing
crash-reports-name-remote-login = Remote login
crash-reports-name-dictation = Dictation
crash-reports-name-thumbnails = Thumbnails
crash-reports-name-updates = Updates
crash-reports-name-usb-protection = USB protection
crash-reports-name-tandem = Tandem
crash-reports-name-encryption = Device encryption

## Health

health-gpu-reset-title = The graphics driver stopped responding
# $day is "today" when it happened today, "other" otherwise. $date is a formatted day and month, for example "3 March". $time is a formatted time of day.
health-gpu-reset-body =
    { $day ->
        [today] Your computer restarted itself today at { $time }. Settings shows what can keep it from happening again.
       *[other] Your computer restarted itself on { $date } at { $time }. Settings shows what can keep it from happening again.
    }
# Notification button that opens the System page in Settings, which lists recent problems
health-gpu-reset-details = Details
health-luft-moved-title = Luft has moved
health-luft-moved-body = It now has all the space it was given.
health-luft-move-paused-title = Luft couldn’t finish moving
health-luft-move-paused-body = It carries on the next time the computer starts.

## Memory

# Shown while the computer is about to run out of memory
memory-low-title = Luft is low on memory
# $app is the name of the app that would be closed first. $size is a formatted amount of memory, for example "6.2 GB"
memory-low-app-body = { $app } is using { $size }. Force quit it to keep everything else responsive.
# $size is a formatted amount of memory, for example "6.2 GB"
memory-low-container-body = A container is using { $size }. Force quit it to keep everything else responsive.
# Notification button that ends the app or container right away, without letting it save
memory-low-force-quit = Force quit
# Shown when one app keeps taking more memory while memory runs short. $app is its name
memory-growing-title = { $app } keeps using more memory
memory-growing-container-title = A container keeps using more memory
# "it" is the app or container named in the title. $size is a formatted amount of memory, for example "9.4 GB"
memory-growing-body = It’s using { $size } and still asking for more. Force quit it to keep everything else responsive.
# $app is the name of the app that was closed
oom-app-closed-title = { $app } was closed to free memory
oom-container-closed-title = A container was closed to free memory
oom-closed-body = This kept everything else responsive.
# "it" is the app or container named in the title. $size is a formatted amount of memory, for example "1.5 GB"
oom-closed-body-with-size = It was using { $size }. Closing it kept everything else responsive.

## Updates

# Notification shown when the system found updates by itself
updates-available-title = System updates are available
updates-available-body = Open Settings to download and install them.
# Notification shown when the system downloaded updates by itself and they wait for a restart
updates-ready-title = Updates are ready to install
updates-ready-body = Restart when it suits you to install them.

## Dates

# The day something happened, as in "on 16 December"
incident-date = { $month ->
    [1] { $day } January
    [2] { $day } February
    [3] { $day } March
    [4] { $day } April
    [5] { $day } May
    [6] { $day } June
    [7] { $day } July
    [8] { $day } August
    [9] { $day } September
    [10] { $day } October
    [11] { $day } November
   *[12] { $day } December
}

extensions-turned-off = { $name } was turned off
extensions-crash = The desktop restarted twice while it was running. You can turn it on again in Settings.
extensions-error = It stopped working. You can turn it on again in Settings.

screen-effect-off-title = { $effect } was turned off
screen-effect-off-shader = It doesn’t work with this computer’s graphics. { $name } keeps running without it.
screen-effect-off-slow = It made the desktop very slow. { $name } keeps running without it.
screen-effects-off-title = Screen effects are off
screen-effects-off-body = They stay off until you turn them back on.
screen-effects-off-action = Turn back on

extension-network-busy = Too many requests are already in progress.
extension-network-timeout = The request timed out.
extension-network-invalid = The address needs a host and a valid port.
extension-network-blocked = The extension can only contact hosts in its manifest over HTTPS, or a local test server.
extension-network-header = The extension cannot set the { $header } header.
extension-network-method = The request uses an unsupported method.
extension-network-weather = The weather service did not return a report.
extension-network-redirects = The request redirected too many times.
extension-network-size = The response exceeds the limit of { $limit } bytes.

extension-image-type = Expected a PNG, JPEG, WebP or GIF picture
extension-image-outside = Image outside the extension folders
extension-image-path = Invalid image path
extension-image-size = Expected an image up to 64 MiB
extension-file-path = Invalid file path
extension-rover-only = Only Rover can use file actions
extension-approval-required = This extension needs approval to use { $permissions }.
