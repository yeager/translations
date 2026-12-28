# Asked when a program started with tandem wants to see or use windows
tandem-see-request = Let a program you started see your windows?
tandem-see-description = It will be able to take pictures of any window you have open.
tandem-use-request = Let a program you started see and use your windows?
tandem-use-description = It will be able to see any window you have open, and click and type in it as if it were you.
tandem-deny = Don’t allow
tandem-request = Allow { $app } to use Tandem?
tandem-always = Always allow
tandem-until-quit = Allow this session
tandem-error-declined-until-quit = The person using this computer declined this. The program can ask again after it quits.
tandem-error-not-allowed = The person using this computer didn’t allow it
tandem-error-sandboxed = Sandboxed apps can’t see or use other windows
tandem-error-unknown-caller = The program asking ended or couldn’t be recognized
tandem-error-no-caller = Couldn’t tell which program is asking
tandem-error-screen-busy = The screen is locked, or a system prompt is open on it. Try again once it is gone.
tandem-error-input-held = Someone is holding down keys or mouse buttons. Try again in a moment.
tandem-error-input-dropped = The input was stopped because something else was under the point or had the keyboard when it arrived
tandem-error-not-in-front = The window couldn’t be brought to the front
# $x and $y are the coordinates the person typed, $width and $height the size of the window's picture in pixels, all as plain digits
tandem-error-outside = { $x }, { $y } is outside the window’s picture, which is { $width } × { $height }
tandem-error-window-picture-late = The window’s picture wasn’t ready in time
tandem-error-screen-picture-late = The screen’s picture wasn’t ready in time
# $id is a window number as tandem list prints it
tandem-error-no-window-id = No window has the id { $id }. tandem list shows the open ones.
# $handle is a short code that names a started program
tandem-error-no-window-for-handle = The program started as { $handle } has no window open
tandem-error-ended-before-window = The program ended before it opened a window
# $duration is a formatted number of seconds, for example "5 sec"
tandem-error-no-window-in-time = No window opened within { $duration }
tandem-error-launch-not-started-by-tandem = Only a program that tandem run started itself can be launched
tandem-error-ended-while-starting = The program ended while it was starting
# $program is a technical program name
tandem-error-launch-failed = { $program } couldn’t be started
# $handle is a short code that names a started program
tandem-error-unknown-handle = Nothing you started with tandem run has the handle { $handle }, or it has quit
# $key is what the person typed
tandem-error-unknown-key = { $key } isn’t a key tandem knows
# $modifier is what the person typed. ctrl, shift, alt and super are typed as they are.
tandem-error-unknown-modifier = { $modifier } isn’t a modifier. Use ctrl, shift, alt or super.
tandem-error-display-owner = This display belongs to another program
tandem-error-display-run = Programs in a hidden display are started by tandem run
# $handle and $requested are short codes that name started programs
tandem-error-display-handle = This display was started as { $handle }, not { $requested }
tandem-error-mouse-button = The mouse button is 1 (left), 2 (middle) or 3 (right)
tandem-error-click-count = A click can be single, double or triple

tandem-private-request = Allow a program to use Tandem?
tandem-private-description = It can see and control apps it opens in its workspace. Apps may share your files and accounts.
tandem-disabled = Tandem is off.
tandem-settings-only = Only Settings can change Tandem access.
tandem-disconnected = The Tandem permission service disconnected.
tandem-error-paused = The person took back control of this window. Wait for them to resume Tandem.

tandem-error-handoff = This window can’t move between workspaces.
tandem-error-drawing = Check the drawing coordinates or shorten the message.
tandem-window-request = Share this window with Tandem?
tandem-window-description = Move { $window } to the agent workspace and allow control of this window.
