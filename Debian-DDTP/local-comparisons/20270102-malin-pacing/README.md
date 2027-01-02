# Malin successful-review pacing

The successful-review pause is now 3.75 seconds, matching the ordered worker. Failed or held work retains its 7.5-second pause. The shared write gate and transport cooldown remain in force. The running process will load this change on its next invocation. Fifteen focused regression tests passed.
