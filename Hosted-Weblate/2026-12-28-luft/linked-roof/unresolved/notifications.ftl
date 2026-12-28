notifications-settings = Notification settings
notifications-clear-app = Clear notifications from { $app }
notifications-send-reply = Send reply
notifications-media-play = Play
notifications-media-pause = Pause
calendar-all-day = All day
calendar-event-hours = { $start } – { $end }
calendar-event-from = From { $start }
calendar-event-until = Until { $end }
calendar-no-events = No events
calendar-event-new = New event
calendar-event-edit = Edit event
calendar-event-title = Title
calendar-event-title-example = Call Mum tomorrow at 9
calendar-event-pick-time = Pick a time
calendar-reminder-new = New reminder
calendar-event-starts = Starts
calendar-event-ends = Ends
calendar-event-reminder = Reminder
calendar-event-place = Location or meeting link
calendar-event-add = Add
calendar-event-delete = Delete
calendar-event-only-this = Only this event
calendar-event-all = All events
calendar-event-delete-this = Delete event
calendar-repeat-monthly = Every month
calendar-repeat-yearly = Every year
calendar-repeat-custom = Custom
calendar-repeat-every-days =
    { $count ->
        [one] Every day
       *[other] Every { $count } days
    }
calendar-repeat-every-weeks =
    { $count ->
        [one] Every week
       *[other] Every { $count } weeks
    }
calendar-repeat-every-months =
    { $count ->
        [one] Every month
       *[other] Every { $count } months
    }
calendar-repeat-every-years =
    { $count ->
        [one] Every year
       *[other] Every { $count } years
    }
calendar-repeat-working-days = Every weekday
calendar-repeat-on = Every { $days }
calendar-repeat-weeks-on =
    { $count ->
        [one] Every week on { $days }
       *[other] Every { $count } weeks on { $days }
    }
calendar-repeat-nth =
    { $week ->
        [1] First { $day } of the month
        [2] Second { $day } of the month
        [3] Third { $day } of the month
        [4] Fourth { $day } of the month
       *[last] Last { $day } of the month
    }
calendar-repeat-until = { $repeat } until { $date }
calendar-reminder-none = None
calendar-reminder-start = At the start
calendar-reminder-minutes =
    { $count ->
        [one] { $count } minute before
       *[other] { $count } minutes before
    }
calendar-reminder-hours =
    { $count ->
        [one] { $count } hour before
       *[other] { $count } hours before
    }
calendar-reminder-days =
    { $count ->
        [one] { $count } day before
       *[other] { $count } days before
    }
calendar-reminder-same-day = That day at { $time }
calendar-reminder-days-at =
    { $count ->
        [one] The day before at { $time }
       *[other] { $count } days before at { $time }
    }
calendar-snooze-minutes =
    { $count ->
        [one] In { $count } minute
       *[other] In { $count } minutes
    }
calendar-snooze-hours =
    { $count ->
        [one] In { $count } hour
       *[other] In { $count } hours
    }
calendar-problem-offline = You’re offline. Try again once you’re connected.
calendar-problem-read-only = This calendar can’t be changed anymore.
calendar-problem-sign-in = Sign in to this account again in Settings.
calendar-problem-gone = This event was deleted somewhere else.
calendar-problem-changed = This event was changed somewhere else. Close it and try again.
calendar-problem-unavailable = The calendar server isn’t answering. Try again later.
calendar-problem-refused = The calendar server didn’t accept this.
calendar-problem-unmovable = This event can’t move to that calendar.
calendar-problem-fixed-repeat = This event can’t repeat on that day.
calendar-problem-failed = Couldn’t save this change.
notification-app-unknown = Couldn’t find this app.
notification-title-needed = This notification needs a title.
notification-invalid-buttons = Couldn’t read the notification buttons.
notifications-lock-screen-content = Show notification content on the lock screen
network-menu-sign-in = Sign in to the network
drive-unlock-retry = Incorrect password. Try again.
drive-failed = Couldn’t open “{ $driveName }”
drive-failed-why = It may be damaged, or in a format Luft can’t read.
autorun-connected = “{ $driveName }” connected
autorun-ready = The drive is ready to use
autorun-open-with = Open with { $appName }
post-sent-text = { $device } sent you text
post-text-copied = Copied text from { $device }
post-copy = Copy
post-open-link = Open link
post-incoming = Files from { $device }
post-decline = Decline
post-accept = Accept
post-trust = Always accept
post-arrived = Received from { $device }
post-complete = Sent to { $device }
post-interrupted = Transfer with { $device } stopped
post-send-text = Send text
