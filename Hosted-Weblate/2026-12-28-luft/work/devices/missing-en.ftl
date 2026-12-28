# Title of the dialog with the less used display settings
settings-display-more = More display settings
# A jack the computer doesn't sense anything plugged into; people can still pick it
settings-sound-connection-undetected = { $name } (nothing detected)
settings-sound-system-on = On
settings-sound-system-off = Off
settings-sound-notification-apps = Notification sounds by app
settings-sound-notification-apps-description = Automatic stays quiet when the app plays its own sound
settings-sound-app-automatic = Automatic
settings-sound-app-luft = Luft’s sound
settings-sound-app-own = The app’s own
settings-sound-app-none = None
settings-sound-custom = Your own sounds
settings-sound-custom-description = Use your own audio files for any sound
settings-sound-custom-count =
    { $count ->
        [one] { $count } sound replaced
       *[other] { $count } sounds replaced
    }
settings-sound-kind-feedback = Everyday sounds
settings-sound-kind-alerts = Alerts
settings-sound-set = Sound set
settings-sound-set-folder = Use a folder of sounds
settings-sound-set-folder-description = Files named after a sound replace it, such as message-new-instant.ogg. Every other sound goes back to Luft's.
# Button that opens a folder picker
settings-sound-set-choose = Choose folder
settings-sound-set-used =
    { $count ->
        [one] Using { $count } sound from the folder.
       *[other] Using { $count } sounds from the folder.
    }
# $files is a comma-separated list of file names
settings-sound-set-skipped = Couldn't use { $files }.
# Button that goes back to the sounds Luft comes with
settings-sound-reset-all = Reset all
# Shown below a sound's name when it plays the sound Luft comes with
settings-sound-default = Luft's sound
# Button that opens a file picker
settings-sound-choose = Choose
# Labels of the buttons on a sound's row. $sound is the sound's name, such as Notification.
settings-sound-choose-label = Choose a file for { $sound }
settings-sound-play = Play { $sound }
settings-sound-reset = Go back to Luft's sound for { $sound }
settings-sound-name-notification = Notification
settings-sound-name-quiet-notification = Quiet notification
settings-sound-name-new-mail = New mail
settings-sound-name-device-added = Device connected
settings-sound-name-device-removed = Device disconnected
settings-sound-name-charger = Charger plugged in
settings-sound-name-low-battery = Low battery
settings-sound-name-volume = Volume change
settings-sound-name-screenshot = Screenshot
settings-sound-name-sign-in = Sign-in
settings-sound-name-mail-sent = Mail sent
settings-sound-name-recording-started = Recording started
settings-sound-name-recording-stopped = Recording stopped
settings-sound-name-error = Error
settings-sound-name-warning = Warning
settings-sound-name-question = Question
settings-sound-name-key = Key
settings-sound-name-delete-key = Delete key
settings-sound-name-space-key = Space bar
# Title of the dialog with the less used power settings
settings-power-more = More power settings
settings-keyboard-copilot-open-gust = Open Start
settings-shortcuts-extensions = Extensions
settings-shortcuts-add-open = Add shortcut…
settings-pen-hand = Writing hand
settings-pen-hand-left = Left
settings-pen-hand-right = Right
settings-pen-tip-feel = Tip feel
settings-pen-eraser-feel = Eraser feel
settings-pen-feel-soft = Soft
settings-pen-feel-firm = Firm
settings-pen-buttons = Buttons
settings-pen-upper-button = Upper side button
settings-pen-upper-button-description = The side button farther from the tip
settings-pen-lower-button = Lower side button
settings-pen-lower-button-description = The side button closest to the tip
settings-pen-eraser = Eraser
settings-pen-eraser-description = The pen’s other end, or its eraser button
settings-pen-eraser-erases = Erases
settings-pen-action-description = What happens while you hold it down
settings-pen-action-right = Right click
settings-pen-action-middle = Middle click
settings-pen-action-eraser = Erase
settings-pen-action-screenshot = Take a screenshot
settings-pen-action-notes = Open Heft
settings-pen-action-gust = Open Start
settings-pen-action-back = Back
settings-pen-action-forward = Forward
settings-pen-action-switch-monitor = Switch display
settings-pen-action-keys = Press keys
settings-pen-action-nothing = Nothing
settings-pen-action-keys-unset = Keys not chosen
settings-pen-keys-description = Press the keys the button should press. Escape goes back.
settings-pen-back = Back
settings-pen-cancel = Cancel
settings-pen-battery = Battery
settings-pen-battery-charging = Charging
settings-pen-tablets = Drawing tablets
settings-pen-tablet-description = The display the tablet draws on
settings-pen-tablet-all-displays = All displays
settings-pen-tablet-proportions = Keep proportions
settings-pen-tablet-proportions-description = Leaves part of the tablet unused so circles stay round on the display
# $name is the drawing tablet's name
settings-pen-tablet-choose = { $name }
settings-pen-tablet-choose-description = Choose the display this tablet draws on
settings-printers-add = Add a printer
settings-printers-add-open = Add a printer…
settings-printers-available = On this network
settings-printers-default = Default
# $count is the number of documents waiting to print
settings-printers-waiting =
    { $count ->
        [one] 1 document waiting
       *[other] { $count } documents waiting
    }
settings-printers-status-ready = Ready
settings-printers-status-printing = Printing
settings-printers-status-paused = Paused
settings-printers-status-offline = Not connected
settings-printers-status-no-paper = Out of paper
settings-printers-status-low-paper = Low on paper
settings-printers-status-jam = Paper jam
settings-printers-status-no-ink = Out of ink
settings-printers-status-low-ink = Low on ink
settings-printers-status-no-toner = Out of toner
settings-printers-status-low-toner = Low on toner
settings-printers-status-cover-open = A cover is open
settings-printers-status-cant-print = Can't print what it's sent
settings-printers-by-usb = Connected by USB
settings-printers-on-network = On your network
settings-printers-found-nearby = Found on your network, set up by itself
settings-printers-supplies = Ink and toner
settings-printers-supply-some = Some left
settings-printers-supply-unknown = Unknown
settings-printers-queue = Waiting to print
settings-printers-queue-empty = Nothing is waiting
settings-printers-job-untitled = Untitled document
settings-printers-job-printing = Printing
settings-printers-job-waiting = Waiting
settings-printers-job-held = Held
settings-printers-job-cancel = Cancel printing
settings-printers-paper = Paper size
settings-printers-sides = Two-sided
settings-printers-sides-off = Off
settings-printers-sides-long = Long edge
settings-printers-sides-short = Short edge
settings-printers-color = Color
settings-printers-color-color = Color
settings-printers-color-gray = Black and white
settings-printers-make-default-description = Apps pick this printer first
settings-printers-test-page = Print a test page
settings-printers-test-page-sent = The test page is on its way
settings-printers-remove = Remove printer
# $name is the printer's name
settings-printers-remove-confirm = Remove { $name }?
settings-printers-remove-confirm-description = Documents waiting for it are canceled. You can add it again later.
settings-printers-add-dialog-description = Printers found by USB and on your network
settings-printers-searching = Looking for printers…
settings-printers-none-found = No other printers were found. Check that the printer is on and connected, or type its address.
settings-printers-by-address = Type an address
settings-printers-by-address-detail = For a printer on another network, or one that can't be found
settings-printers-address = Address
settings-printers-address-description = Its IP address or host name, or a full ipp:// address. It needs to print without a driver, as most printers since 2012 do.
settings-printers-add-button = Add
settings-printers-adding = Setting up the printer…
# $name is the printer's name
settings-printers-driver-title = Choose a driver for { $name }
settings-printers-driver-description = This printer needs a driver to print over USB
settings-printers-finding-drivers = Finding drivers…
settings-printers-driver-best = Recommended
settings-printers-driver-search = Search other drivers
settings-printers-no-drivers = No driver for this printer is installed. Drivers can be added as system packages.
settings-printers-back = Back
settings-printers-cancel = Cancel
# Title of the dialog with the less used keyboard settings
settings-devices-more = More keyboard settings
# Title of the dialog with the less used sound settings
settings-sound-more = More sound settings
settings-sound-set-choose-title = Choose a Folder of Sounds
