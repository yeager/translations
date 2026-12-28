## Access

# Default button label when the app doesn't name its own
access-dialog-deny = Don’t allow
# Default button label when the app doesn't name its own
access-dialog-allow = Allow

## Portal dialogs

# Dialog button
portal-cancel = Cancel
# Dialog button that grants what the app asked for
portal-allow = Allow
# Dialog button that refuses what the app asked for
portal-deny = Don’t allow
# Dialog button (verb)
portal-share = Share
# Stands in for the app's name at the start of a sentence when the asking app can't be identified.
portal-unknown-app-subject = The app
# Stands in for the app's name inside a sentence when the asking app can't be identified, as in "Let the app use this device?".
portal-unknown-app-object = the app
portal-account-title = Let { $appName } see your name and picture?
portal-wallpaper-title = Set as your wallpaper?
portal-wallpaper-description = { $appName } wants to set it for light and dark style and the lock screen.
# Button
portal-wallpaper-set = Set wallpaper
# Dialog title. $name is the file name.
portal-app-chooser-open-title = Open “{ $name }”
portal-app-chooser-open-description = Choose an app to open it.
# $kind is the file type as the system describes it, for example "PNG image" or "PDF document".
portal-app-chooser-open-kind = Choose an app to open it ({ $kind }).
portal-app-chooser-title = Choose an app
portal-app-chooser-description = Choose an app to continue.
# $kind is the file type as the system describes it, for example "PNG image" or "PDF document".
portal-app-chooser-kind = Choose an app for this kind of file ({ $kind }).
portal-app-chooser-nothing-installed = No installed app can open this
# Button that opens the app store to search for a suitable app
portal-app-chooser-find = Find an app
# Button (verb): opens the file with the chosen app
portal-app-chooser-open = Open

## Screen sharing

screen-share-title = Share your screen with { $appName }?
screen-share-description = { $appName } will be able to see what you choose.
screen-share-remote-desktop-title = Let { $appName } control your computer?
# Tooltip
screenshot-take = Take screenshot

## Keyboard shortcuts

inhibit-shortcuts-title = Send all keyboard shortcuts to this app?
# $appName is an app name like "Settings"
inhibit-shortcuts-app = Luft’s own shortcuts won’t work while { $appName } has them.
inhibit-shortcuts-unknown-app = Luft’s own shortcuts won’t work while the app has them.
# $title is the title an app gave its window
inhibit-shortcuts-titled-app = Luft’s own shortcuts won’t work while the app showing “{ $title }” has them.
inhibit-shortcuts-deny = Don’t allow
inhibit-shortcuts-allow = Allow
# $appName is an app name like "Discord"
shortcuts-consent-title = Let { $appName } use keyboard shortcuts?
shortcuts-consent-description = These shortcuts reach { $appName } even while you use other apps.
# $appName is an app name like "Discord"
shortcuts-record-title = Shortcuts for { $appName }
# Backspace is the key on the keyboard
shortcuts-record-description = Choose a shortcut, then press the keys you want. Backspace clears it.
# Shown on a shortcut that has no keys
shortcuts-not-set = Not set
# Shown on a shortcut while it waits for keys
shortcuts-press-keys = Press keys
# $shortcut is a key combination like "Ctrl+C"
shortcuts-unusable = { $shortcut } can’t be used
# $shortcut is a key combination like "Super+V"
shortcuts-taken = { $shortcut } is taken
shortcuts-save = Save

## Used to build keyboard shortcut labels such as "Ctrl+Alt+T". Use the names printed on keyboards in your language.
keys-super = Super
keys-ctrl = Ctrl
keys-alt = Alt
keys-shift = Shift
keys-meta = Meta
keys-hyper = Hyper
keys-enter = Enter
keys-escape = Esc
keys-space = Space
keys-tab = Tab
keys-backspace = Backspace
keys-delete = Delete
keys-insert = Insert
keys-home = Home
keys-end = End
keys-page-up = Page Up
keys-page-down = Page Down
keys-print-screen = Print Screen

## Crash reports

crash-reports-body = A report can help fix this. It never includes your files, what was on the screen, or anything that says who you are.
# Check box: sending now means always sending, not sending means never asking again
crash-reports-remember = Do the same next time without asking
# Button that shows the report itself
crash-reports-contents = What’s in it
crash-reports-dont-send = Don’t send
crash-reports-send = Send
# Title of the window that shows the report
crash-reports-contents-title = What the report says
crash-reports-contents-body = This is exactly what would be sent.
crash-reports-close = Close

## Plugged-in audio

audio-device-title = What did you plug in?
audio-device-cancel = Cancel
audio-device-sound-settings = Sound settings
audio-device-headphones = Headphones
audio-device-headset = Headset
audio-device-microphone = Microphone

## Keyring

# Checkbox in a password prompt
keyring-save = Save in your keyring
# Checkbox when an app asks to use a saved secret
keyring-remember-for-app = Remember for this app
keyring-fingerprint-allow = Touch the fingerprint reader to allow
# Shown under the password field when a fingerprint works too
keyring-fingerprint-alternative = Or touch the fingerprint reader
# Label of the field where the password is typed a second time
keyring-confirm = Confirm
# Button
keyring-allow = Allow
# Button
keyring-deny = Don’t allow
# Label of the password field
keyring-password = Password

## Administrator access

# Dialog title when no app is known to be asking
polkit-allow-title = Allow this change?
# Dialog title. $app is the name of the app that asks
polkit-allow-app-title = Allow { $app } to make this change?
polkit-cancel = Cancel
# Button that confirms with the typed password or PIN
polkit-allow = Allow

## USB devices

usb-title =
    { $count ->
        [one] Let { $appName } use this device?
       *[other] Let { $appName } use these devices?
    }
usb-description =
    { $count ->
        [one] { $appName } will be able to talk to the device directly while it’s plugged in.
       *[other] { $appName } will be able to talk to the devices directly while they’re plugged in.
    }
# Shown in place of the manufacturer's name when the device doesn't report one
usb-unknown-maker = Unknown maker
usb-unknown-device = Unknown device

## Printing

print-title = Print
print-title-from-app = Print from { $appName }
# Default label of the button that starts printing
print-accept = Print
print-no-printers = No printers were found. You can add one in Settings.
# Button that opens the Printers page in Settings
print-open-settings = Printer settings
# Picker heading and field label
print-printer = Printer
print-printer-not-accepting = Not taking documents right now
print-printer-paused = Paused
# Button that leaves a picker and returns to the print options
print-back = Back
# Field label for the number of copies
print-copies = Copies
# Field label: which pages to print
print-pages = Pages
print-pages-all = All
# The page the document is showing right now
print-pages-current = Current
# The pages selected in the document
print-pages-selection = Selection
# Pages typed in by hand, such as 1-3, 5
print-pages-range = Range
# Placeholder. Page ranges are typed with digits, "-" and ",".
print-pages-range-hint = For example 1-3, 5
# Field label and picker heading
print-paper = Paper
print-paper-letter = Letter
print-paper-legal = Legal
print-paper-executive = Executive
print-paper-tabloid = Tabloid
print-paper-statement = Statement
# $size is the envelope's standard size code: C5, C6, DL, #10 or Monarch.
print-paper-envelope = Envelope { $size }
print-orientation = Orientation
print-orientation-portrait = Portrait
print-orientation-landscape = Landscape
# Field label for double-sided printing
print-two-sided = Two-sided
# Two-sided printing turned off
print-two-sided-off = Off
# Pages flip along the long edge, like a book
print-two-sided-long-edge = Long edge
# Pages flip along the short edge, like a notepad
print-two-sided-short-edge = Short edge
# The printer can't print on both sides, so Luft prints one side, then asks to turn the pages over
print-two-sided-by-hand = By hand
# Field label: the empty space around the printed page
print-margins = Margins
# The margins the app chose
print-margins-default = Default
print-margins-none = None
print-margins-narrow = Narrow
print-margins-wide = Wide
print-turn-pages-title = Turn the pages over
# $printer is the printer's name
print-turn-pages-description = When { $printer } has finished, put the pages back in the paper tray so their blank sides get printed, with the first page going in first.
print-turn-pages-continue = Print the other side
# Field label
print-color = Color
print-color-mode-color = Color
print-color-mode-monochrome = Black and white

## Screen capture

capture-this-app-subject = This app
capture-this-app-object = this app
capture-screenshot-title = Let { $appName } take a screenshot?
capture-screenshot-description = { $appName } will get a picture of what you choose.
screen-share-remote-desktop-with-screen = { $appName } will be able to see what you choose and use the devices you allow.
screen-share-remote-desktop-description = { $appName } will be able to use the devices you allow.
# Heading above the input devices an app may use
screen-share-devices = Devices
screen-share-device-keyboard = Keyboard
screen-share-device-pointer = Mouse and touchpad
screen-share-device-touchscreen = Touchscreen
screen-share-clipboard = Share the clipboard
screen-share-clipboard-description = Copy and paste in both directions
screen-share-remember = Remember my choice
screen-share-remember-description = { $appName } won’t have to ask again
# A display in the list of what to share; the main one of several
capture-main-display = { $name } (main)
shortcuts-restore = Press Super+Esc to get them back.


## More keyring and administrator words

keyring-cancel = Cancel
# Button that unlocks the keyring with the typed password
keyring-unlock = Unlock
# Shown instead of the user name "root"
polkit-administrator = Administrator

## App permissions

# $app is the name of the app asking to record windows
window-capture-request = Allow { $app } to see your windows?
window-capture-description = It can record any window and show notes over full-screen games without asking again.
location-dialog-title = Allow location access?
# $appName is the name of the app asking for the location
location-dialog-description = { $appName } wants to know where you are.
location-dialog-info = You can change this anytime in Settings, under Privacy.
# $app is the app asking, $drive the drive's name
drive-access-title = Let { $app } use { $drive }?
drive-access-title-unnamed = Let { $app } use this drive?
# $size is the drive's size, such as 500 GB
drive-access-body = It’s a { $size } drive. { $app } can read and change everything on it, from the next time it opens.
# $app is the app or program listening for connections
firewall-app-title = { $app } wants to accept connections from other devices
firewall-app-body = Devices on your home networks, VPNs and virtual machines could connect to it. If you’re not sure, don’t allow it: { $app } keeps working on this computer.

network-agent-auth-required = Password needed
network-agent-wifi-rejected = The saved password for “{ $networkName }” didn’t work. Enter it again.
network-agent-wifi-secrets = Enter the password for the Wi-Fi network “{ $networkName }”.
network-agent-connect = Connect
network-agent-cancel = Cancel
network-agent-password = Password

## Reviewing changes luft was asked to make, often by an AI agent working for you

# { $count } is how many settings would change
changes-title = { $count ->
    [one] Change this setting?
   *[other] Change these { $count } settings?
}
# { $requester } is the app or program that asked, such as a terminal or an AI agent; { $count } is how many settings would change
changes-asked-by = { $count ->
    [one] { $requester } wants to change this setting.
   *[other] { $requester } wants to change these settings.
}
# { $count } is how many settings would change
changes-asked = { $count ->
    [one] A program wants to change this setting.
   *[other] A program wants to change these settings.
}
changes-administrator = Approving asks for an administrator’s password next.
# A setting with the page of Settings it is on, as Settings' search shows it, such as "Taskbar and Start · Size"
changes-setting = { $page } · { $setting }
# A setting going from its current value to the new one, such as "Off → On"
changes-from-to = { $from } → { $to }
changes-on = On
changes-off = Off
changes-unknown = Not known
changes-seconds = { $count ->
    [one] { $count } second
   *[other] { $count } seconds
}
changes-milliseconds = { $count } ms
changes-pixels = { $count } px
changes-decline = Don’t change
changes-approve = Change

## Asking whether a program, often an AI agent, may do something to one of your virtual machines
## { $requester } is the app or program that asked; { $machine } is the name of the virtual machine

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
# Stands in for { $requester } when it isn't known who asked
machines-review-program = a program
machines-review-once = This allows it once.
machines-review-replaces = A file that’s already there is replaced.
machines-review-copied = It can do anything in the copy.
# Under a command, which account in the virtual machine runs it
machines-review-administrator = Runs as the administrator
machines-review-account = Runs as { $account }
# Under a command, the folder it runs in
machines-review-folder = In { $folder }
# Under a command that also reads text the program sends it, such as a script
machines-review-input = Gets input that isn’t shown here
machines-review-decline = Don’t allow
machines-review-approve = Allow

administrator-managed = This computer is managed
administrator-choose = Choose what to do as an administrator.
administrator-restart = Start over
administrator-settings = Settings
administrator-leave = Leave kiosk
administrator-sign-out = Sign out
administrator-cancel = Cancel
portal-launcher-website-title = Add this website to your apps?
portal-launcher-website-description = { $site } will open in its own window from Start.
portal-launcher-title = Add this to your apps?
portal-launcher-description = { $appName } wants to add an app to Start.
portal-launcher-name = Name
portal-launcher-add = Add
vpn-certificate-untrusted = { $host } presented a certificate that can’t be verified ({ $reason }). Its fingerprint is { $fingerprint }.
vpn-certificate-warning = Someone could be pretending to be this server. Only connect if you expected this.
vpn-certificate-connect = Connect anyway
network-agent-pin-title = SIM PIN needed
network-agent-pin-body = Enter the PIN of your SIM card to use mobile data.
network-agent-vpn-title = VPN password
network-agent-password-required = Enter the password to connect to “{ $networkName }”.
network-agent-username = Username
network-agent-private-key-password = Private key password
network-agent-service = Service
network-agent-pin = PIN
mount-title = Connect to drive
mount-domain = Domain
mount-pim = Personal iterations multiplier
mount-guest = Connect as guest
mount-hidden = Hidden volume
mount-system = System volume
mount-remember = Remember password
mount-unlock = Unlock
post-pin-title = Enter the PIN { $device } shows
post-pin-wrong = That PIN wasn’t right. Try again.
post-send = Send
