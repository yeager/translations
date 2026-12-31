# DDTP large-batch QA resume

The workbench QA service timed out after 900 seconds while resuming a 22,955-entry advisory batch. Resumed reviews now allow the language, terminology and lint subprocesses to run beyond the ordinary per-tool timeout. Non-resumed reviews retain the 900-second limit. Language checkpoints remain hash-bound and resumable.

Three focused tests passed. The systemd user service was restarted and was active at the time of this record. Completion of the large batch remains unverified.
