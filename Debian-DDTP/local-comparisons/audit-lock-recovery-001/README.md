# Audit lock recovery

Audit writes now roll back on failure. Status refresh preserves the last known counts and marks them stale during lock contention. Restarting the audit released the abandoned transaction; the status snapshot then succeeded. Seven tests passed.
