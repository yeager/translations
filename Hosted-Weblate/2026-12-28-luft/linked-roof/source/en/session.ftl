## Sign out, power off and restart dialog

# Dialog title. $userName is the person's full name
end-session-log-out-user = Sign out { $userName }?
# Dialog title
end-session-log-out-title = Sign out?
# $userName is the person's full name
end-session-log-out-user-countdown = { $seconds ->
    [one] In { $seconds } second, open apps close and { $userName } goes back to the login screen.
   *[other] In { $seconds } seconds, open apps close and { $userName } goes back to the login screen.
}
end-session-log-out-countdown = { $seconds ->
    [one] In { $seconds } second, open apps close and you go back to the login screen.
   *[other] In { $seconds } seconds, open apps close and you go back to the login screen.
}
# Button
end-session-log-out-button = Sign out
# Why the screen stays on while the dialog counts down
end-session-awake-reason = Counting down to power off, restart or sign out
# Dialog title
end-session-power-off-title = Turn off the computer?
# Dialog title when updates are installed before powering off
end-session-power-off-updates-title = Install the update and turn off the computer?
end-session-power-off-countdown = { $seconds ->
    [one] In { $seconds } second, open apps close and the computer turns off.
   *[other] In { $seconds } seconds, open apps close and the computer turns off.
}
# Button
end-session-power-off-button = Power off
# Dialog title
end-session-restart-title = Restart the computer?
# Dialog title when updates are installed before restarting
end-session-restart-updates-title = Install the update and restart?
end-session-restart-countdown = { $seconds ->
    [one] In { $seconds } second, open apps close and the computer restarts.
   *[other] In { $seconds } seconds, open apps close and the computer restarts.
}
# Button
end-session-restart-button = Restart
# Dialog title
end-session-update-restart-title = Restart and install the update?
end-session-update-restart-countdown = { $seconds ->
    [one] In { $seconds } second, open apps close and the computer restarts to install the update.
   *[other] In { $seconds } seconds, open apps close and the computer restarts to install the update.
}
# Button
end-session-update-restart-button = Restart and install
# Dialog title when the power button was pressed
end-session-power-options-title = What should the computer do?
end-session-power-options-description = You pressed the power button.
# Button
end-session-suspend-button = Sleep
# Checkbox
end-session-install-updates = Install the update that’s ready
# Checkbox. $version is the system version the update installs
end-session-install-version = Install version { $version }
# A nightly build of a version that isn't out yet, like "1.2 Nightly 21": $release is the version it leads to, $number counts the nightly builds toward it
end-session-version-nightly = { $release } Nightly { $number }
# Shown while the update is being installed, before the computer restarts or turns off
end-session-installing = Installing the update. Open apps close after that.
# Shown when the update can’t be installed or the password was refused. The computer can still be restarted without it
end-session-install-failed = The update couldn’t be installed.
end-session-low-battery = The battery is low. Plug in before installing updates.
end-session-busy-apps = Some apps are busy or have unsaved work
end-session-other-users = Other people are signed in
end-session-cancel = Cancel
# Button shown in place of Restart while Alt is held; restarts into the boot menu
end-session-boot-options = Restart to startup options
# A user signed in from another computer, for example over SSH. $userName is their name
end-session-remote-user = { $userName } (remote)
# A user signed in on a text console. $userName is their name
end-session-console-user = { $userName } (console)
