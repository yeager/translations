# DDTP offline operation and recovery

The user timers `ddtp-offline-prepare`, `ddtp-offline-model` and
`ddtp-offline-promote` operate independently. Preparation verifies cached
Debian signatures and exact English descriptions, selects candidates by
Popcon rank and runs the five local QA tools. Ubuntu candidates are reused
when available. Local fallback drafts are also eligible. The SQLite queue is
in `.ddtp-offline-review/queue.sqlite3`.

The model timer compares candidates locally. These results are advisory and
provide no independent account approval. The promotion timer first checks
DDTSS availability and then verifies the live Debian source and publication
state. Only matching revisions enter the existing owner submission queue.
An outage leaves the local queue intact. A stale or conflicting source is
held for review. Actual independent approval remains a separate step.

`ddtp-self-heal.timer` retries failed, allowlisted DDTP archive and offline
oneshots with bounded backoff. Archive writers share one repository lock.
Known DDTP commits under Debian-DDTP can be resumed after an interrupted push.
Unknown commits, dirty worktrees and Git conflicts are preserved for review.
The healer does not rewrite user changes or fabricate approvals.

Local tests:
```sh
python3 -m unittest -q test_ddtp_offline_recovery.py test_ddtp_workbench_semantic_stage.py
systemctl --user list-timers 'ddtp-offline*' 'ddtp-self-heal*'
```

Locally corrected drafts can carry an explicit assistant source-comparison note.
The note is bound to the exact source and target hashes and five-tool report.
These drafts may enter the owner submission queue after live verification.
They do not count as an independent Malin approval. Interrupted staging is
reconciled against the batch, QA report and comparison evidence.
