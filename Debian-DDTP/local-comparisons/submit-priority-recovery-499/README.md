# Submission priority recovery

The running worker repeatedly preempted batches after a policy update. Restarted under the submission lock, with no write in progress. Added a limit of three consecutive preemptions without progress, allowing the timer to restart with fresh code. Six priority/retry tests passed.
