## Accessibility and power menus

lock-screen-screen-reader = Screen reader
# Screen magnifier
lock-screen-zoom = Zoom
lock-screen-on-screen-keyboard = On-screen keyboard
lock-screen-high-contrast = High contrast
# Clicks when the pointer rests in place for a moment
lock-screen-dwell-click = Dwell click
lock-screen-larger-text = Larger text
# Power menu item, puts the computer to sleep
lock-screen-suspend = Sleep
# Power menu item; asks for confirmation before restarting
lock-screen-restart = Restart…
# Power menu item; asks for confirmation before turning the computer off
lock-screen-power-off = Power off…

## Login screen

# Power menu item, puts the computer to sleep
greeter-suspend = Sleep
greeter-restart = Restart
greeter-power-off = Power off
# Last entry of the account list, for signing in to an account that isn't listed
greeter-another-account = Another account
# Hint in the field where someone types the name of their account
greeter-user-name = Account name
# Reason given to the system for keeping the power button, shown by tools that list what holds it
greeter-power-button-reason = The login screen asks what the power button should do

## Saving and checking a recovery key while signing in

recovery-save-title = Save your recovery key
recovery-save-detail = Write down these words in order. Keep them private.
recovery-copy-title = Check your copy
recovery-copy-detail = Enter the 12 words you just saved.
recovery-enter-title = Enter your personal recovery key
recovery-startup-detail = Confirm your key to enable trusted startup for everyone.
recovery-wrong-title = That key didn’t match
recovery-wrong-detail = Check the words and their order, then try again.
recovery-checking = Checking your recovery key…
# Goes back to the recovery key while the copy of it is checked
recovery-words = Show the words again
step-continue = Continue
step-back = Back to sign-in

## Upgrading to encrypted homes

migration-waiting-title = Your key is ready
# $names lists the people who still need a key, such as "Mira, Ada"
migration-waiting-detail = Everyone needs a key before the upgrade. Still missing: { $names }.
migration-encrypt-title = Encrypt this computer
migration-encrypt-detail = Each account gets its own encryption, so nobody else can open its files. This takes hours and can’t be undone, so start it when you don’t need the computer, such as overnight. After the restart, everyone needs their new recovery key.
migration-personal-key-detail = Use the 12 words you saved earlier.
# Makes a new recovery key for someone who lost the one they saved for the upgrade
migration-new-key = Make a new key
migration-settings-title = Some settings won’t come along
# $names lists files, such as "/etc/sudoers, /etc/crontab"
migration-settings-detail = The new system decides these itself: { $names }.
# $names lists the first few files, and $count is how many there are besides
migration-settings-more = { $names } and { $count } more
migration-protect-title = Protect your files
migration-protect-detail = Each account gets its own encryption, so nobody else can open its files. This takes hours and can’t be undone, so start it when you don’t need the computer, such as overnight. After the restart, you need the original disk key and everyone’s new key.
migration-key-title = Enter the original disk recovery key
migration-key-detail = Use the 12 words you saved when you encrypted this computer. If you don’t have them, upgrade later and look in Settings, under Privacy and security.
migration-power-title = Connect your charger
migration-power-detail = Keep this computer plugged in until the upgrade finishes.
migration-admin-title = An administrator needs to sign in
migration-admin-detail = They can start the upgrade for everyone on this computer.
migration-failed-title = Couldn’t prepare the upgrade
migration-failed-detail = Your files haven’t changed. Try again, or upgrade later.
migration-offline-title = You’re not connected to the internet
migration-offline-detail = Connect a network cable to download Luft, or upgrade later.
# $amount is a whole number of gigabytes
migration-space-title = Free up { $amount } GB for the upgrade
migration-space-detail = Upgrade later to sign in and delete what you don’t need.
migration-update-title = Finish the last update first
migration-update-detail = Restart to install it, then sign in again.
migration-restart-title = Restarting for the upgrade
migration-restart-detail = Have your recovery key ready.
# Shown when the computer refused to restart by itself for the upgrade
migration-finish-title = Restart to finish
migration-older-key-title = Replace your recovery key first
migration-older-key-detail = Upgrade later and make a new one in Settings, under Privacy and security.
migration-unsupported-title = This computer can’t be upgraded
migration-unsupported-detail = Its drive or one of its accounts isn’t set up the way the upgrade needs.
migration-retry = Try again
migration-later = Upgrade later
migration-preparing = Preparing the upgrade…
# $percent is a whole number
migration-downloading = Downloading Luft, { $percent }%
migration-restarting = Restarting…
