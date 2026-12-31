# DDTP automatic recovery

The hourly fetch-conflict retry selects only valid, non-quarantined batch rows
and checks the exact recorded revision, replacement manifest, cooldown and
refusal budget. Uncertain writes are never automatically replayed.

The advisory Malin comparison runs at most three revisions per invocation.
Its systemd startup limit is three hours to accommodate queued local inference.
Each result is appended individually, so interrupted runs can resume on the
next timer invocation. The comparison remains read-only and advisory.

The watchdog reports service failures. The timers retry eligible work using
the same gates. Local tests cover old revisions, replacements, cooldowns and
uncertain writes.

## Local service recovery

The two-minute watchdog now queues a start for failed, explicitly allowlisted
local semantic comparison and readback services. It waits at least 15 minutes
between attempts and allows at most three attempts per rolling hour. Active
jobs are left alone. Submission, account-review and publication services are
excluded from this recovery path. Failures still appear in the watchdog report.
Run `python3 -m unittest test_ddtp_watchdog_recovery` to test the recovery rules.
