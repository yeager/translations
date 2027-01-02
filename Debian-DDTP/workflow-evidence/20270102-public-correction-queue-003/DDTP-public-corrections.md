# Swedish DDTP public corrections

The correction queue handles source-linked corrections to public Swedish text.
It submits as Yeager and never performs a review approval.

## Preparation

A proposal contains one exact package and description ID, the English source,
the proposed Swedish text, and hashes of the public observation and prior text.
The source is checked against the current signed Debian indexes. Run
`ddtp_alla_granskningar.py` on the proposal and record a separate local source
comparison in the matching `-comparison.json` file. The comparison must bind
the batch, observation, source and candidate hashes. Automated checks alone
do not establish semantic equivalence.

The queue discovers matching reviewed proposals automatically. Its state and
submission receipts are stored in the workspace. The queue is ordered by
Popcon rank and performs at most one network attempt per invocation.

## Operation

The user timer `ddtp-public-correction-queue.timer` runs the service every
two minutes after completion. Inspect it with
`systemctl --user status ddtp-public-correction-queue.timer` and inspect the
service journal with `journalctl --user -u ddtp-public-correction-queue.service`.

Before writing, the submitter rechecks the signed source, exact public text,
current review queue, fetched form and account. It uses the shared paced
write lock. A saved revision is read back and checked. A saved revision does
not establish approval or publication.

A fetch-only form mismatch can be rechecked once. Recovery requires the exact
receipt and a live matching form. Any uncertain submission remains held for
reconciliation. The queue never replays a submission that started.

Run the local tests with
`python3 -m unittest test_ddtp_public_correction_queue test_ddtp_submit_public_correction`.

The shorter polling interval reduces idle time only. The shared write gate,
read-back checks and server cooldown remain in effect. Account approvals require
real reviewer decisions. Local source comparisons do not constitute approval.
