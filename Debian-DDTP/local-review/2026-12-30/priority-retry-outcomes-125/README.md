# Priority retry outcomes

All three paced fetch retries returned conflicts. No translation POST was performed for these packages. The writer now skips the global priority scan for explicit single-row retries, which already have an exact revision gate. The normal cooldown remains in force.
