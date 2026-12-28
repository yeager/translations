portal-deny = Don’t allow
shortcuts-consent-title = Let { $appName } use keyboard shortcuts?
shortcuts-consent-description = These shortcuts reach { $appName } even while you use other apps.
shortcuts-record-title = Shortcuts for { $appName }
shortcuts-record-description = Choose a shortcut, then press the keys you want. Backspace clears it.
shortcuts-unusable = { $shortcut } can’t be used
shortcuts-taken = { $shortcut } is taken
keys-enter = Enter
keys-space = Space
keys-tab = Tab
keys-delete = Delete
keys-home = Home
keys-end = End
crash-reports-body = A report can help fix this. It never includes your files, what was on the screen, or anything that says who you are.
crash-reports-remember = Do the same next time without asking
crash-reports-contents = What’s in it
crash-reports-dont-send = Don’t send
crash-reports-contents-title = What the report says
crash-reports-contents-body = This is exactly what would be sent.
polkit-allow-title = Allow this change?
polkit-allow-app-title = Allow { $app } to make this change?
print-open-settings = Printer settings
print-two-sided-by-hand = By hand
print-margins = Margins
print-margins-none = None
print-margins-narrow = Narrow
print-turn-pages-title = Turn the pages over
print-turn-pages-description = When { $printer } has finished, put the pages back in the paper tray so their blank sides get printed, with the first page going in first.
print-turn-pages-continue = Print the other side
capture-this-app-subject = This app
capture-this-app-object = this app
capture-screenshot-title = Let { $appName } take a screenshot?
capture-screenshot-description = { $appName } will get a picture of what you choose.
screen-share-remote-desktop-with-screen = { $appName } will be able to see what you choose and use the devices you allow.
screen-share-remote-desktop-description = { $appName } will be able to use the devices you allow.
screen-share-device-pointer = Mouse and touchpad
screen-share-device-touchscreen = Touchscreen
screen-share-clipboard = Share the clipboard
screen-share-clipboard-description = Copy and paste in both directions
screen-share-remember = Remember my choice
screen-share-remember-description = { $appName } won’t have to ask again
capture-main-display = { $name } (main)
shortcuts-restore = Press Super+Esc to get them back.
window-capture-request = Allow { $app } to see your windows?
window-capture-description = It can record any window and show notes over full-screen games without asking again.
location-dialog-title = Allow location access?
location-dialog-description = { $appName } wants to know where you are.
location-dialog-info = You can change this anytime in Settings, under Privacy.
drive-access-title = Let { $app } use { $drive }?
drive-access-title-unnamed = Let { $app } use this drive?
drive-access-body = It’s a { $size } drive. { $app } can read and change everything on it, from the next time it opens.
firewall-app-title = { $app } wants to accept connections from other devices
firewall-app-body = Devices on your home networks, VPNs and virtual machines could connect to it. If you’re not sure, don’t allow it: { $app } keeps working on this computer.
network-agent-auth-required = Password needed
network-agent-wifi-rejected = The saved password for “{ $networkName }” didn’t work. Enter it again.
network-agent-wifi-secrets = Enter the password for the Wi-Fi network “{ $networkName }”.
changes-title =
    { $count ->
        [one] Change this setting?
       *[other] Change these { $count } settings?
    }
changes-asked-by =
    { $count ->
        [one] { $requester } wants to change this setting.
       *[other] { $requester } wants to change these settings.
    }
changes-asked =
    { $count ->
        [one] A program wants to change this setting.
       *[other] A program wants to change these settings.
    }
changes-administrator = Approving asks for an administrator’s password next.
changes-setting = { $page } · { $setting }
changes-from-to = { $from } → { $to }
changes-off = Off
changes-unknown = Not known
changes-seconds =
    { $count ->
        [one] { $count } second
       *[other] { $count } seconds
    }
changes-milliseconds = { $count } ms
changes-pixels = { $count } px
changes-decline = Don’t change
machines-review-stop = Let { $requester } stop { $machine }?
machines-review-delete = Let { $requester } delete { $machine }?
machines-review-run = Let { $requester } run this in { $machine }?
machines-review-read = Let { $requester } read this file in { $machine }?
machines-review-write = Let { $requester } write this file in { $machine }?
machines-review-open = Let { $requester } open this app in { $machine }?
machines-review-copy = Let { $requester } copy { $machine }?
machines-review-drive = Let { $requester } use { $machine }’s screen?
machines-review-restore = Let { $requester } put { $machine } back to a snapshot?
machines-review-change = Let { $requester } change { $machine }?
machines-review-program = a program
machines-review-once = This allows it once.
machines-review-replaces = A file that’s already there is replaced.
machines-review-copied = It can do anything in the copy.
machines-review-administrator = Runs as the administrator
machines-review-account = Runs as { $account }
machines-review-input = Gets input that isn’t shown here
machines-review-decline = Don’t allow
administrator-managed = This computer is managed
administrator-choose = Choose what to do as an administrator.
administrator-leave = Leave kiosk
portal-launcher-website-title = Add this website to your apps?
portal-launcher-website-description = { $site } will open in its own window from Start.
portal-launcher-title = Add this to your apps?
portal-launcher-description = { $appName } wants to add an app to Start.
portal-launcher-add = Add
vpn-certificate-untrusted = { $host } presented a certificate that can’t be verified ({ $reason }). Its fingerprint is { $fingerprint }.
vpn-certificate-warning = Someone could be pretending to be this server. Only connect if you expected this.
vpn-certificate-connect = Connect anyway
network-agent-pin-title = SIM PIN needed
network-agent-pin-body = Enter the PIN of your SIM card to use mobile data.
network-agent-vpn-title = VPN password
network-agent-password-required = Enter the password to connect to “{ $networkName }”.
network-agent-private-key-password = Private key password
network-agent-service = Service
mount-title = Connect to drive
mount-pim = Personal iterations multiplier
mount-guest = Connect as guest
mount-hidden = Hidden volume
mount-system = System volume
mount-unlock = Unlock
post-pin-title = Enter the PIN { $device } shows
post-pin-wrong = That PIN wasn’t right. Try again.
