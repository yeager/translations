settings-privacy-online = Online
settings-privacy-lookups = Weather and currency rates
settings-privacy-lookups-hint = Through luft.computer, which only learns roughly where you are
settings-crash-reports = Crash reports
settings-crash-reports-description = When one of Luft’s own programs closes unexpectedly, a report can help fix it.
settings-crash-reports-unavailable = This version of Luft doesn’t send crash reports.
settings-crash-reports-send = Send reports
settings-crash-reports-ask = Ask each time
settings-crash-reports-always = Send without asking
settings-crash-reports-never = Never send
settings-crash-reports-contents = What’s in a report
settings-crash-reports-holds-program = Which program closed and the version of Luft you have
settings-crash-reports-holds-failure = How it closed, such as the error it ran into
settings-crash-reports-holds-stack = Where in the program’s code it was
settings-crash-reports-holds-system = Who made your graphics card, and whether NVIDIA’s driver runs it
settings-crash-reports-holds-install = A random number for this computer, so the same problem is counted once per computer
settings-crash-reports-never-holds = It never holds your files, what was on the screen, the program’s memory, your name, your computer’s name or anything else that says who you are. Paths in your home folder are taken out.
settings-crash-reports-close = Close
settings-crash-reports-install = Random number for this computer
settings-crash-reports-install-hint = Made when the first report is sent
settings-crash-reports-reset = Reset
settings-crash-reports-reset-title = Reset the random number?
settings-crash-reports-reset-description = The next report sent gets a new one, so it can’t be linked to reports sent before.
settings-privacy-delete-screenshots = Delete screenshots automatically
settings-privacy-delete-screenshots-hint = They go to the trash first
settings-security-secure-boot-unfinished = Secure Boot isn’t set up for Luft yet
settings-security-signed-startup-next = Luft has a new Secure Boot key for this computer to add
settings-security-signed-startup-finish = Finish setting up Secure Boot on the blue screen when you restart
settings-security-signed-startup-retry = The blue screen was missed. It shows again when you restart
settings-security-signed-startup-gave-up = Secure Boot wasn’t set up after a few restarts
settings-secure-boot-not-set-up = Not set up for Luft yet
settings-secure-boot-off = Secure Boot is off
settings-secure-boot-off-description = It can be turned on in your computer’s firmware settings
settings-secure-boot-ready = Set up for Luft
settings-secure-boot-pending-title = Finish setting up Secure Boot
settings-secure-boot-pending-description = Restart, then follow the steps below on the blue screen that appears
settings-secure-boot-missed-description = The blue screen was missed last time. Restart and try again with the same code
settings-secure-boot-none-title = Set up Secure Boot for Luft
settings-secure-boot-next-title = Add Luft’s new Secure Boot key
settings-secure-boot-none-description = It takes one restart and a code you type on a blue screen
settings-secure-boot-gave-up-description = It wasn’t finished after a few restarts. Try again whenever you’re ready
settings-secure-boot-without-key = Until it’s set up, Luft starts without its boot menu, and the drive may ask for its recovery key after updates.
settings-secure-boot-without-key-unencrypted = Until it’s set up, Luft starts without its boot menu.
settings-secure-boot-steps = On the blue screen
settings-secure-boot-steps-description = The blue screen is always in English. Use the arrow keys and Enter there.
settings-secure-boot-code-hidden = You need the code on the blue screen.
# Button that shows the eight-digit code for the blue screen
settings-secure-boot-show-code = Show code
settings-secure-boot-code-hint = Type all eight digits, without a space.
settings-secure-boot-missed-note = If you miss it, Luft still starts, though the drive may ask for its recovery key once. The code stays the same, so you can try again.
# $screen is the sentence the blue screen shows while it waits for a key press
settings-secure-boot-step-press = When the blue screen says { $screen }, press any key. It waits a minute.
settings-secure-boot-step-choose = Choose { $option }.
settings-secure-boot-step-confirm = At { $question }, choose { $yes }. { $no } is selected first.
# $key is the name of the Enter key
settings-secure-boot-step-password = At { $prompt }, type the code and press { $key }. Nothing shows while you type.
settings-secure-boot-wrong-code = If it says { $error }, choose { $ok } and type the code again.
settings-usb-mode = USB devices
settings-usb-mode-off = Allow all
settings-usb-mode-while-locked = Hold back while locked
settings-usb-mode-no-drives = No USB drives
settings-usb-mode-known-only = Only known devices
settings-usb-mode-off-description = New devices work right away, even while locked
settings-usb-mode-while-locked-description = Ones plugged in while locked wait until you unlock
settings-usb-mode-no-drives-description = Drives stay out. A device posing as a keyboard still works
settings-usb-mode-known-only-description = New devices need an administrator’s approval
settings-usb-known-only-title = Only allow known devices?
settings-usb-known-only-warning = What’s plugged in now is trusted in the port it’s in. Anything else waits for an administrator’s password, so keep a trusted keyboard where it is.
settings-usb-known-only-confirm = Only known devices
settings-usb-trusted = Known devices
settings-usb-trusted-hint = A device only counts as known in the port it was allowed in.
settings-usb-trusted-count =
    { $count ->
        [one] One device
       *[other] { $count } devices
    }
settings-usb-waiting-count =
    { $count ->
        [one] One device is waiting
       *[other] { $count } devices are waiting
    }
settings-usb-trusted-none = None yet
settings-usb-allow = Allow
settings-usb-allow-device = Allow { $device }
settings-usb-forget = Forget
settings-usb-forget-device = Forget { $device }
settings-encryption-pending = Policy requirements unmet
settings-encryption-unlocks-without-secure-boot = May ask for its recovery key until Secure Boot is set up
settings-recovery-older-description = Replace it with one of 12 words, which is easier to type
# Screen-reader label of the menu button on an app's tile. $app is the app's name.
settings-passwords-forget-for = More for { $app }
# A key that is saved but not offered to programs until it is loaded again
settings-passwords-ssh-put-away = Put away
# Button: makes a put-away key usable again
settings-passwords-ssh-load = Load
# Screen-reader label of the menu button on an SSH key's card. $name is the key's name.
settings-passwords-ssh-more = More for { $name }
# Menu item that puts the key's public key on the clipboard
settings-passwords-ssh-copy-public = Copy public key
settings-passwords-ssh-type = Kind of key
settings-passwords-ssh-type-hybrid = Only servers with OpenSSH 10.6 or newer accept it
settings-remote-login = Remote login
    .description = Use this computer’s terminal and files from another device, over SSH.
settings-remote-login-off = Off
settings-remote-login-on-home = On for devices on home networks
settings-remote-login-on-everywhere = On for devices on every network
settings-remote-login-after-start = After this computer starts, sign in on it once before you connect.
settings-remote-login-turn-on-title = Turn on remote login?
settings-remote-login-turn-on-description = Anyone with a key you add can then control this computer from another device, as you. At first only your account can sign in, and only with a key.
settings-remote-login-addresses = Addresses
# Card with the address other devices on the network reach this computer at
settings-remote-login-reachable = Reachable at
settings-remote-login-host-keys = This computer’s keys
settings-remote-login-host-keys-explained = The first time a device connects, SSH shows a fingerprint. It should be one of these. If it isn’t, something is pretending to be this computer, so don’t go on.
settings-remote-login-keys = Keys that can sign in
settings-remote-login-key-unnamed = Key without a name
# Screen-reader label of the menu button on a key card. $name is the key's name.
settings-remote-login-key-more = More for { $name }
# Menu item that puts the key's fingerprint on the clipboard
settings-remote-login-key-copy-fingerprint = Copy fingerprint
# { $kind } is the kind of key, such as Ed25519
settings-remote-login-kind-security-key = { $kind } on a security key
settings-remote-login-key-remove-title = Remove “{ $name }”?
settings-remote-login-key-remove-description = The device with this key can’t sign in anymore. Anyone signed in with it stays connected until they disconnect.
settings-remote-login-key-add = Add a key
settings-remote-login-key-add-title = Add a key
settings-remote-login-key-add-description = Paste the public key of the device that will connect, or choose its .pub file. A device without one can make it with ssh-keygen.
settings-remote-login-key = Public key
settings-remote-login-key-choose = Choose a file…
settings-remote-login-key-add-button = Add key
settings-remote-login-account-label = Let { $account } sign in over SSH
settings-remote-login-safety = Who can connect
settings-remote-login-passwords = Allow passwords
settings-remote-login-passwords-title = Allow signing in with a password?
settings-remote-login-passwords-warning = Anyone who knows or guesses the password of an account above can then sign in from another device. Only allow this for a device that can’t use a key.
settings-remote-login-passwords-allow = Allow passwords
settings-remote-login-public = Also on public networks
settings-remote-login-public-title = Allow connections on public networks?
settings-remote-login-public-warning = Devices on public networks, like in a café, hotel or airport, can then see that this computer takes SSH connections and try to sign in. Only the keys you added get in.
settings-remote-login-public-allow = Allow
settings-remote-login-sessions = Signed in now
# { $address } is the address of the other device, such as 192.168.1.20
settings-remote-login-session = { $account } from { $address }
# { $when } is a time such as "5 minutes ago"
settings-remote-login-session-since = Signed in { $when }
settings-remote-login-disconnect = Disconnect
settings-remote-login-disconnect-title = Disconnect { $account } at { $address }?
settings-remote-login-disconnect-description = Their connection ends right away, along with anything running in it. They can sign in again with their key.
settings-sharing = Screen and input sharing
settings-sharing-apps = Apps with access
settings-sharing-empty = No app has access. Apps ask the first time they need to.
settings-sharing-can-screen = Can see your screen
settings-sharing-can-control = Can see your screen and use your mouse and keyboard
settings-sharing-can-input = Can use your mouse and keyboard
settings-sharing-can-windows-see = Can see your open windows
settings-sharing-can-windows-use = Can see and control your open windows
settings-sharing-can-windows-record = Can record your windows and show notes over games
settings-sharing-active = Sharing right now
# $when is a relative time, like "2 days ago"
settings-sharing-allowed-since = Allowed { $when }
settings-sharing-unknown-app = An app without a name
settings-tandem = Tandem
settings-tandem-description = Let agents ask to see and control apps.
settings-sharing-can-windows-private = Can use apps on a private display
# Button, verb
settings-sharing-revoke = Stop access
# $app is the app's name
settings-sharing-revoke-title = Stop access for { $app }?
settings-sharing-revoke-description = It has to ask again before it can do this.
settings-sharing-revoke-active = It stops sharing right away, and has to ask again before it can do this.
settings-developer-tools = Developer tools
settings-developer-tools-description = Opens text consoles and allows testing extensions
settings-developer-tools-title = Turn on developer tools?
settings-developer-tools-warning = Text consoles open on Ctrl+Alt+F3 and the keys next to it, where anyone at the computer can sign in with an account’s password, skipping the login screen. Leave this off unless you build apps for Luft.
# Button, verb
settings-recovery-check = Check
settings-recovery-check-title = Check your recovery key
settings-recovery-check-description = Type the recovery key from the copy you kept. Nothing changes on this computer.
settings-recovery-check-description-stored = Type the recovery key from the copy you kept, or leave the field empty to check the copy this computer keeps. Nothing changes on this computer.
settings-recovery-check-field = Recovery key
settings-recovery-check-works = This key unlocks your drive. Keep it where you found it.
settings-recovery-check-works-older = This key unlocks your drive, but it’s an older kind. Replace it with one of 12 words and save that one.
settings-recovery-check-fails = This key doesn’t unlock your drive. Check for typing mistakes, or replace it with a new key and save that one.
settings-usb-turn-off-title = Stop holding back USB devices?
settings-usb-turn-off-warning = Anything plugged in while your computer is locked, such as a device that pretends to be a keyboard, then works right away.
settings-usb-turn-off = Stop holding back
settings-security-secure-boot-off-description = Your drive is encrypted, but Secure Boot is off, so nothing checks what starts before Luft. Turn it on in your computer’s firmware settings.
settings-encryption-chip-needs-secure-boot = Turn on Secure Boot in your computer’s firmware settings to let this computer unlock by itself
# Title of the dialog with the less used privacy settings
settings-privacy-more = More privacy settings
settings-homes-title = Encrypted accounts
settings-homes-signed-in = Your sign-in password unlocks your files and installed packages.
settings-homes-trusted = If startup changes, you’ll need your recovery key to sign in.
settings-homes-add = Add account
settings-homes-add-open = Add account…
settings-homes-name = Username
settings-homes-handover = Enter your password, then let the new user finish setting up their account.
settings-homes-choose-password = Choose a password for { $user }.
settings-homes-retire = Remove account
settings-homes-retire-open = Remove account…
settings-homes-archive = { $user } will lose access. Their files stay on this computer unless you delete them too.
settings-homes-retire-delete = Remove and delete files
# After the name of someone whose account was removed.
settings-homes-kept = Removed, { $size } of files kept
settings-homes-restore = Restore account
settings-homes-restore-open = Restore account…
settings-homes-restore-help = { $user } gets their account and files back, and signs in with the password they had.
settings-homes-their-password = Password for { $user }
settings-homes-erase = Delete files
settings-homes-erase-open = Delete files…
settings-homes-erase-warning = This deletes the files { $user } left on this computer for good.
settings-homes-reset = Reset password
settings-homes-reset-open = Reset password…
settings-homes-reset-warning = Use { $user }’s recovery key. Their old password may still be needed for saved passwords.
settings-homes-create = Create recovery key
settings-homes-create-open = Create recovery key…
settings-homes-remove = Remove recovery key
settings-homes-remove-open = Remove recovery key…
settings-homes-remove-warning = If you forget your password, you could lose access to your files.
settings-homes-need-key = To require trusted startup, create your recovery key first.
settings-homes-missing = These people need a recovery key before you can require trusted startup. { $users }
settings-homes-request = Ask to create a key
settings-homes-request-help = Each person without a recovery key will get a reminder when they sign in.
settings-homes-requested = Reminders scheduled
settings-homes-password = Your password
settings-homes-replace = Replace recovery key
settings-homes-replace-open = Replace recovery key…
settings-homes-fingerprint = Fingerprint at startup
settings-homes-fingerprint-open = Fingerprint at startup…
settings-homes-fingerprint-help = Allow your current fingerprints to unlock your home after a trusted startup.
settings-homes-allow-fingerprint = Allow
settings-homes-forget-fingerprint = Turn off
settings-homes-reseal = Trust this startup
settings-homes-reseal-open = Trust this startup…
settings-homes-key = Your recovery key
settings-homes-user-key = Recovery key for { $user }
settings-homes-check = Check the 12 words and their order.
settings-homes-backup = Save this key before continuing. It belongs to { $user }.
settings-homes-continue = Continue
settings-homes-enable = Require trusted startup
settings-homes-enable-open = Require trusted startup…
settings-homes-lockout = If the TPM fails or startup changes, your password alone won’t work. Keep your recovery key safe. You can’t undo this in Settings.
