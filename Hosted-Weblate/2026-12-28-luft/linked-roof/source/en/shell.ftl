## Menus

# Row at the top of a submenu that goes back to the parent menu.
context-menu-back = Back

## Dialog after the displays change

# Dialog title, keep it shorter than 30 characters
display-change-title = Keep these display settings?
display-change-countdown = { $seconds ->
    [one] Your changes will be undone in { $seconds } second
   *[other] Your changes will be undone in { $seconds } seconds
}
# Button, keep short so it isn't cut off
display-change-revert = Revert settings
# Button, keep short so it isn't cut off
display-change-keep = Keep changes

## Alerts apps show and the dialog for an app that stopped responding

# Toggle that shows more text an app gave with an alert
alert-details = Details
# $appName is the name of the app that stopped responding
close-dialog-title = “{ $appName }” isn’t responding
close-dialog-description = Force quitting it may lose unsaved work.
# Button
close-dialog-force-quit = Force quit
# Button
close-dialog-wait = Wait

clipboard-clear-all = Clear all
clipboard-image = Image, { $width } × { $height }
clipboard-paste = Paste
clipboard-copy = Copy
clipboard-remove = Remove
emoji-search = Search
emoji-no-results = No results
emoji-recently-used = Recently used
emoji-smileys = Smileys and emotion
emoji-people = People and body
emoji-nature = Animals and nature
emoji-food = Food and drink
emoji-activities = Activities
emoji-travel = Travel and places
emoji-objects = Objects
emoji-symbols = Symbols
emoji-flags = Flags
emoji-kaomoji = Kaomoji
emoji-skin-tone = Skin tone
clipboard-empty = Nothing copied yet

send-file-count = Choose between 1 and 32 files.
send-file-type = Choose regular files to send.
send-file-name = The file name isn’t valid.
send-file-size = Send up to 2 GB at a time.
send-foreground = Only the app in front can send files.
send-rate-limit = Too many requests to send files. Try again in a minute.
send-already-open = The Send sheet is already open.
send-sheet-title-one = Send “{ $name }”
send-sheet-title = Send { $count ->
    [one] { $count } file
   *[other] { $count } files
}
send-sheet-apps = Apps
send-nearby = Devices nearby
send-looking = Looking for devices
send-hint = Open LocalSend on a device on the same network.
send-cancel = Cancel
send-closed = The Send sheet closed.
send-unavailable = The app is unavailable.

board-text = Type here…
