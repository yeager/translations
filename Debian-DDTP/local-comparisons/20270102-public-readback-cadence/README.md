# Public readback cadence

The signed snapshot has 1,126 ordered account chains and 70 current-release public readbacks. The timer now waits eight minutes after each run instead of fifteen. The readback worker still checks at most ten entries per run with ten-second spacing. No DDTSS write pacing was changed.

The offline-model and long-description workers were subsequently restarted only while waiting for inference admission, to apply the previously archived balanced routing. The second server accepted a background worker; the other worker and foreground Malin work share its fair-admission lock.
