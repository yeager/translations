setup-close = Close
setup-region-yours-title = Your language and region
setup-early-title = Luft isn’t finished yet
setup-early-body = Luft is good enough for every day, but things will still change, break or be missing.
setup-early-reports = If something looks or feels wrong, tell us. Nothing is too small, not even an icon that’s off by a pixel.
setup-early-nightly = This is a nightly build, barely used before it reaches you.
# Shown instead of setup-early-nightly once a stable version is out
setup-early-nightly-stable = This is a nightly build, barely used before it reaches you. For fewer surprises, switch to the stable version later in Settings.
# github.com/Lantharos/Luft/issues stays as it is
setup-early-report = Report a problem at github.com/Lantharos/Luft/issues
setup-owner-title = Who’s this computer for?
setup-owner-me = Me
setup-owner-me-description = Set it up for yourself now.
setup-owner-someone-else = Someone else
setup-owner-someone-else-description = Install Luft now. Its owner sets it up when they first start it.
# Button under the choice of who the computer is for
setup-organization-join = Join an organization…
setup-organization-code-title = Join an organization
setup-organization-code-description = Type the code your organization gave you.
setup-organization-code = Code
setup-organization-cancel = Cancel
# $organization is the organization's name, such as "Acme"
setup-organization-title = This computer will join { $organization }
setup-organization-description = { $organization } decides these settings, and keeps them up to date.
setup-organization-nothing = { $organization } doesn’t decide any settings yet.
setup-organization-unusable-title = This computer won’t join an organization
setup-organization-unusable-description = The file on the stick can’t be used, so Luft installs without it.
# $drive is a drive name, like "Samsung SSD 980". The drive has nothing on it
setup-confirm-empty-title = Install Luft on { $drive }?
setup-confirm-empty-description = This drive is empty, so nothing is lost. Luft starts copying right away.
setup-account-length = Use at least 8 characters and fewer than 512 bytes.
setup-account-encrypted = Your password protects your account and encrypts your files.
setup-account-recovery = Create a recovery key
setup-account-recovery-warning = Without a key, forgetting your password can lock you out of your files. You can add one later in Settings.
setup-protect-passphrase-secure-boot-off = Encrypt this computer so nobody can read your files without your passphrase, even if it’s lost. Turn on Secure Boot in the computer’s startup settings and Luft can unlock by itself.
# Read out by screen readers; $key is the recovery key
setup-protect-key-label = Recovery key { $key }
setup-protect-save-usb = Save to a USB drive…
setup-protect-print = Print…
setup-protect-write = Write it down…
setup-protect-usb-title = Save to a USB drive
setup-protect-usb-plug = Plug in a USB drive to save the key on. Nothing else on it changes.
# Button, verb: saves the recovery key on this USB drive
setup-protect-usb-save = Save
setup-protect-usb-done = Saved
# Button: closes the USB drive dialog once the key is saved
setup-protect-usb-close-saved = Done
# $drive is the name of a USB drive
setup-protect-usb-saved = The key is saved on { $drive }. You can take the drive out now.
setup-protect-printed = Sent to the printer. Keep the page somewhere safe.
setup-protect-written = Written down and checked. Keep the paper somewhere safe.
# Title of a dialog when printing the recovery key failed
setup-protect-print-failed = The key couldn’t be printed
# Button: closes the dialog saying printing failed
setup-protect-close = Close
# Button label while the computer becomes its owner's
setup-protect-claiming = Getting ready
setup-box-title = Unpack what you brought from Windows?
setup-box-description = Type the code Meet Luft showed you in Windows to unpack them into your new account.
# Label of the field the code is typed into
setup-box-code = Code from Meet Luft
# Button that opens the moving box with the typed code
setup-box-open = Unpack
# Button that leaves the moving box closed and carries on installing
setup-box-skip = Leave them behind
setup-replace-leaves-packages =
    { $count ->
        [one] { $count } package you installed from Fedora doesn’t come along.
       *[other] { $count } packages you installed from Fedora don’t come along.
    }
# $size is how much space to free, like "12 GB"
setup-replace-blocked-full = Its drive is too full for Luft. Free up about { $size } in it, then start Luft again.
# $size is how much space is needed, like "12 GB"
setup-replace-blocked-too-small = Its system partition is too small. Luft needs at least { $size }.
setup-network-intro = Optional. It lets Luft set your clock and time zone, and keeps you connected once Luft is installed.
# Shown instead of setup-network-intro when the computer's owner sets it up
setup-network-intro-owner = Optional. It lets Luft set the clock and fetch updates.
setup-account-password-title = Choose a password for { $name }
# The name other computers on the network see, like "ada-laptop"
setup-account-computer-name = Computer name
setup-account-computer-name-invalid = Use lowercase letters, numbers and -, without a - at either end
# Shown when the drive or the system Luft replaces was already erased when installing stopped
setup-finishing-failed-erased = What Luft replaces was already erased, so your computer may not start. Try again before you restart it.
setup-finishing-try-again = Try again
setup-finishing-details = Details
setup-finishing-details-title = What went wrong
setup-finishing-secure-boot-stick = After the restart, a blue screen asks for this code to finish setting up Secure Boot. Take out the USB stick once Luft has started.
setup-finishing-secure-boot = After the restart, a blue screen asks for this code to finish setting up Secure Boot.
setup-finishing-restart-started-stick = Restart to start using it. Take out the USB stick once Luft has started.
# Shown with a code once Luft is installed for someone else
setup-handover-secure-boot-stick = After the restart, a blue screen asks for this code. Take out the USB stick once Luft has started.
setup-handover-secure-boot = After the restart, a blue screen asks for this code.
setup-handover-restart-stick = Restart to get it ready for its owner. Take out the USB stick once Luft has started.
setup-handover-restart = Restart to get it ready for its owner.
setup-finishing-installing-title = Installing Luft
setup-network-type-title = What kind of network is this?
# $network is the name of the network, or a list of names when the computer joined several
setup-network-type-description = You’re connected to { $network }.
setup-network-type-home = Home
    .detail = At home or at work. Casting, games and sharing files just work
setup-network-type-public = Public
    .detail = In a café, hotel or airport. Nothing on the network can reach this computer
setup-enroll-press-any-key = Press any key. It waits a minute.
setup-enroll-choose = Choose “{ $option }”
setup-enroll-confirm = At “{ $question }”, choose “{ $option }”
setup-enroll-type = At “{ $prompt }”, type the code and press Enter, then choose “{ $option }”
# Read out by screen readers; $code is the eight-digit code
setup-enroll-code-label = Code { $code }
setup-enroll-code-hint = Type all eight digits, without a space. Nothing shows while you type.
setup-enroll-missed = If the blue screen goes by, Luft starts anyway and you can try again.
setup-secure-boot-finish-title = Finish setting up Secure Boot
setup-secure-boot-pending = After the next restart, a blue screen asks for this code to finish setting up Secure Boot.
setup-secure-boot-not-set-up = Secure Boot isn’t set up for Luft yet, so Luft starts without its boot menu. Get a code, restart, and use the keyboard on the blue screen.
setup-secure-boot-get-code = Get a code
setup-security-key-title = Sign in with your security key
setup-security-key-description = Unlock Luft with your key instead of your password.
setup-security-key-add = Add a security key…
setup-ready-secure-boot = Restart once more to finish setting up Secure Boot. A blue screen then asks for this code.
setup-ready-start-title = Start
setup-ready-start-detail = Your apps, files and search, from the taskbar or the Super key.
setup-ready-schelf-title = Schelf
setup-ready-schelf-detail = Get more apps and keep them up to date.
setup-ready-settings-title = Settings
setup-ready-settings-detail = Wi-Fi, accounts, wallpaper and everything else.
setup-ready-settings-secure-boot = Finish setting up Secure Boot whenever you’re ready, under Security.
setup-handed-over-title = Ready for its owner
setup-handed-over-description = When they start it, they choose their language, account and password.
setup-handed-over-secure-boot = Secure Boot is on
setup-handed-over-sealed = The drive is sealed
# Button, verb: turns the computer off
setup-shut-down = Shut down
setup-welcome-title = Welcome to your new computer
setup-welcome-line = A few questions, and it’s yours.
# $organization is the organization's name, such as "Acme"
setup-welcome-organization = This computer belongs to { $organization } and follows its policy.
setup-welcome-start = Get started
