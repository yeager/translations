settings-datetime-follow-location = Follow my location
settings-users-kiosk = Kiosk, managed by your organization
settings-users-one-app = Only chosen apps, managed by your organization
settings-users-name-title-open = Change your name…
settings-users-password-change-title-open = Change your password…
settings-users-password-set-title-open = Set a password…
settings-users-password-wait =
    { $seconds ->
        [one] Too many wrong passwords. Try again in { $seconds } second.
       *[other] Too many wrong passwords. Try again in { $seconds } seconds.
    }
settings-users-password-contains-name = This contains your name. Try something others couldn’t guess.
settings-users-sign-in = Signing in
settings-users-fingerprint-add-open = Add a fingerprint…
# Section of security keys and smart cards that sign in
settings-users-keys = Security keys and smart cards
settings-users-keys-key = Security key
settings-users-keys-card = Smart card
settings-users-keys-add-card = Add a smart card
settings-users-keys-add-key-open = Add a security key…
settings-users-keys-add-card-open = Add a smart card…
settings-users-keys-remove-key = Remove security key
settings-users-keys-remove-card = Remove smart card
# Switch beside each security key, off at first
settings-users-keys-lock = Lock when this key is taken out
# Under a key added before the organization started checking which model each key is
settings-users-keys-standing-add-again = Add this key again so your organization can check it
settings-users-keys-standing-refused = Your organization doesn’t accept this key
# Button beside a key that must be added again before it signs in
settings-users-keys-add-again = Add again
settings-users-keys-remove-key-title = Remove this security key?
settings-users-keys-remove-card-title = Remove this smart card?
settings-users-keys-insert-card = Insert your smart card into the reader.
settings-users-keys-card-pin = Enter your card’s PIN.
settings-users-keys-card-added = Your smart card can now sign in and unlock. Taking it out locks the screen.
# $name is the person who would be signed in
settings-login-automatic-title = Sign { $name } in automatically?
settings-login-automatic-warning = Anyone who can switch this computer on will reach { $name }’s desktop and files without a password. Saved passwords and keys stay locked until the password is typed. The lock screen still asks for it after sleep, but restarting gets past it.
settings-login-automatic-confirm = Sign in automatically
settings-updates-building = Building your system packages
settings-updates-channel = Release channel
settings-updates-channel-stable = Stable
settings-updates-channel-nightly = Nightly
settings-updates-channel-stable-description = Tested builds, fewer changes.
settings-updates-channel-nightly-description = A new build every day, less tested.
settings-updates-channel-stable-none = A new build every day. There’s no stable version yet.
settings-updates-channel-stable-unknown = Couldn’t check whether a stable version is out. Try again when you’re online.
settings-updates-channel-waiting-stable = Gets nightly updates until the next stable release, then moves to stable.
settings-updates-channel-waiting-nightly = Moves to nightly once a nightly build is as new as this one.
settings-updates-moving-stable = Moving to the stable version
settings-updates-moving-nightly = Moving to the nightly builds
settings-updates-nightly-confirm-title = Switch to nightly builds?
settings-updates-nightly-confirm-body = Nightly builds come out every day and get less testing, so you’ll see new things sooner and more things broken. You can switch back at any time.
settings-updates-nightly-confirm = Switch to nightly
settings-updates-stable-confirm-title = Switch to stable?
settings-updates-stable-confirm-body = Stable versions are tested and change less often. This computer keeps getting nightly updates until a stable version catches up with its build. You can switch back at any time.
settings-updates-stable-confirm = Switch to stable
settings-updates-stay-nightly-title = Stay on nightly?
settings-updates-stay-nightly-body = This computer won’t move to stable and keeps getting a new build every day.
settings-updates-stay-nightly = Stay on nightly
settings-updates-stay-stable-title = Stay on stable?
settings-updates-stay-stable-body = This computer won’t move to the nightly builds and keeps getting stable updates.
settings-updates-stay-stable = Stay on stable
settings-about-report = Report a problem
# Title of the dialog with this computer's less used settings
settings-system-more = More for this computer
# Part of the Update settings tile, beside the schedule and release channel
settings-system-firmware-count =
    { $count ->
        [one] { $count } firmware update
       *[other] { $count } firmware updates
    }
settings-about-report-description = Opens Luft’s issue tracker with your version filled in.
# $free and $total are sizes, like 120 GB
# After the free space of the drive, like "612 GB free of 1 TB"
settings-system-storage-of = free of { $total }
# While its size is still being added up
settings-about-old-system-unmeasured = Kept when Luft replaced it
settings-about-earlier-luft = Left on the drive Luft moved from · { $size }
# Opens the list of the settings the computer's organization decided; $organization is its name
settings-about-managed = Managed by { $organization }
settings-about-managed-unnamed = Managed by your organization
settings-about-managed-title = What { $organization } decides
settings-about-managed-title-unnamed = What your organization decides
settings-about-managed-nothing = Your organization doesn’t decide any settings on this computer.
settings-about-join = Join an organization
settings-about-join-description = Type the code your organization gave you, or plug in its USB stick.
settings-about-join-code = Code
settings-about-join-continue = Continue
# $organization is the organization's name, such as "Acme"
settings-about-join-title = Join { $organization }?
settings-about-join-decides = { $organization } will decide these settings, and keep them up to date.
settings-about-join-nothing = { $organization } doesn’t decide any settings yet.
settings-about-join-confirm = Join
# Opens a file chooser for the file the organization signed to let this computer go
settings-about-leave = Leave { $organization }
# Title of the file chooser
settings-about-leave-choose = Choose the file { $organization } gave you to leave
# Name of the kind of file in the file chooser
settings-about-leave-files = Release files
settings-region-language-search = Search languages
settings-region-formats-search = Search regions
settings-region-no-match = Nothing matches
settings-accounts-refused = Accounts didn’t recognise Settings
    .description = Close Settings and open it again
settings-accounts-failed = Accounts couldn’t be loaded
settings-accounts-unsynced-title = Remove anyway?
# $name is the account's name
settings-accounts-unsynced-description = Files kept on this computer may not have reached { $name } yet. Removing the account now deletes them from this computer.
settings-accounts-unsynced-remove = Remove anyway
# For an account used only for calendars; $provider is the service's name, like "Google"
settings-accounts-remove-calendars-note = Your calendars stay in { $provider }.
# Above switches for what an account is used for
settings-accounts-use-for = Use for
settings-accounts-use-files = Files
settings-accounts-use-calendars = Calendars
# Dialog title when turning on iCloud calendars
settings-accounts-icloud-calendars = iCloud calendars
    .description = Apple lets calendars in only with an app-specific password. Make one at account.apple.com, under Sign-In and Security.
settings-accounts-app-specific-password = App-specific password for calendars
settings-accounts-error-app-specific-password = Enter the app-specific password
settings-accounts-provider-google = Google Drive and Calendar, in your browser
settings-accounts-provider-caldav = Any calendar server, such as Fastmail or your own
settings-calendars = Calendars
# The calendar kept on this computer
settings-calendars-personal = Personal
settings-calendars-on-this-computer = On this computer
settings-calendars-name = Name
settings-calendars-name-placeholder = From the calendar
settings-calendars-color = Color
settings-calendars-color-blue = Blue
settings-calendars-color-teal = Teal
settings-calendars-color-green = Green
settings-calendars-color-amber = Amber
settings-calendars-color-red = Red
settings-calendars-color-pink = Pink
settings-calendars-color-purple = Purple
settings-calendars-color-brown = Brown
# A color the calendar came with from its server
settings-calendars-color-own = Its own color
settings-calendars-show = Show its events
settings-calendars-new-open = New calendar…
settings-calendars-new = New calendar
settings-calendars-create = Create
settings-calendars-delete = Delete calendar
settings-calendars-delete-title = Delete { $name }?
settings-calendars-delete-description = All its events are deleted from this computer.
settings-calendars-subscribe = Subscribe to a calendar…
settings-calendars-subscription = Calendar subscription
    .description = Holidays, sports or anything else published as a calendar address
settings-calendars-address = Address
settings-calendars-error-address = Enter the calendar’s address
settings-calendars-problem-offline = The calendar’s server can’t be reached. Check your internet connection.
settings-calendars-problem-unavailable = The calendar’s server isn’t answering. Try again later.
settings-calendars-problem-sign-in = Sign in to this account again.
settings-calendars-problem-refused = The server doesn’t let Luft read this calendar.
settings-calendars-problem-gone = This calendar isn’t there anymore.
settings-calendars-problem-not-calendar = There’s no calendar at that address.
settings-calendars-problem-unprotected = Calendars can only be read from addresses that start with https://.
settings-calendars-problem-unreadable = Its events couldn’t be read.
settings-calendars-problem-failed = Something went wrong. Try again.
settings-calendars-subscribe-confirm = Subscribe
settings-calendars-unsubscribe = Unsubscribe
settings-apps-reopen = Reopen apps when I sign in
settings-apps-reopen-description = Apps open again where you left them after you sign out or turn off the computer
settings-apps-drives = Drives
settings-apps-drives-hint = It can use everything on these drives, from the next time it opens.
# $count is a number of drives an app may use
settings-apps-drives-count =
    { $count ->
        [one] { $count } drive
       *[other] { $count } drives
    }
settings-apps-drive-give = Give a drive
# Title of the dialog that lists drives; $app is an app name
settings-apps-drive-give-title = Give { $app } a drive
settings-apps-drive-read-only = Only let it read
settings-apps-drive-none = No other drives are plugged in
# A drive without a name; $size is its size, such as 500 GB
settings-apps-drive-unnamed = { $size } drive
# Shown under a drive an app was given that isn't plugged in
settings-apps-drive-unplugged = Not plugged in
# Screen reader label of the remove button; $drive is a drive's name
settings-apps-drive-remove-app = Stop sharing { $drive }
settings-apps-microphone = Microphone
settings-apps-microphone-hint = It can record sound, from the microphone and from what this computer plays. Applies right away.
settings-apps-camera-hint = It can use the cameras of this computer. Some apps only find them the next time they open.
settings-apps-x11 = Older way of showing windows (X11)
settings-apps-x11-hint = For apps that don’t open without it. Apps using it can see what you type in other apps that use it too.
settings-erase = Erase everything
settings-erase-description = For selling this computer or giving it away.
# Button, verb: opens the question whether to erase the computer
settings-erase-open = Erase
settings-erase-title = Erase everything?
settings-erase-explanation = Every account, file and app on this computer is removed for good. Luft stays installed and starts like new.
settings-erase-cancel = Cancel
# Button, verb: erases the computer after asking for an administrator's password
settings-erase-confirm = Erase
