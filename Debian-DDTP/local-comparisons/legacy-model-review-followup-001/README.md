# Human review arrival guard

A complete human independent report takes priority even when it arrives during an in-flight local model inference. The worker checks again before checkpointing or finalizing the model report. Partial progress counts now reflect saved exact checkpoints. Eleven focused model/legacy tests passed. No DDTSS write.
