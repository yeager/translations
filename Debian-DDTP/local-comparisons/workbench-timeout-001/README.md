# Workbench timeout and checkpoints

The 3h systemd timeout interrupted a 20-primary plus 12-correction background model run. Completed groups are now checkpointed as they finish rather than in input order. The service cycle is bounded to four primary and two correction jobs without changing model resource limits or semantic gates. One focused ordering test passed. The service was restarted after daemon reload; no DDTSS write is performed here.
