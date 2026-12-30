# Review comparison locks

Targeted comparisons no longer wait for unrelated account-wide comparison batches. Generic and targeted comparisons share exact-revision locks and recheck existing passes after locking. Apply and network pacing remain serialized. Ten related tests passed. Already running workers retain their loaded code until they exit.
