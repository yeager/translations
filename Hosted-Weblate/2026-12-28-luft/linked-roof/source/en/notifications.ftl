## Notifications

notifications-title = Notifications
notifications-open = Open
notifications-dismiss = Dismiss
notifications-settings = Notification settings
notifications-clear-all = Clear all
# Tooltip of the button that clears one app’s notifications
notifications-clear-app = Clear notifications from { $app }
notifications-show-less = Show less
# Button that expands a group of notifications; $count is how many are hidden
notifications-more =
    { $count ->
        [one] { $count } more
       *[other] { $count } more
    }
# Button that opens the reply field on a notification
messages-reply = Reply
# Placeholder of the reply field on a notification
messages-reply-placeholder = Write a reply
notifications-send-reply = Send reply
notifications-media-previous = Previous track
notifications-media-next = Next track
notifications-media-play = Play
notifications-media-pause = Pause
# Shown instead of a time on notifications from the last few minutes
date-just-now = Just now

## Calendar

# $month is the month and year, such as "March 2026"; $week is the week number of the year
calendar-month-week = { $month }, week { $week }
calendar-all-day = All day
calendar-previous-month = Previous month
calendar-next-month = Next month
# $start and $end are times of day, such as "9:30"
calendar-event-hours = { $start } – { $end }
# An event that goes on past midnight, from $start
calendar-event-from = From { $start }
# An event that started on an earlier day and ends at $end
calendar-event-until = Until { $end }
# Joins the online meeting an event links to
calendar-join = Join
calendar-no-events = No events
calendar-event-new = New event
calendar-event-edit = Edit event
calendar-event-title = Title
# In the empty title field: it understands days, times and repeats, so write it the way people would say it
calendar-event-title-example = Call Mum tomorrow at 9
# In search, for a reminder that doesn't say when yet
calendar-event-pick-time = Pick a time
calendar-reminder-new = New reminder
calendar-event-starts = Starts
calendar-event-ends = Ends
calendar-event-repeat = Repeat
calendar-event-reminder = Reminder
calendar-event-place = Location or meeting link
calendar-event-add = Add
calendar-event-save = Save
calendar-event-delete = Delete
calendar-event-cancel = Cancel
# Saving or deleting a repeating event asks which of its days is meant
calendar-event-only-this = Only this event
calendar-event-all = All events
calendar-event-delete-this = Delete event
calendar-repeat-never = Never
calendar-repeat-daily = Every day
calendar-repeat-weekly = Every week
calendar-repeat-monthly = Every month
calendar-repeat-yearly = Every year
# An event that repeats some other way, such as every second Tuesday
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
# Monday to Friday
calendar-repeat-working-days = Every weekday
# $days lists weekdays, such as "Mon and Thu"
calendar-repeat-on = Every { $days }
calendar-repeat-weeks-on =
    { $count ->
        [one] Every week on { $days }
       *[other] Every { $count } weeks on { $days }
    }
# $day is a weekday
calendar-repeat-nth =
    { $week ->
        [1] First { $day } of the month
        [2] Second { $day } of the month
        [3] Third { $day } of the month
        [4] Fourth { $day } of the month
       *[last] Last { $day } of the month
    }
# $repeat is how often, such as "Every day"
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
# An all-day event's reminder; $time is a time of day
calendar-reminder-same-day = That day at { $time }
calendar-reminder-days-at =
    { $count ->
        [one] The day before at { $time }
       *[other] { $count } days before at { $time }
    }
# Buttons on a reminder's notification that bring it back later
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
calendar-source = Calendar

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
post-cancel = Cancel
post-arrived = Received from { $device }
post-complete = Sent to { $device }
post-interrupted = Transfer with { $device } stopped
post-open = Open
post-send-text = Send text
post-show-folder = Show in folder
